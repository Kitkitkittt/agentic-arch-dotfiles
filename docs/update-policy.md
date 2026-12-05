# Rolling workstation and upstream maintenance

Status: design, 2026-12-05. Keep the stack evolving without blindly applying upstream changes. Native Arch remains rolling; planning updates in Git are separate from physical deployment. No executable updater/timer implemented yet.

Canonical repository: https://github.com/Kitkitkittt/agentic-arch-dotfiles. Existing clones may still use the old URL; inspect the remote and update only the intended repository after confirming the rename. Do not reset local work. Onboarding and maintenance share the same permission and local checkpoint principles; never run a package upgrade in the middle of an active agent provisioning session.

## Two maintenance loops

1. **Upstream review (weekly, off laptop where possible).** Read current main, FOR_AI.md, existing manifests/locks/evidence and prior review notes. Check Omarchy stable releases, relevant development changes and module diffs, Arch news/security and package changes, Hyprland/Quickshell configuration compatibility, OpenCode and selected harnesses, Lenovo/AMD suspend and GPU fixes, TLP and scheduler regressions. Ignore unrelated apps and cosmetic churn. Record actionable changes with exact source URL, release date/tag or commit, affected component, compatibility, risk, proposed change and acceptance/rollback. Update planning notes only when materially useful; don't promote an untested dependency or fabricate release/benchmark evidence. Suggested maintenance log: docs/upstream-review.md. Commit scoped public docs to main only when authorized and after checking current blob SHA; do not expose private data or overwrite active work.
2. **Local upgrade (owner-approved maintenance window).** Read Arch news and current package status, fetch repository changes without auto-applying, report module/manifest/config diff, ensure AC power, adequate disk/ESP space, known-good fallback and no active local jobs. Snapshot root and record current config revision, boot artifacts, package inventory and recovery instructions. Run a full Arch upgrade, review AUR rebuilds and update managed modules with their single selected package manager. Apply reviewed, idempotent migrations in dependency order, with conflict backups. Run the integrated workstation acceptance check; reboot only with approval and verify physical hardware and recovery before declaring success. On failure preserve evidence and restore coherent state. Do not downgrade random packages into an unsupported partial upgrade.

## Proposed commands (not yet implemented)

    pilot-os update check     # read-only, cached status; no installs
    pilot-os update plan      # package, module and config deltas, blockers and approvals
    pilot-os update apply     # explicitly approved transaction
    pilot-os doctor           # local diagnostics, safe redacted output
    pilot-os rollback         # reviewed recovery flow, not guaranteed until tested

Do not implement a new package manager or update daemon. Prefer checkupdates (pacman-contrib) for safe check-only package polling, git fetch for repo review, native pacman full upgrades, and existing runtime-manager commands for tools. Check exact installed versions and supported interfaces. Updating OpenCode via pacman and mise simultaneously is forbidden; no mid-session upgrades to a running agent. Firmware changes require a separate decision. No scheduled unattended root upgrades, kernel switches, power profile rewrites, destructive config resets or third-party code execution. Optional notification/check timer should be low-frequency, event-driven where possible, back off offline and defer on battery; never interrupt work. Do not claim the monitor changes the actual laptop.

## Module refresh rules

Store immutable source revisions and inventory for adopted components (see agentic-os.md); unadopted candidates stay unpinned and disabled. Compare upstream diff against local patches and actual installed versions; replace custom wrappers with upstream fixes when possible. Prefer stable releases; use release candidates/edge only to resolve a demonstrated issue and retain rollback. Keep last working revision and independently bootable stock/LTS kernel, verify ESP and excluded home config restoration; Btrfs snapshot alone is insufficient. A new candidate goes through focused standalone compatibility checks plus one real integrated end-to-end acceptance run, not mandatory multi-stage CI. Do not conflate Git commit with deployment.

## Sources
- https://omarchy.org/manual/updates/
- https://omarchy.org/manual/ai/
- https://archlinux.org/news/
- https://security.archlinux.org/
- https://wiki.archlinux.org/title/System_maintenance
- https://man.archlinux.org/man/checkupdates.8.en
- https://github.com/omacom/omarchy/releases
- https://github.com/hyprwm/Hyprland/releases
- https://github.com/lucagoc/yoga-14APU8-linux

Review dates, exact revisions and actual evidence go in the maintenance log. No scheduled laptop upgrade or physical validation has been performed.
