# Arch AI Dotfiles

An upstream-first, keyboard-first Arch Linux workstation. Native Arch, reliable laptop hardware, terminal-centric productivity, harness-independent AI skills, optional ASCII identity, and measurable performance per watt.

**Status: planning / design baseline. No installable release or hardware acceptance yet.** This repository is public; never commit personal device identifiers, network names, keys, tokens, credentials, private infrastructure inventory, or private logs.

## For AI agents

If you have been given this repository URL and asked to check the README, read [FOR_AI.md](FOR_AI.md) next. It is the complete handoff and reading order for any CLI agent, including OpenCode. Follow [AGENTS.md](AGENTS.md) and the linked design documents. A request to read this repository is not permission to install or deploy anything.

For the eventual minimal-Arch-to-agent-assisted-workstation flow, see [Agent-assisted provisioning](docs/agent-install.md). The executable installer has not been built yet.

## Core decisions

- Native Arch packages, archinstall with explicit disk selection, encrypted storage (LUKS2/Btrfs proposed), systemd-boot with independently bootable stock linux and linux-lts recovery entries; verify boot artifacts and rollback before migration.
- Hyprland with current upstream-supported configuration syntax, Fuzzel, Mako, Hypridle/Hyprlock, optional minimal Waybar; NetworkManager, PipeWire/WirePlumber, XDG portals and keyring. Ghostty + Fish (portable scripts in Bash); use existing Herdr/session tooling rather than another multiplexer.
- Git + GNU Stow, declarative package lists, idempotent reviewed bootstrap. Pacman for OS, inspect AUR PKGBUILDs, mise for supported developer runtimes and agents. No remote curl | bash or unattended disk wipe.
- Reuse compatible, reviewed and pinned Omarchy AI modules before developing bespoke alternatives. One command registry, one owner per installed agent executable, optional Quickshell presentation profile, no duplicate gateway or mandatory GUI framework.
- Keep upstream changes under regular review; update the repo's planning documents as warranted. Live Arch upgrades remain owner-approved, with versioned config, recovery and integrated acceptance.
- One power-policy owner (evaluate TLP vs native/default power profile solution); zram under memory pressure, native AMDGPU/Mesa acceleration; no indiscriminate kernel flags or unmeasured scheduler tweaks.
- Hardware profile: Lenovo Yoga Slim 7 14APU8 / Ryzen 7 7840S / Radeon 780M OLED. Validate actual inventory, BIOS, sleep, audio, display, wireless, battery and acceleration before migration; no unconditional ACPI override or hibernation.
- Local user-level agent autonomy with explicit approval for privileged/destructive changes; keep raw diagnostics local. Remote execution and model access integrate via optional adapters without embedding private infrastructure.
- Tidal Copper Sunlit retained as fallback; Solstice proposed as an opt-in variant. ASCII motion only at deliberate events, bounded runtime and no ambient animation on battery. Screen-off remains the actual idle policy.
- Rolling main-first changes, small coherent commits and one realistic end-to-end acceptance run on the integrated machine. Never claim a test or deployment that did not happen.

## Design documents

- [AI handoff](FOR_AI.md)
- [Agent-assisted provisioning](docs/agent-install.md)
- [Keyboard-first and clipboard](docs/keyboard-first.md)
- [Agentic OS and Omarchy module adoption](docs/agentic-os.md)
- [Rolling update and upstream maintenance policy](docs/update-policy.md)
- [Architecture](docs/architecture.md)
- [Kernel and power experiments](docs/kernel-performance.md)
- [Upstream map](docs/upstream.md)
- [Visual system](docs/visual-system.md)
- [Agent operating contract](AGENTS.md)

The initial phase is planning, not execution. Validate in a disposable VM, then on a spare installation before replacing the daily driver. VM success does not establish physical hardware support.
