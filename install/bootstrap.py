#!/usr/bin/env python3
"""First bootstrap slice: plan official packages, then link reviewed user configs.
No privilege escalation, automatic service changes, boot edits or network calls.
"""
import argparse
import fcntl
import hashlib
import json
import os
from pathlib import Path
import re
import shlex
import stat
import subprocess
import tempfile

ROOT = Path(__file__).resolve().parents[1]
HOME = Path.home()
STOW = ROOT / 'stow'


def run(*args, check=True):
    return subprocess.run(args, cwd=ROOT, text=True, capture_output=True, check=check)


def fail(message):
    raise RuntimeError(message)


def target():
    if os.geteuid() == 0:
        fail('Run as the normal user, not root.')
    if not re.search(r'^ID=(arch|"arch")$', Path('/etc/os-release').read_text(), re.M):
        fail('Native installed Arch only.')
    if (Path('/run/archiso').exists() or not Path('/run/systemd/system').is_dir()
            or any(run('systemd-detect-virt', option, '--quiet', check=False).returncode == 0
                   for option in ('--container', '--chroot'))):
        fail('ISO/chroot/container is not an installed workstation.')
    if os.uname().machine != 'x86_64':
        fail('This initial package profile is x86_64 only.')
    if HOME.is_symlink() or not HOME.is_dir() or HOME.stat().st_uid != os.getuid():
        fail('Unexpected home directory ownership or symlink.')
    for env, relative in [('XDG_CONFIG_HOME', '.config'), ('XDG_STATE_HOME', '.local/state'),
                          ('XDG_DATA_HOME', '.local/share')]:
        if os.environ.get(env) and Path(os.environ[env]) != HOME / relative:
            fail(f'Nonstandard {env}; review and adapt before provisioning.')
    if any(os.path.lexists(p) for p in (HOME / '.stowrc', ROOT / '.stowrc')):
        fail('Existing .stowrc requires review; refusing implicit Stow options.')


def manifest(path):
    packages = []
    for line in path.read_text().splitlines():
        line = line.split('#', 1)[0].strip()
        if line:
            if not re.fullmatch(r'[a-z0-9][a-z0-9@._+-]*', line):
                fail(f'Invalid package name: {line}')
            packages.append(line)
    return packages


def profile():
    packages = manifest(ROOT / 'packages/core.txt')
    # AMD integrated GPU profile: vendor and class from kernel sysfs, no model assumption.
    for dev in Path('/sys/bus/pci/devices').glob('*'):
        try:
            if (dev / 'vendor').read_text().strip() == '0x1002' and (dev / 'class').read_text().startswith('0x03'):
                packages += manifest(ROOT / 'packages/amd-graphics.txt')
                break
        except FileNotFoundError:
            continue
    return sorted(set(packages))


def source_files():
    for p in sorted((STOW / 'core').rglob('*')):
        if p.is_symlink():
            fail(f'Source symlink not supported: {p.relative_to(ROOT)}')
        if p.is_file():
            yield p, p.relative_to(STOW / 'core')


def check_parents(base, rel):
    current = base
    for part in rel.parts:
        current /= part
        if os.path.lexists(current) and (current.is_symlink() or not current.is_dir()
                or current.stat().st_uid != os.getuid()):
            fail(f'Unsafe directory: {current.relative_to(base)}')


def link_status(base, src, rel):
    check_parents(base, rel.parent)
    dst = base / rel
    if dst.is_symlink() and dst.resolve() == src.resolve():
        return 'linked'
    if os.path.lexists(dst):
        return 'conflict'
    return 'new'


def plan():
    target()
    if run('git', '--no-optional-locks', 'status', '--porcelain', '--untracked-files=normal').stdout.strip():
        fail('Review/commit local changes first; this bootstrap requires a clean checkout.')
    revision = run('git', 'rev-parse', 'HEAD').stdout.strip()
    packages = profile()
    installed, unresolved = {}, []
    for pkg in packages:
        q = run('pacman', '-Q', pkg, check=False)
        installed[pkg] = q.stdout.strip() if q.returncode == 0 else None
        if q.returncode and run('pacman', '-Si', pkg, check=False).returncode:
            unresolved.append(pkg)
    links = {str(rel): link_status(HOME, src, rel) for src, rel in source_files()}
    # Alternate config files can override the managed config even without a direct collision.
    for rel in ('.config/hypr/hyprland.conf', '.config/ghostty/config'):
        if os.path.lexists(HOME / rel):
            links[rel] = 'conflict'
    return {'revision': revision, 'profile': 'core', 'packages': packages, 'installed': installed,
            'unresolved': unresolved, 'links': links,
            'package_command': shlex.join(['sudo', 'pacman', '-Syu', '--needed', *packages]),
            'target_token': hashlib.sha256((Path('/etc/machine-id').read_text().strip()
                + ':' + str(os.getuid()) + ':' + str(HOME) + ':' + str(ROOT)).encode()).hexdigest()}


def digest(data):
    return hashlib.sha256(json.dumps(data, sort_keys=True, separators=(',', ':')).encode()).hexdigest()


def private_state():
    rel = Path('.local/state/agentic-arch-dotfiles/onboarding')
    check_parents(HOME, rel)
    path = HOME / rel
    path.mkdir(mode=0o700, parents=True, exist_ok=True)
    if path.stat().st_mode & 0o077:
        fail('Onboarding directory must be private (0700).')
    return path


def stow(*flags):
    result = run('stow', '--no-folding', '--dir', str(STOW), '--target', str(HOME), *flags, 'core', check=False)
    if result.returncode:
        fail('Stow reported a failure; inspect its output locally:\n' + result.stderr)


def apply(expected):
    data = plan()
    if digest(data) != expected:
        fail('Plan changed. Generate and review a new plan.')
    if data['unresolved'] or any(v is None for v in data['installed'].values()):
        fail('Install the reviewed official package batch first, then re-plan.')
    if 'conflict' in data['links'].values():
        fail('Config conflicts exist. Review/back up explicitly, then re-plan.')
    version = data['installed']['hyprland'].split()[-1]
    if not re.match(r'^(?:\d+:)?0\.(55|56|57)\.', version):
        fail('Hyprland version outside initial Lua profile (0.55–0.57); review compatibility.')
    state = private_state()
    fd = os.open(state / 'bootstrap.lock', os.O_CREAT | os.O_RDWR | os.O_NOFOLLOW, 0o600)
    with os.fdopen(fd, 'w') as lock:
        if not stat.S_ISREG(os.fstat(lock.fileno()).st_mode) or os.fstat(lock.fileno()).st_uid != os.getuid():
            fail('Unexpected lock file.')
        fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
        if digest(plan()) != expected:
            fail('Plan changed while acquiring lock.')
        stow('--simulate', '--stow')
        stow('--stow')
        if any(link_status(HOME, src, rel) != 'linked' for src, rel in source_files()):
            fail('Link verification failed. Inspect state and re-plan.')
        receipt = {'revision': data['revision'], 'plan_hash': expected, 'stage': 'user-config-linked',
                   'status': 'PASS', 'graphical_acceptance': 'NOT RUN', 'packages': data['installed']}
        with tempfile.NamedTemporaryFile(mode='w', dir=state, delete=False) as out:
            json.dump(receipt, out, indent=2)
            out.write('\n')
        os.replace(out.name, state / 'bootstrap-receipt.json')
    print('PASS: managed links verified. Desktop/physical acceptance NOT RUN.')


def main():
    p = argparse.ArgumentParser(description=__doc__)
    g = p.add_mutually_exclusive_group(required=True)
    g.add_argument('--plan', action='store_true')
    g.add_argument('--apply', metavar='REVIEWED_PLAN_SHA256')
    args = p.parse_args()
    if args.plan:
        data = plan()
        print(json.dumps({**data, 'plan_hash': digest(data)}, indent=2))
    else:
        apply(args.apply)


if __name__ == '__main__':
    try:
        main()
    except (RuntimeError, OSError, subprocess.CalledProcessError) as error:
        print(f'BLOCKED: {error}', file=__import__('sys').stderr)
        raise SystemExit(1)
