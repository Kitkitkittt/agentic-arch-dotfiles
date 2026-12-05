#!/usr/bin/env bash
# Read-only entry point. Never install packages, change state, or escalate privileges.
set -euo pipefail

usage() {
    cat <<'HELP'
Usage: bash install/onboard.sh [--check|--prompt|--help]
  --check   Check the local target and repository (default, read-only).
  --prompt  Print the explicit provisioning prompt for any CLI agent.
  --help    Print this help.
A successful check is not hardware acceptance or authorization to install.
HELP
}

prompt() {
    cat <<'PROMPT'
https://github.com/Kitkitkittt/agentic-arch-dotfiles
Read README.md, FOR_AI.md, AGENTS.md and their linked documents. Set up this installed Arch workstation in PROVISION mode using the core profile. Inspect the real target and current checkout, resume existing progress, verify upstream dependencies, prepare missing deterministic installation assets, and carry out the approved plan through working desktop, keyboard, clipboard, theme, agent tools and acceptance. Use the defaults; group specific privileged actions for my approval. Keep recovery intact, never repartition, never expose credentials, and report actual results and remaining blockers. Do not stop at a proposal unless blocked by an approval or real prerequisite.
PROMPT
}

if (( $# > 1 )); then usage >&2; exit 2; fi
case "${1:---check}" in
    --help|-h) usage; exit 0 ;;
    --prompt) prompt; exit 0 ;;
    --check) ;;
    *) usage >&2; exit 2 ;;
esac

if (( EUID == 0 )); then
    printf '%s\n' 'BLOCKED: run as the normal workstation user, not root.' >&2
    exit 1
fi
# Do not source an arbitrary OS-release file as shell code.
if ! grep -Eq '^ID=(arch|"arch")$' /etc/os-release 2>/dev/null; then
    printf '%s\n' 'BLOCKED: this is not native Arch Linux. Use inspect/develop mode.' >&2
    exit 1
fi
if [[ -d /run/archiso || ! -d /run/systemd/system ]]; then
    printf '%s\n' 'BLOCKED: use the installed, booted Arch system, not an ISO or chroot.' >&2
    exit 1
fi
if command -v systemd-detect-virt >/dev/null && systemd-detect-virt --container --quiet; then
    printf '%s\n' 'BLOCKED: container checks do not qualify as workstation provisioning.' >&2
    exit 1
fi

repo=$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")/.." && pwd -P)
cd -- "$repo"
failed=0
for file in README.md FOR_AI.md AGENTS.md docs/agent-install.md docs/architecture.md; do
    if [[ ! -r "$file" ]]; then
        printf 'BLOCKED: missing %s\n' "$file" >&2
        failed=1
    fi
done
for cmd in git pacman sudo systemctl findmnt; do
    if ! command -v "$cmd" >/dev/null; then
        printf 'BLOCKED: missing command %s\n' "$cmd" >&2
        failed=1
    fi
done
if (( failed )); then exit 1; fi

# Read only: do not fetch, update the index, contact a provider or print secrets.
if ! revision=$(git rev-parse --verify HEAD 2>/dev/null); then
    printf '%s\n' 'BLOCKED: use a Git checkout, not a detached document download.' >&2
    exit 1
fi
printf 'Repository revision: %s\n' "$revision"
printf 'Architecture: %s\n' "$(uname -m)"
printf 'Root filesystem: %s\n' "$(findmnt -n -o FSTYPE / || printf unknown)"
for pkg in linux linux-lts amd-ucode intel-ucode; do
    if pacman -Q "$pkg" >/dev/null 2>&1; then
        printf 'Installed: %s\n' "$pkg"
    else
        printf 'Not installed: %s (assess applicability; do not change automatically)\n' "$pkg"
    fi
done
if command -v opencode >/dev/null; then
    printf '%s\n' 'OpenCode executable: found (authentication and version not tested)'
else
    printf '%s\n' 'OpenCode executable: absent (another CLI agent may be used)'
fi
if [[ -n ${SSH_CONNECTION:-} ]]; then
    printf '%s\n' 'NOTICE: SSH session detected. Confirm target before any mutation.'
fi
printf '%s\n' 'PASS: basic environment check only.' \
    'Before changes: verify backup, boot recovery, power, network, pending work and permissions.' \
    'Run opencode from this checkout, authenticate locally, and submit the prompt below.'
prompt
