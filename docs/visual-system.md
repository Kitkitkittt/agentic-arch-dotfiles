# Tidal Copper / visual system

2026-12-05, proposed, not calibrated on physical OLED. Visual identity: neutral OLED charcoal, warm ivory, reflected copper, independent gold and restrained aqua navigation accents. Inspired by Omarchy's palette-driven templates and Dionysus's animated ASCII system panel; no continuously rendered widget framework.

Retain Sunlit as the existing upstream theme/fallback. Solstice is a candidate, not a deployed replacement. The authoritative shared palette remains in its existing source until the owner promotes this variant. Import approved snapshots into this repository rather than maintaining two divergent canonical palettes. Do not expose private source URLs or tokens in this public repository.

Candidate: [themes/tidal-copper/variants/solstice.toml](../themes/tidal-copper/variants/solstice.toml). Aqua is an artistic adaptation, not a calibrated Pantone value.

## Semantic colors

Copper = primary identity/action, gold = meaningful highlighted values, aqua = navigation/connectivity, green = success, red = errors, gray = muted. Do not depend on color alone for status. Separate ANSI yellow, orange and cyan. Ensure text remains readable on base and selection backgrounds; validate physically and in 16-color/256-color/truecolor terminals before promoting.

## Three workstation states

- Work: opaque terminals, no blur or decorative motion, minimal status bar; focus and workspace via keyboard.
- Command: a keyboard-accessible system/agent/session selector through existing tools; not a second dashboard or daemon.
- Ambient: optional ASCII landscape or audio spectrum, explicit invocation and AC-only default. Screen lock and display power-off remain active. No animation on every terminal launch or remote/agent output.

## Art

Original motif: copper sun above dark water and a thin aqua horizon. Generate finite frames or use TerminalTextEffects (pinned compatible release) for a short welcome/theme reveal. Use Fastfetch cached system info for an optional panel. Keep animations TTY-only, skip CI/SSH/noninteractive contexts by default, limit fps/duration, allow keypress exit, restore cursor and terminal state on all exits, obey NO_COLOR and reduced motion. Do not consume stdin intended for applications. Never include private telemetry in public demos.

Reuse Omarchy's semantic palette/template approach (Ghostty, Fuzzel, Hyprland current syntax, optional Waybar, Herdr). Generate files deterministically, verify overrides, backup user configs, serialize switches and avoid auto-syncing remote machines by default. Reuse existing tools for application and agent views. No Quickshell/EWW mandatory dependency.

Promotion: inspect contrast, confirm physical Yoga OLED appearance in bright/dim environments, check syntax/status distinctions and screenshot/visual acceptance. Test terminal cursor restoration and exit; record actual overhead. Keep current Sunlit available and rollback to its exact palette revision. No physical theme or animation testing performed yet.

Upstream references:
- https://github.com/omacom/omarchy/blob/quattro/docs/theming.md
- https://github.com/pewdiepie-archdaemon/dionysus/blob/dionysus/dotfiles/neofetch/animated-neofetch.sh
- https://github.com/ChrisBuilds/terminaltexteffects
- https://github.com/fastfetch-cli/fastfetch
- https://ascii.rest/
- https://github.com/karlstav/cava
