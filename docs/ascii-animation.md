# ASCII / character-art animation design lab

**Superseded as primary direction on 2026-12-06.** See [retro-visuals.md](retro-visuals.md) for the owner-approved core retro bitmap dithering language. The following 2026-12-05 ASCII exploration is retained as historical/secondary research only. Do not implement it as the default art module or use it to override the new spec. Earlier copper-sun/water artwork remains a draft; exact art is not selected.

Canonical [Tidal Copper Alloy](../themes/tidal-copper/colors.toml) stays unchanged. Art may explore alternative palettes in isolated previews; never silently change the system palette.

## Creative experiments (not selected)

| Direction | Experiment |
|---|---|
| Cinematic landscape | Layered horizons, architecture, abstract light, sparse deliberate motion |
| Retro terminal | Vector-like line art, mechanical instruments, character-density gradients |
| Abstract generative | Particle fields, flowing contours, mathematical forms, typography |
| Pixel/ASCII hybrid | Sampled imagery using text cells, negative space and ANSI color |

Explore distinct compositions and motion rhythms before final selection; avoid defaulting to a literal logo or generic hacker aesthetic. Static frames should also work as artwork. Keep coding and reading surfaces quiet.

## Upstream references

- [ascii.rest](https://ascii.rest/) — animated character-art scenes and exploration interface.
- [ascii-motion](https://github.com/zgyk4167/ascii-motion) — candidate authoring/editing tool.
- [TerminalTextEffects](https://github.com/ChrisBuilds/terminaltexteffects) — finite event/text animation.
- [Chafa](https://github.com/hpjansson/chafa) — image-to-character conversion.
- [Fastfetch](https://github.com/fastfetch-cli/fastfetch) — static/cached system panel.
- [Dionysus animated-neofetch](https://github.com/pewdiepie-archdaemon/dionysus/blob/dionysus/dotfiles/neofetch/animated-neofetch.sh) — cached system data alongside frames.
- [CAVA](https://github.com/karlstav/cava) — optional manually invoked music visualization.
- [Omarchy](https://github.com/omacom/omarchy) — ASCII and theme patterns.

Recheck exact versions, formats, export/playback capabilities, dependencies and licenses. Use original or explicitly reusable art. Prefer compatible upstream authoring/playback to a new engine.

## Historical proposed ASCII asset separation (not implemented; use art/retro-visuals for new work)

Keep editable sources and previews outside mandatory stow/core. After owner approval, an opt-in art/ascii/ module can contain source/, scenes/, exports/ and a manifest for dimensions, glyphs, palette references, frame timing, provenance/license and static fallback. Separate player from theme renderer; preserve existing app adapters. Never commit private telemetry or endpoints. Prefer deterministic exports.

## Runtime policy

| Context | Behavior |
|---|---|
| Normal terminal launch, SSH, CI, noninteractive | No animation or output pollution |
| Manual preview/welcome | Explicit, finite, interruptible; static fallback |
| Theme switch/agent attach | Optional short effect after owner selection; no workflow delay |
| Ambient | Explicit opt-in, AC only by default; yield to lock and display-off |
| Battery, reduced-motion, NO_COLOR | Skip automatic motion; static/plain fallback |

Candidate preview limits: welcome 1–2 seconds; art 10–15 fps; brief effects at most 20 fps. These are design targets, not measured results. No persistent animation daemon, terminal palette mutation on remote hosts, input interception or screen kept awake for decoration. Restore cursor, attributes and terminal mode on cancellation/exit; handle resize and unsupported terminals. No audio or telemetry collection without explicit consent.

## Revision and promotion

1. Explore distinct static frames and motion studies; owner chooses/revises direction.
2. Export editable sources and previews; assess actual terminal/OLED contrast, density and motion.
3. Evaluate pinned upstream playback, cancellation, resize, TTY guards, runtime overhead and energy.
4. Promote only approved art as a reversible optional module; keep the core, palette and hardware setup independent. Document evidence and attribution.

No artwork, player or animation packages added in this planning pass. See [visual system](visual-system.md).
