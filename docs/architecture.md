# Architecture and implementation gates

Status: design, 2026-12-05. Initial target: Yoga Slim 7 14APU8 (Zen 4 / Radeon 780M / OLED). Confirm actual inventory and BIOS locally. Portable core; machine-specific fixes live in a hardware profile.

## Layers

| Layer | Proposed selection | Boundary |
|---|---|---|
| Base | Native Arch, archinstall, systemd-boot, linux + linux-lts, amd-ucode | Explicit disk and encryption approval; no installer secrets |
| Storage/recovery | LUKS2, Btrfs, Snapper or equivalent | Restore root, package state, home config Git revision and boot artifacts coherently; test independently bootable fallback |
| Desktop | Hyprland, Fuzzel, Mako, Hypridle, Hyprlock, optional Waybar | Current syntax verified at installation; no blur, shadows, persistent effects or third-party shell |
| Terminal | Ghostty, Fish, portable Bash scripts, existing Herdr client | No mandatory tmux duplicate; existing SSH sessions survive disconnects remotely |
| Apps | Firefox/Chrome, PDF viewer, optional study apps | Wayland, native VA-API validation, web app .desktop entries |
| System services | NetworkManager, PipeWire/WirePlumber, XDG portals, keyring, optional Bluetooth | Only enable necessary services; correct screen lock and screen sharing |
| Hardware | Mesa/vulkan-radeon, firmware, microcode, TLP candidate, zram-generator | One power policy owner; supported sysfs only, measured settings |
| AI | Shared ~/.agents/AGENTS.md and skills with harness-specific adapters, mise when compatible | User-level CLI, no standing unrestricted root; secrets outside Git |
| Connectivity | Optional Tailscale, SSH, existing remote sessions and gateways | Public repo ships no private endpoints or identities |
| Visual | Frozen Tidal Copper Alloy Metallic Edition; [retro bitmap dithering](retro-visuals.md) core artwork; static default after validation, optional finite motion | Theme independent from runtime; no background renderer; clean fallback |

For AI-native controls, inspect and reuse compatible upstream Omarchy modules before writing adapters; see [agentic-os.md](agentic-os.md). Maintain the workstation through [update-policy.md](update-policy.md), not blind automatic package or configuration updates.

## Proposed directory boundaries

    install/        reviewed bootstrap and archinstall template, recovery
    packages/       official manifests; separate reviewed AUR/optional lists
    hardware/       detection + Lenovo 14APU8 profile, opt-in fixes
    stow/           portable user config, non-destructive conflict detection
    scripts/        doctor, power-audit, quick-settings, update
    skills/         shared upstream-first, workstation and diagnostics skills
    themes/         pinned upstream palette imports and optional candidates
    docs/           plans, sources, acceptance evidence

Proposed thin command registry (not implemented): pilot-os doctor, power status, display refresh, theme set, desktop reload, agent list, update, rollback. Each action has explicit argument schema, permission level, availability check and human/JSON output as appropriate. Fuzzel and agent help consume the same registry. Reuse hyprctl, systemctl, wpctl, brightnessctl, existing session tooling; no daemon needed.

Keyboard baseline: Super+Enter terminal; Super+Space launcher; Super+A agent scratchpad; Super+S session selector; Super+H/J/K/L focus; Shift variants move; Super+1–9 workspaces; Super+B browser; Super+V clipboard; Super+, quick settings; Super+/ cheatsheet; Super+Esc lock. Verify conflicts with installed compositor and application defaults; handle clipboard secrets.

The [onboarding runbook](agent-install.md) governs the executable installation sequence, core defaults, grouped approval and local resume state. Read-only helper and first plan/apply bootstrap are available under install/. Native integration and complete acceptance remain implementation targets; see [bootstrap evidence](bootstrap-evidence.md).

## Implementation gates

1. **Core**: inventory, backups and recoverable install plan; VM smoke (not hardware evidence), separate physical installation; verify boot fallback, encrypted volume recovery, Wi-Fi, audio, microphone, camera, internal/external monitors, lock/suspend, wake and offline use. No wipe until accepted.
2. **Laptop acceptance**: 10 native suspend/resume cycles and overnight energy test; inspect AMD sleep stats and logs. Only if native fails, evaluate reviewed model-specific SSDT override as a separate reversible experiment. Do not assume hibernation works. Test browser video decode and conferencing/screen sharing.
3. **Daily workflow**: terminal, browsers, study applications, session reconnection, keybindings and agent scratchpad. Keep heavy builds remote; no local model/server stack by default.
4. **Optional**: pre-rendered retro art and optional welcome/ambient motion, agent crash triage and remote integrations; no animation on battery unless manually requested.
5. **Kernel laboratory**: stock/LTS boot entries remain intact; compare one candidate at a time using the physical acceptance rubric in kernel-performance.md.

Recovery: retain independent bootable stock and LTS images, version user configs in Git, store pre-update package inventory, verify ESP capacity and boot entries, and document a recovery ISO flow. Btrfs root snapshots alone do not restore the ESP, excluded home files, or configuration history. Avoid promising automatic rollback until demonstrated.
