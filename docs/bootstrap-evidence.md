# Bootstrap milestone 1 — development evidence

Starting base 83b2f871c91f20972f9f788c1375ce169af066f0. Zero open PRs at inspection. Canonical Alloy palette and Yoga suspend investigation preserved.

Implemented package manifests, plan/approved user-config apply, Stow tree, theme generator, doctor, recovery guide, local session clipboard controls and workstation skill. Root package transaction is printed, never executed by bootstrap. No system service enablement, boot changes, AUR, firmware, TLP or experimental scheduler apply. Clipboard starts off, stores only in XDG_RUNTIME_DIR; pause before secrets; no secret-detection guarantee. No remote sync.

Exact bootstrap.py blob 5a49b4adf8aea76783169bea962a9d46b8668fef: Python 3.13.5 in Debian container, py_compile, seven isolated tests (manifest validation, link new/conflict/linked/unsafe parent, hash determinism, stale approval, missing package, config conflict, unsupported Hyprland), help, root rejection exit 1. Passed. Tests did not execute pacman or Stow. Native Arch, full Stow run, compositor parsing, clipboard service, theme application and physical acceptance remain NOT RUN. This is a versioned declarative profile, not a frozen Arch package archive; actual package versions recorded in receipt.

Sources checked 2026-12-05:
- https://wiki.hypr.land/0.57.0/configuring/core/
- https://wiki.hypr.land/0.57.0/configuring/core/dispatchers/
- https://github.com/hyprwm/Hyprland/blob/main/example/hyprland.lua
- https://wiki.hypr.land/hypr-ecosystem/user/hypridle/
- https://wiki.hypr.land/hypr-ecosystem/user/hyprlock/
- https://wiki.hypr.land/hypr-ecosystem/user/hyprpolkitagent/
- https://ghostty.org/docs/config/reference
- https://man.archlinux.org/man/fuzzel.ini.5.en
- https://github.com/sentriz/cliphist
- https://man.archlinux.org/man/wl-paste.1.en
- https://www.gnu.org/software/stow/manual/stow.html

Next: disposable native Arch VM full plan → approved Pacman → re-plan → Stow → session → doctor → repeat → rollback. Then real Yoga acceptance. Advanced shortcuts, session-client integration, power profile, Omarchy adapters and Quickshell remain incomplete.
