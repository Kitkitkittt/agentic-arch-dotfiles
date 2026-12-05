# Tidal Copper / visual system

2026-12-06, owner-approved final Metallic Edition, not calibrated on physical OLED. Visual identity: gunmetal and blued steel surfaces, polished copper, sunlit gold, anodized titanium, satin platinum and brushed nickel. Inspired by Omarchy's palette-driven templates and Dionysus's animated ASCII system panel; no continuously rendered widget framework.

**Canonical source:** [themes/tidal-copper/colors.toml](../themes/tidal-copper/colors.toml), Tidal Copper Alloy — Metallic Edition. This public file contains only portable color values; other applications consume pinned, byte-identical snapshots or generated adapters. Retain Solstice and older local themes as rollback/reference only, not active defaults. Anodized Titanium #85CED1 preserves the Aqua Splash-inspired shade; these flat digital colors evoke finishes rather than specifying calibrated metal or Pantone values. Do not expose private source URLs, machine inventory or tokens here.

For Omarchy, copy the canonical TOML to `~/.config/omarchy/themes/tidal-copper-alloy/colors.toml` and select the theme in its native menu; use its supported templates rather than duplicating app-specific colors. Prefer opaque terminal surfaces and native terminal ANSI inheritance over overriding terminal colors on remote hosts. ANSI 3 is copper, 11 gold and 6 titanium. No forced system theme or reboot.

## Semantic colors

| Material | HEX | Role |
| --- | --- | --- |
| Gunmetal | `#0F2028` | Main OLED background |
| Blued Steel | `#1B333E` | Raised panel |
| Polished Copper | `#FF9360` | Primary actions and identity |
| Sunlit Gold | `#FFD166` | Warnings and meaningful highlights |
| Anodized Titanium | `#85CED1` | Navigation and connectivity |
| Satin Platinum | `#E3E5E2` | Main foreground |
| Brushed Nickel | `#9CB4BA` | Muted metadata |

Selection remains `#24404A`; bright platinum is `#F4F6F4`. Keep the existing status colors (green success, gold warning, red error) and ANSI roles. Metallic names are a design vocabulary, not a reason to change status meanings. Treat this palette as frozen: future UI work consumes it instead of inventing independent palettes. Historical variants are rollback-only. Changes require an explicit owner decision or a demonstrated accessibility defect.

## Three workstation states

- Work: opaque terminals, no blur or decorative motion, minimal status bar; focus and workspace via keyboard.
- Command: a keyboard-accessible system/agent/session selector through existing tools; not a second dashboard or daemon.
- Ambient: optional ASCII landscape or audio spectrum, explicit invocation and AC-only default. Screen lock and display power-off remain active. No animation on every terminal launch or remote/agent output.

## Art

Earlier draft motif: copper sun above dark water and a thin aqua horizon. The owner intends to revise the artwork; this motif is not final. See [ASCII animation design lab](ascii-animation.md) for distinct directions, asset separation, upstream candidates and promotion criteria. Generate finite frames or use TerminalTextEffects (pinned compatible release) for a short welcome/theme reveal. Use Fastfetch cached system info for an optional panel. Keep animations TTY-only, skip CI/SSH/noninteractive contexts by default, limit fps/duration, allow keypress exit, restore cursor and terminal state on all exits, obey NO_COLOR and reduced motion. Do not consume stdin intended for applications. Never include private telemetry in public demos.

Reuse Omarchy's semantic palette/template approach (Ghostty, Fuzzel, Hyprland current syntax, optional Waybar, Herdr). Generate files deterministically, verify overrides, backup user configs, serialize switches and avoid auto-syncing remote machines by default. Reuse existing tools for application and agent views. No Quickshell/EWW mandatory dependency.

Acceptance: inspect contrast, confirm physical OLED appearance in bright/dim environments, check syntax/status distinctions and screenshot/visual acceptance. Test terminal cursor restoration and exit; record actual overhead. Keep previous local themes available for rollback; canonical selection does not imply deployed acceptance. No physical theme or animation testing performed yet.

Upstream references:
- https://github.com/omacom/omarchy/blob/quattro/docs/theming.md
- https://github.com/pewdiepie-archdaemon/dionysus/blob/dionysus/dotfiles/neofetch/animated-neofetch.sh
- https://github.com/ChrisBuilds/terminaltexteffects
- https://github.com/fastfetch-cli/fastfetch
- https://ascii.rest/
- https://github.com/karlstav/cava
