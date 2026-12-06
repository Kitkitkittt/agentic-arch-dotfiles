# Tidal Copper Alloy — Dither visual system

**Decision: owner-approved core visual direction, 2026-12-06.** Retro limited-palette bitmap imagery, with deliberate pixelation and dithering, replaces ASCII as the primary artwork language of Agentic Arch. Exact scenes, artwork and playback implementation remain open for creative selection and validation. This decision does not approve new packages, live shaders or workstation deployment.

Canonical color source: [Tidal Copper Alloy — Metallic Edition](../themes/tidal-copper/colors.toml), unchanged. The core UI remains modern, sharp, keyboard-first and readable. Apply the retro effect to artwork and decorative assets, never indiscriminately to text, code, PDF content, browser pages, controls, or the entire compositor. Static dithered assets become the intended default visual profile after acceptance; plain Alloy must remain a fully functional fallback. Motion is optional, not a core runtime dependency.

## Art direction

Think early Macintosh bitmap graphics, cinematic limited-color photography, geometric ordered patterns and atmospheric retro computing. Prefer deliberate silhouettes, tonal separation, negative space, sharp pixel edges and restrained metallic accents. Not generic CRT distortion, hacker rain, text-character conversion or pixel-font overload. Avoid a mandatory logo or sunrise motif. ASCII, character art, scanlines, posterization, grain and CRT references may appear selectively, but dithering is the default. No flashing effects or distortion over essential UI.

Use two-tone studies, four-color scenes and a six-color signature set drawn only from the canonical palette. Resolve symbolic roles from TOML at render time; do not maintain another set of independent hex values.

| Role | Palette key | Art use |
|---|---|---|
| Gunmetal | background | Main dark field |
| Blued Steel | lighter_background | Shadow and midtone planes |
| Polished Copper | accent | Primary reflected light / identity |
| Sunlit Gold | yellow | Sparse brilliant highlights |
| Anodized Titanium | cyan | Cool accents and atmosphere |
| Satin Platinum | foreground | Lightest major tonal plane |

Two-tone: Gunmetal + Satin Platinum, or Gunmetal + Polished Copper. Four-color candidate: Gunmetal, Blued Steel, Copper, Platinum. Six-color: all six above. Other approved canonical colors may be used when a scene requires them, but maintain existing semantic status colors in UI. Metallic Edition remains frozen; artistic experiments with other palettes are isolated previews, not automatic theme revisions.

## Algorithm selection

Reference: [Harto Atelier, Floyd-Steinberg vs Atkinson vs Bayer: Dithering Algorithms Compared](https://www.harto.tools/blog/best-dithering-algorithms-compared), published 2026-03-31, reviewed 2026-12-06. Ordered dithering uses repeated thresholds; error diffusion propagates quantization error through nearby pixels. The article compares their tradeoffs; the mapping below is our project design decision, not a universal quality ranking or measured performance result.

| Algorithm | Intended role | Tradeoff |
|---|---|---|
| Bayer ordered | Default for animated assets, wallpapers, geometric retro illustrations | Predictable grid texture; may be too regular on portraits or gradients |
| Atkinson | Two-tone portraits, bitmap silhouettes, lock-screen illustrations and icons | Strong tonal separation; may discard highlight/shadow detail |
| Floyd–Steinberg | Photographic stills and more organic texture | Fine tonal detail; may form directional artifacts and moving noise in clips |
| Sierra Lite / Sierra | Alternative for stills or clips when error diffusion is preferred | Compare perceived quality, flicker and export cost |
| Jarvis–Judice–Ninke / Stucki | Optional high-detail still-image studies | Wider diffusion kernels; additional processing; no runtime requirement |
| None / posterize | Comparison baseline, flat illustrations or fallback | No patterned reconstruction of gradients |

Default experiment: Bayer with an 8x8 threshold pattern (matches FFmpeg paletteuse), compare 4x4 only with a tool that actually supports it; tune pattern strength. Atkinson and Floyd–Steinberg are mandatory comparison treatments for the first art study, not required installed dependencies. Use a fixed spatial pattern and fixed palette across each clip; don't randomly reseed or dynamically regenerate palettes each frame. Ordered dithering can still shimmer on moving edges; compare actual temporal stability. Error diffusion is not forbidden in animation; promote it only if the result is visually better and stable.

## Pixel geometry and motion

The target internal OLED is reported as 2944×1840 (16:10); confirm actual display modes. Candidate exact integer-scaled source grids: 368×230 (8x, bold), 736×460 (4x, default art study), 1472×920 (2x, fine). For other aspect ratios use crop/pad with a safe composition, not distortion; adapt grids to the actual display. Downsample intentionally using a suitable resampling method, dither at source resolution, then upscale by integer nearest-neighbor to preserve pixel blocks. Do not blur the final dither. Avoid adding dithering again after scaling. A 12–15 fps motion study and 1–2 s event reveal are provisional design targets; adapt to the content. Static wallpaper/lock assets do not need a running animation player.

## Surface application

| Surface | Design rule |
|---|---|
| Wallpaper | Default intended signature: dark, static dithered cinematic image, with low visual density where panels overlap |
| Lock screen | Static dithered artwork; native sharp password prompt, focus and accessibility |
| Welcome / desktop overview | Optional finite pre-rendered bitmap sequence; never block login or terminal startup |
| Fastfetch / system info | Static bitmap beside real text if terminal supports a compatible image protocol; plain text fallback |
| Fuzzel, Waybar, Mako, Hyprland, terminal | Keep current native Alloy surfaces, typography and readable status colors; optional small pre-rendered art, no postprocessing of UI |
| Optional Quickshell / dashboard | Reuse approved bitmap assets, no persistent renderer; no duplicate shell services |
| Ambient / screensaver | Explicit opt-in, AC-only default, bounded clip; obey lock, DPMS and existing idle policy |
| Study, code, browser, PDF, capture | No aesthetic transform of functional content; transform explicit copies only |

Power constraints: pre-render on demand, preferably off the laptop for heavy exports. No full-screen compositor shader, always-on GPU canvas, animated wallpaper by default, background playback daemon or forced video decode. Static art does not make the screen draw zero power; compare OLED average luminance, actual W and readability. No fake OLED protection by animation; display-off wins. On battery, reduced-motion, SSH, CI and noninteractive tasks, use quiet static/plain fallback. Explicit local animation must be finite, cancellable and avoid audio capture, input interception, remote palette mutation and stdout pollution.

## Upstream-first workflow

1. Select an original or appropriately licensed still/short clip; maintain attribution, source hash and editable source. The earlier sunrise scene is not mandatory.
2. Compose/crop, tone-map and downsample; select a fixed palette subset from canonical TOML; compare algorithms on identical inputs.
3. Preview via [Harto Dithering Tool](https://www.harto.tools/tools/transform/dither) and [Ditherer](https://github.com/gyng/ditherer) (browser filter-chain exploration). Use non-sensitive sources and verify local processing before private media; do not assume a hosted tool is safe just because it runs in a browser. Inspect current licensing and export features before adoption.
4. Prefer [FFmpeg paletteuse](https://ffmpeg.org/ffmpeg-filters.html#paletteuse) for reproducible bitmap/video export and native tools for playback. Upstream documents bayer, floyd_steinberg, sierra2_4a and atkinson; installed builds may differ. Verify with ffmpeg -hide_banner -h filter=paletteuse and pin/record the actual tool version. Its palette input is 256 pixels, so build it from the selected fixed colors (repeat as needed, handle transparency explicitly); do not substitute a per-frame palettegen output or silently add colors. Test exact unique output RGB values on lossless frames. Use lossless PNG for stills and reference frames; evaluate animation format/player (e.g. hardware-decodable video for optional local playback) after visual and power checks. Lossy codecs/chroma subsampling may alter colors and pixel edges; do not claim exact palette fidelity from lossy output.
5. Retain one generator/source of truth, no bespoke shader engine unless a measured need arises. Art tools remain authoring/export dependencies, not core installed services.

Additional inspiration: [owner-supplied retro effect tutorial](https://youtu.be/3XlO5J7XorI), earlier review identified dithering but did not play the original video. [ASCII research archive](ascii-animation.md) is secondary only.

## Proposed repository boundary (not implemented)

    art/retro-visuals/
      sources/        editable or externally referenced licensed sources
      presets/        algorithm, grid, palette roles, preprocessing, timing
      exports/        approved small static assets / bounded clip references
      previews/       comparable visual studies, excluded from installed profile
      manifest.toml   source/license, input/output hashes, tool/version,
                      grid, palette revision/roles, algorithm/parameters,
                      timing, surface target, static fallback

Keep bulky/private media out of public Git; use metadata and local paths excluded from version control as appropriate. Separate deterministic export from current scripts/render-theme. Never run a renderer from shell login or mandatory core bootstrap. A missing art asset must fall back to plain Alloy, not fail workstation setup. Promote selected static files through a small reviewed Stow/desktop integration only after owner approval and graphical checks; no changes to existing generated theme files in this decision.

## Acceptance and next experiment

- First create a matched contact sheet and short motion study from one permitted image/clip, using Bayer, Atkinson, Floyd–Steinberg and undithered baseline at the same grid, framing and palette; owner selects exact visual treatment.
- Verify output dimensions, nearest-neighbor scaling, fixed palette membership in lossless exports, readable dark/bright regions and no disruptive temporal flicker. Preserve source/license, exact parameters and reproducible commands.
- Compare plain Alloy against static art on actual OLED and optional bounded playback at matched brightness; measure idle power, wakeups, memory, launch time and input latency. Proposed rule: static artwork introduces no permanent rendering process; stop playback on exit/idle/battery policy. No numeric performance guarantee yet.
- Verify native lock/unlock, display-off, cancellation, remote/TTY fallback, and reversible removal; retain current configuration and independently bootable recovery. Core native Arch acceptance remains P0; static dither identity is required in visual design but must not block a working OS while assets are unapproved.

Status: documented, not implemented or deployed. No source imagery, final art, exported motion, new package, or runtime test in this change.
