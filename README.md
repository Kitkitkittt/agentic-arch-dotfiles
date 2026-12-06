# Agentic Arch Dotfiles

An upstream-first, keyboard-first Arch Linux workstation. Native Arch, reliable laptop hardware, terminal-centric productivity, harness-independent AI skills, a retro-dithered visual identity, and measurable performance per watt.

**Status: first bootstrap assets implemented; native Arch integration and physical hardware acceptance pending.** This repository is public; never commit personal device identifiers, network names, keys, tokens, credentials, private infrastructure inventory, or private logs.

## Quick start: minimal Arch → AI-provisioned workstation

Install minimal native Arch using archinstall from the official ISO (you choose disk, encryption, user and recovery). Reboot into the installed system, as a normal sudo-capable user with network.

```bash
sudo pacman -Syu --needed git python opencode
git clone https://github.com/Kitkitkittt/agentic-arch-dotfiles.git
cd agentic-arch-dotfiles
bash install/onboard.sh --check
opencode
```

Connect your provider with /connect, choose a model with /models, and paste the prompt from the onboarding check (or run bash install/onboard.sh --prompt separately). An already installed alternative CLI agent is fine.

**One-link handoff:** give the agent this repository URL and say "Read the README and set up this installed Arch workstation in PROVISION mode." It must follow [FOR_AI.md](FOR_AI.md), [AGENTS.md](AGENTS.md) and the [installation runbook](docs/agent-install.md), inspect the actual target, prepare missing installation assets and execute the approved stages, not just write another plan. If you only ask it to read the README, it remains in inspection mode.

The onboarding check is read-only. It does not install a desktop, prove hardware acceptance or grant root access. Privileged work is grouped into specific approved batches; disk changes, firmware, boot policy, credential access and reboot remain separate approval boundaries. The agent keeps local checkpoints so a new session can resume after interruption. No default unattended root upgrades.

## First bootstrap (after agent review)

Run `bash install/bootstrap.sh --plan` on the intended native Arch target. It prints a local-only plan, unresolved packages, conflicts, full-upgrade package command and plan hash. Review Arch news, recovery and package command; execute the privileged batch manually only after approval. Re-run the plan after installation. Resolve conflicts explicitly, then `bash install/bootstrap.sh --apply REVIEWED_PLAN_SHA256` links only user configurations via Stow. Bootstrap itself invokes no sudo. Check `scripts/render-theme --check` and `scripts/doctor`; verify supported Hyprland session command, launch from a local TTY and perform real acceptance. See [recovery](install/recovery.md) and [milestone evidence](docs/bootstrap-evidence.md).

## Core decisions

- Native Arch packages, archinstall with explicit disk selection, encrypted storage (LUKS2/Btrfs proposed), systemd-boot with independently bootable stock linux and linux-lts recovery entries; verify boot artifacts and rollback before migration.
- Hyprland with current upstream-supported configuration syntax, Fuzzel, Mako, Hypridle/Hyprlock, optional minimal Waybar; NetworkManager, PipeWire/WirePlumber, XDG portals and keyring. Ghostty + Fish (portable scripts in Bash); use existing Herdr/session tooling rather than another multiplexer.
- Git + GNU Stow, declarative package lists, idempotent reviewed bootstrap. Pacman for OS, inspect AUR PKGBUILDs, mise for supported developer runtimes and agents. No remote curl | bash or unattended disk wipe.
- Reuse compatible, reviewed and pinned Omarchy AI modules before developing bespoke alternatives. One command registry, one owner per installed agent executable, optional Quickshell presentation profile, no duplicate gateway or mandatory GUI framework.
- Keep upstream changes under regular review; update the repo's planning documents as warranted. Live Arch upgrades remain owner-approved, with versioned config, recovery and integrated acceptance.
- One power-policy owner (evaluate TLP vs native/default power profile solution); zram under memory pressure, native AMDGPU/Mesa acceleration; no indiscriminate kernel flags or unmeasured scheduler tweaks.
- Hardware profile: Lenovo Yoga Slim 7 14APU8 / Ryzen 7 7840S / Radeon 780M OLED. Validate actual inventory, BIOS, sleep, audio, display, wireless, battery and acceleration before migration; no unconditional ACPI override or hibernation.
- Local user-level agent autonomy with explicit approval for privileged/destructive changes; keep raw diagnostics local. Remote execution and model access integrate via optional adapters without embedding private infrastructure.
- Tidal Copper Alloy — Metallic Edition is the final canonical [portable palette](themes/tidal-copper/colors.toml); Sunlit/Solstice remain rollback/reference only. [Retro bitmap dithering](docs/retro-visuals.md) is the core artwork language (Bayer-first, Atkinson and Floyd–Steinberg as complementary treatments); static pre-rendered art is intended by default after validation. ASCII is secondary; motion is opt-in, bounded and off on battery by default. Screen-off remains the actual idle policy.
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
- [Omarchy-inspired feature roadmap](docs/omarchy-feature-roadmap.md) — prioritized enhancements after native core acceptance
- [Retro visual system / dithering](docs/retro-visuals.md) — owner-approved core visual direction; static art and optional motion
- [ASCII animation research archive](docs/ascii-animation.md) — secondary character-art reference
- [Agent operating contract](AGENTS.md)

Provision only with explicit authorization on the actual target. Validate new installer assets in a disposable environment where practical and retain a separate recovery path before replacing the daily driver. VM success does not establish physical hardware support.
