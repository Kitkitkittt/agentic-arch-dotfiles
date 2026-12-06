# Upstream adoption map

Reviewed 2026-12-05. Links are research inputs, not blanket dependencies or authorization to execute code. Recheck current version, license, compatibility, maintenance state and exact revision before importing. Prefer official Arch package or documented standalone upstream interface. Copy only reviewed compatible components, preserve license/attribution. Do not import an entire distro, package repository or shell framework for a single feature.

| Source | Reuse or evaluate | Decision |
|---|---|---|
| https://wiki.archlinux.org/title/Installation_guide | Base installation and recovery | Adopt |
| https://github.com/archlinux/archinstall | Installer template, explicit disk validation | Adopt |
| https://wiki.archlinux.org/title/Kernel | Stock, LTS and Zen package selection | Adopt stock/LTS; evaluate Zen |
| https://wiki.archlinux.org/title/Btrfs | Subvolumes and snapshot constraints | Adopt design |
| https://github.com/openSUSE/snapper | Snapshot tooling | Evaluate recovery integration |
| https://github.com/hyprwm/Hyprland | Compositor, IPC, current config syntax | Adopt; verify installed syntax |
| https://wiki.hypr.land/ | Keybinds, display and Wayland configuration | Adopt |
| https://github.com/omacom/omarchy | Agent skills, common CLI/menu, theme templates, recovery practices, lazy harness installation | Selectively adapt; no full installation |
| https://github.com/omacom/omarchy/blob/quattro/docs/theming.md | colors.toml templates, serialized updates, live Herdr palette | Adopt patterns, optional remote sync only |
| https://github.com/omacom/omarchy/blob/quattro/AGENTS.md | Menu and keybinding conventions | Adapt |
| https://github.com/omacom/omarchy/blob/quattro/manual/20-shell-functions.md | Herdr layouts, worktrees, reconnect workflows | Inspect standalone dependencies, reuse where compatible |
| https://github.com/pewdiepie-archdaemon/dionysus/blob/dionysus/dotfiles/neofetch/animated-neofetch.sh | Cached system info and ASCII frame playback | Adapt bounded playback, restore terminal state |
| https://github.com/fastfetch-cli/fastfetch | System info | Adopt optional welcome command |
| https://github.com/ChrisBuilds/terminaltexteffects | Text animation | Evaluate optional pinned release |
| https://ascii.rest/ | Landscape animation ideas | Evaluate, verify licensing/package |
| https://github.com/karlstav/cava | Music visualization | Optional manual mode |
| https://github.com/ghostty-org/ghostty | Terminal | Adopt |
| https://codeberg.org/dnkl/fuzzel | Launcher and dmenu | Adopt |
| https://github.com/jdx/mise | Supported language runtimes and agents | Adopt on demand |
| https://www.gnu.org/software/stow/ | Dotfile symlinks | Adopt |
| https://github.com/lucagoc/yoga-14APU8-linux | Yoga 14APU8 suspend SSDT and audio reference | Conditional hardware fix, not default |
| https://dri.freedesktop.org/docs/drm/arch/x86/amd-debugging.html | AMD hardware debugging | Adopt methodology |
| https://kernel.googlesource.com/pub/scm/linux/kernel/git/superm1/amd-debug-tools/ | AMD sleep and P-state triage | Review, then run only locally |
| https://docs.kernel.org/admin-guide/pm/amd-pstate.html | Native scaling and EPP | Adopt supported controls |
| https://linrunner.de/tlp/ | Laptop power profile control | Evaluate as single policy owner |
| https://wiki.archlinux.org/title/VA-API | GPU video decode | Adopt verification |
| https://github.com/systemd/zram-generator | Compressed swap | Evaluate defaults |
| https://www.freedesktop.org/software/systemd/man/latest/systemd.resource-control | cgroup resource policy | Prefer over extra tuning daemon |
| https://docs.kernel.org/scheduler/sched-ext.html | BPF scheduler API and fallback | Experiment, not default |
| https://github.com/sched-ext/scx | Supported schedulers and tools | Evaluate scx_lavd on stock kernel |
| https://wiki.cachyos.org/features/kernel/ | Zen 4, LTO, AutoFDO and patched kernel options | Optional comparison |
| https://github.com/CachyOS/linux-cachyos | Kernel packaging and patch sets | Research source; no global repository switch |
| https://github.com/zen-kernel/zen-kernel | Desktop-focused kernel | Optional comparison |

## Agentic OS follow-up

See [agentic-os.md](agentic-os.md) for concrete Omarchy module candidates and dependencies, and [update-policy.md](update-policy.md) for ongoing upstream review. Quickshell is an optional integration candidate; avoid adding duplicate panels or backends. Distinguish released manual from development-branch implementation.

See [Omarchy-inspired feature roadmap](omarchy-feature-roadmap.md) for daily-use module candidates and [retro visual system](retro-visuals.md) for the approved dithering direction. Harto's algorithm comparison, Ditherer and FFmpeg paletteuse are primary art references; [ASCII archive](ascii-animation.md) is secondary research only. These are planning references, not installed dependencies.

## Priorities

P0: install/recovery, physical hardware validation, native Wayland and power. P1: command registry, shared skills, upstream session integration and palette templates. P2: pre-rendered retro bitmap art, optional motion, capture, and one-at-a-time kernel/scheduler experiments. P3: custom kernel builds or new framework only after measured need.

No public source has been executed or imported in this planning change. Verify source URLs and pin exact revisions during implementation; links to moving branches are reference only.
