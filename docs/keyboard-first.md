# Keyboard-first workflows

Planning baseline, 2026-12-05. One implementation per capability; avoid redundant resident processes. Pointer remains available for accessibility and complex forms.

| Capability | Baseline | Optional alternative |
|---|---|---|
| App/command launcher | Fuzzel | Vicinae integrated launcher and search |
| Clipboard | wl-clipboard + cliphist + Fuzzel | Clipse TUI or Vicinae; choose one history store |
| Snippets | Nonsecret text files + Fuzzel/fzf | Vicinae snippets or espanso after Wayland review |
| Browser | Native shortcuts + optional Vimium | Tridactyl on Firefox |
| Shell/navigation | Fish, fzf, zoxide, rg, fd, existing Herdr | Atuin local history, no default sync |
| Files | Yazi, fd/fzf | Optional graphical manager |
| PDF reading | Zathura or native browser viewer | Compare annotation and form support |
| Capture | grim, slurp, wl-copy | Optional Tesseract OCR |
| System control | Fuzzel menus over existing commands | Vicinae if it replaces, not duplicates, baseline |
| Remapping | XKB and compositor bindings | keyd/Kanata only if necessary |

Clipboard: one local history store, bounded retention and entry size, text/image support, delete/clear/pause and visible pause state. Keep private history out of Git and remote sync. Do not automatically expose clipboard to AI, inject keystrokes, execute clipboard content or assume secret detection is reliable. Pause before copying secrets; verify supported sensitive hints and exclusions; preserve terminal paste protections. If choosing Clipse or Vicinae, disable competing history listeners and auto-paste. Verify exact upstream features and version before configuring.

Proposed keys: Super+V history, Super+Shift+V snippets, Super+Ctrl+V privacy pause, Super+E files, Super+F file search, Super+Shift+F content search, Super+Tab windows, Super+P region capture, Super+Shift+P OCR, Super+/ searchable keybinds. Existing architecture bindings remain. Check conflicts, preserve app-native copy/paste and Vietnamese IME. Do not globally intercept Ctrl+C/V.

## Follow-up roadmap

See [Omarchy-inspired feature roadmap](omarchy-feature-roadmap.md) for proposed unified clipboard modifiers, annotation/OCR and system controls. Current implemented Super+V history and Super+Ctrl+V controls remain unchanged. Evaluate app-aware shortcuts and preserve native terminal interrupt/paste before any coherent migration.

Acceptance: launch/switch apps, navigate workspaces, attach remote session, locate files/content, retrieve text/images, multiline safe paste, delete/clear/pause history, capture/OCR, lock/logout and restart. Measure launcher latency, idle memory/wakeups and battery before promoting a larger launcher.

Upstream:
- https://github.com/vicinaehq/vicinae
- https://github.com/sentriz/cliphist
- https://github.com/savedra1/clipse
- https://github.com/bugaevc/wl-clipboard
- https://github.com/hluk/CopyQ
- https://github.com/philc/vimium
- https://github.com/tridactyl/tridactyl
- https://github.com/sxyazi/yazi
- https://pwmt.org/projects/zathura/
- https://github.com/junegunn/fzf
- https://github.com/ajeetdsouza/zoxide
- https://github.com/atuinsh/atuin
- https://github.com/espanso/espanso
- https://github.com/rvaiya/keyd
- https://github.com/jtroo/kanata
- https://github.com/tesseract-ocr/tesseract

No live implementation or physical validation yet.
