# Omarchy-inspired daily-use roadmap

2026-12-05. Planning backlog, not deployed. Baseline: fef3fcf8e045f509318442dedc30739a79e396ac. Preserve the current bootstrap and canonical Tidal Copper Alloy palette.

Reference: [NetworkChuck's Omarchy feature walkthrough](https://youtu.be/2IDjteRQgMQ). Prior review used a secondary video summary and upstream documentation; the original transcript was unavailable. This is a selected proposal list, not a verified exhaustive transcript. Check exact upstream version, dependencies, license and standalone compatibility before importing.

| Priority | Scope |
|---|---|
| P0 | Native Arch VM acceptance, repeatable apply/rollback, Yoga physical suspend/recovery |
| P1 | Unified keyboard/clipboard, capture/annotation/OCR, app registration, system controls |
| P2 | Shared agent skills, remote session reconnection, file transfer, command discovery |
| P3 | Aether, optional Quickshell and pre-rendered retro-dithered art (core visual direction; motion optional) |
| P4 | Dictation, recording, media and multimodal capture |

## Daily workflow

- Capture: retain Grim/Slurp/wl-copy fallback; evaluate standalone [Omasnap](https://github.com/omacom/omasnap). Check exact release support for annotation, redaction, OCR, scrolling/window capture; use focused upstream tools such as Tesseract or QR decoder if needed. Local by default; no automatic uploads, agent ingestion or opening decoded QR URLs. Verify redaction removes underlying content before sharing.
- Clipboard: one Cliphist history backend. Test text/image MIME round trips, size/retention, pause, delete, clear and sensitive hints. History opt-in, never assume every secret is labeled. Improve previews without adding another store. No automatic paste, execution or cross-device clipboard sync.
- Keyboard: retain current Super+V history and Super+Ctrl+V control menu until coherent migration. Candidate hierarchy: Super+C/V/X app-aware copy/paste/cut, Super+Ctrl+V history, Super+Ctrl+Shift+V privacy, Super+Ctrl+C capture menu, Print screenshot, Ctrl+Print OCR, Alt+Print recording. Review with owner; preserve native Ctrl+C terminal interrupt, paste, Vietnamese IME, accessibility and AI image input. No blanket keystroke injection.
- System menu: Fuzzel over typed native actions; nmcli, bluetoothctl, wpctl/PipeWire, Hyprland IPC, Mako DND, optional Hyprsunset and bounded systemd-inhibit. Verify actual recovery operations, confirm disruptive actions, detect active SSH/jobs, never reset devices blindly or weaken lock/sleep policy.
- Application registry: standard .desktop entries from a single nonsecret manifest, supporting browser apps and TUIs (existing OpenCode/Yazi, optional Herdr/hc-tui, Lazygit, Btop). Use local overrides for private endpoints, personal URLs and identities. Validate Exec escaping; never interpolate arbitrary inputs into shell. No mandatory new daemon.

## Optional upstream candidates

| Source | Candidate use |
|---|---|
| [Omarchy AI](https://omarchy.org/manual/ai/) and [source](https://github.com/omacom/omarchy) | Reuse compatible shared skills, app registration, command discovery, diagnostics and recovery patterns |
| [LocalSend](https://github.com/localsend/localsend) | Explicit user-initiated device file transfers; no auto-accept |
| [Hyprsunset](https://github.com/hyprwm/hyprsunset) | Night light, disable when color accuracy matters |
| [GPU Screen Recorder](https://git.dec05eba.com/gpu-screen-recorder/about/) | Evaluate AMD/Wayland capture and power |
| [FFmpeg](https://ffmpeg.org/) | On-demand local media conversion |
| [Dua](https://github.com/Byron/dua-cli) | Disk analysis; no automatic deletion |
| [Voxtype](https://voxtype.io/) | Push-to-talk; evaluate offline model, Vietnamese support, existing capture integration |
| [Aether](https://github.com/omacom/aether) | Palette exploration/export only; canonical Alloy changes require owner selection |
| [Harto dithering comparison](https://www.harto.tools/blog/best-dithering-algorithms-compared), [Ditherer](https://github.com/gyng/ditherer) and [FFmpeg](https://ffmpeg.org/ffmpeg-filters.html#paletteuse) | Core artwork language; offline export, see retro-visuals.md; authoring tools optional |
| [Chafa](https://github.com/hpjansson/chafa) and [TerminalTextEffects](https://github.com/ChrisBuilds/terminaltexteffects) | Secondary character art only; see ascii-animation.md |
| [Quickshell](https://quickshell.org/) | Optional integrated presentation profile, not a second OS backend |

The owner-approved visual direction is now retro bitmap dithering, not ASCII. See [retro-visuals.md](retro-visuals.md). Static art should become default once validated; no new core service or delay to P0 acceptance.

## Integration and acceptance

P0 before optional additions. Reuse existing manifests, Stow, renderer and agent skill infrastructure. Prefer official packages or reviewed pinned upstream modules, not the entire Omarchy distro. Record dependency graph, license, immutable revision, permissions, actual checks and rollback. Quickshell replaces overlapping status/notification components if adopted; never duplicate clipboard storage, power policy or agent orchestration. Keep Fuzzel/Mako/Waybar fallback.

Measure native integrated functionality, memory, wakeups and power before promotion. Keep proposed modules out of core packages until validated. No keymap, package, palette, installer or hardware changes authorized by this roadmap alone. No optional modules executed or installed in this documentation pass.
