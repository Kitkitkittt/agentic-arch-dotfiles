# Agent-assisted installation and recovery runbook

Status: onboarding and first bootstrap assets implemented; native Arch integration and hardware acceptance pending. This is the authoritative execution sequence for a user who explicitly requests provisioning on an installed Arch system. The agent must implement missing deterministic assets in the authorized local checkout, review them, then continue to execution rather than hand back a generic plan. Read [AGENTS](../AGENTS.md) for the authorization boundary.

## 0. Human handoff: minimal Arch to a working agent

Back up important data and recovery credentials. Boot the official Arch ISO, run archinstall, choose the disk/encryption/filesystem/user/network/firmware and bootloader yourself. Install the minimal profile, NetworkManager, the normal sudo-capable user and applicable microcode; select stock and LTS kernels if appropriate and preserve a bootable recovery path. Do not ask an AI to partition an unverified disk. Reboot into the installed Arch terminal and log in as the normal user. Prefer a separate physical install or test disk before replacing a daily driver.

On x86_64 native Arch, with working network and after reading current Arch news, run:

    sudo pacman -Syu --needed git python opencode
    git clone https://github.com/Kitkitkittt/agentic-arch-dotfiles.git
    cd agentic-arch-dotfiles
    bash install/onboard.sh --check
    opencode

Use an existing checkout if present; inspect its status and remote first. Do not clone over it or reset dirty work. OpenCode is in Arch Extra as checked 2026-12-05; recheck availability before installing. In the TUI, connect a provider with /connect and select a model with /models. For TTY-only authentication use a supported device-code flow on a trusted browser/phone, or enter an API key in the local provider prompt. Do not paste keys, recovery codes or auth files into an AI chat. No AI account, desktop login, remote node or provider is required by the repository itself. An already authenticated alternative CLI agent works too.

Before granting tool access, review the installed harness's project permission policy. Current OpenCode V2 uses ordered permissions with shell and external_directory actions; V1 uses different names. Confirm the installed version and official docs. Start with shell/external-directory ask and narrow allowances for reviewed routine operations. Do not select blanket persistent approvals, grant passwordless sudo, run as root, or assume a permission dialog is a security sandbox. User runs specific reviewed privileged batches manually or explicitly approves them through the harness.

Paste the prompt printed by bash install/onboard.sh --prompt. If the agent is already running elsewhere, give it the canonical URL and explicitly say to set up this installed Arch workstation. Link-only/read-README requests remain read-only.

## 1. One onboarding contract, three modes

- INSPECT: read the repository, links and current state; no writes or live installation. Default for a URL or "check README" only.
- DEVELOP: when authorized to implement repository assets, do so and validate in a disposable environment; no live target deployment.
- PROVISION: explicit instruction to set up the current installed Arch machine. Read the target locally, verify it is the intended machine, prepare and apply approved deterministic installation assets. This is not permission to reformat, change firmware/boot policy, access credentials, push public commits or deploy elsewhere.

Do not spend a turn asking the owner about preferences already specified in the core profile. Choose boring, reversible defaults, state assumptions, and only ask when a choice materially affects safety, identity, irreversible state or the requested outcome. One coherent plan per phase; group package and service commands into specific reviewable batches, not a prompt per package. Approvals cover the displayed operations, not arbitrary later changes. If a privileged action is deferred, complete independent safe work and record the exact blocker.

## 2. Core profile: default unless the owner overrides

Native Arch; stock linux + linux-lts fallback; existing encryption/storage and bootloader preserved; applicable firmware and microcode. Hyprland with the supported installed-version syntax, Fuzzel, Mako, Hypridle/Hyprlock, minimal Waybar, Ghostty, Fish, PipeWire/WirePlumber, NetworkManager, keyring, GTK/Hyprland XDG portals and polkit agent. Start the graphical session from TTY (verified session command); no forced display manager or autologin. Keep a working recovery shell and login shell until Fish is verified. Use upstream packages and configurations; no full Omarchy installer.

Candidate official package groups, not a blindly executable list. Resolve actual availability with installed pacman metadata and official Arch sources, then build reviewed manifests. Hardware-specific names must be selected by detection.

| Group | Candidates |
|---|---|
| Base/tools | git, base-devel, stow, openssh, jq, unzip, rsync, ripgrep, fd, fzf, zoxide, yazi, btop, fastfetch |
| Desktop | hyprland, ghostty, fish, fuzzel, mako, waybar, hypridle, hyprlock, brightnessctl, grim, slurp, wl-clipboard, cliphist |
| Session/audio | networkmanager, pipewire, pipewire-pulse, wireplumber, xdg-desktop-portal, xdg-desktop-portal-hyprland, xdg-desktop-portal-gtk, gnome-keyring, a suitable polkit agent |
| Study/browser | firefox, PDF viewer, fonts, Vietnamese input support selected after detecting existing settings; Chrome optional via reviewed AUR |
| AMD Yoga | mesa, vulkan-radeon, libva-utils, applicable firmware and amd-ucode; verify names, actual CPU/GPU and decode |
| Power | one supported power manager (TLP candidate), zram-generator if justified, periodic fstrim |

Use current Git/Stow conventions for home configuration, preserving existing files. One clipboard history backend (Cliphist by default); local bounded history with pause/clear, snippets and safe paste. Use canonical keyboard spec, native browser shortcuts, file/content search, screenshots, PDF reading and Vietnamese IME. Tidal Copper Alloy — Metallic Edition is the final canonical palette (`themes/tidal-copper/colors.toml`); install it as a distinct theme, preserve the previous local palette, and verify actual terminal appearance before accepting the workstation. Follow [retro visual system](retro-visuals.md): bitmap dithering is the core artwork direction, static art default only after approval and validation, motion optional, ASCII secondary. No global shader or mandatory renderer, no persistent animation on battery. Use clean Alloy fallback if artwork is missing. Install one working agent first; keep existing Herdr/hc-tui and remote session clients optional, discover existing interfaces and avoid new gateways. Shared agent skills and compatible Omarchy modules are reviewed and pinned; no copied distro migrations or credential collectors by default.

Quickshell, Vicinae, Clipse, extra agent CLIs, additional visual modes, remote model integration, custom kernel/scheduler, ACPI overrides, firmware changes and hibernation are opt-in follow-ups. A minimal functional workstation must not depend on any of them. Reuse a compatible upstream module instead of bespoke implementation whenever it has a smaller maintenance and dependency footprint.

## 3. Execution stages and checkpoints

Persist progress privately under the actual user's XDG_STATE_HOME (default ~/.local/state)/agentic-arch-dotfiles/onboarding/. Create directory/files with private permissions (0700/0600); reject unexpected symlinks or ownership. Never put state, auth, raw inventory or logs in public Git. A small local status.json (schema version, checkout revision, profile, current stage, stage outcomes, reviewed plan hash, applied operations, evidence paths and blockers) plus a human-readable next-action note is sufficient. Do not build a workflow daemon. Record the exact command/exit status locally, redacting secrets; never source state as shell code. Only mark a stage complete after its acceptance evidence is observed.

| Stage | Agent action | Gate / evidence |
|---|---|---|
| 01 Target | Read-only onboard.sh check, git status/revision, local hardware and OS inventory, network/time, disk/ESP capacity, power, running jobs | Installed native Arch, normal user, explicit target; abort actual mutation in ISO/chroot/container/unsupported target |
| 02 Recovery | Confirm backup and known-good boot/TTY; inspect existing boot entries, snapshot support, encrypted recovery and restore path | Document recovery; separately approve any boot/kernel/storage change; no wipe |
| 03 Resolve | Read specs, inspect installed packages/services/configs and upstream versions, select core defaults, review AUR and Omarchy dependencies | Specific ordered plan with package/service/config diffs, provenance, permissions and rollback; no blind remote scripts |
| 04 Prepare | If missing, implement the minimal deterministic manifests, bootstrap and doctor described below, inspect all scripts and run static/available isolated checks | Actual files exist, reviewed exact commands and plan hash, no secrets |
| 05 Packages | Present the specific full pacman transaction and necessary AUR builds separately; apply only approved batch, verify package versions and owners | No partial upgrade, unresolved dependency or competing agent binary; do not replace a running harness mid-session |
| 06 User setup | Back up only conflicting files, stage and validate configs, link through Stow, install shared skills and native command wrappers | Repeatable user-level setup; no destructive overwrite or changes to unrelated files |
| 07 Desktop/services | Apply specifically approved service changes; check user session, PipeWire, portals, auth agent, lock/idle, clipboard privacy | Launch a real session; keep the TTY/fallback available; confirm login and basic input |
| 08 Daily workflow | Verify keyboard controls, clipboard, browsers/PDF, theme, audio/graphics, agent discovery and remote attachment if authorized | Working core profile, no optional services required; rollback config on failure |
| 09 Restart | Persist checkpoint and exact next action before an approved reboot or logout | Resume same local state and revalidate earlier gates; no reboot without approval |
| 10 Acceptance | Execute integrated check below, then record residual physical tests/optional work | Complete only when all required checks pass; otherwise partial/blocked with evidence |

01–04 run without requesting arbitrary root access. Prepare a single concise approval plan for each consequential batch; avoid chaining opaque sudo commands into agent-generated scripts. Recheck the plan hash, target and source revision before applying. Stop a failed stage, diagnose and retry only after understanding the cause; never hide failures with blanket "|| true". Resume by inspecting actual state and revalidating completed steps, not just trusting a checkpoint. Do not replay approved commands on a different target or materially changed plan. Use a local lock to prevent concurrent provisioners; do not delete an unexplained lock or reset a dirty checkout.

## 4. First bootstrap assets

Existing: install/onboard.sh, install/bootstrap.sh and bootstrap.py, packages/core.txt and amd-graphics.txt, stow/core, scripts/render-theme, scripts/doctor, install/recovery.md. See [milestone evidence](bootstrap-evidence.md).

1. Run bash install/bootstrap.sh --plan. Requires installed x86_64 Arch, normal user, standard XDG paths, clean checkout, and no unreviewed Stow options. Reads local Pacman metadata. Missing packages require resolution; no pacman -Sy alone. Keep plan private.
2. Verify recovery, Arch news and printed sudo pacman -Syu --needed batch. Run only after specific approval. Bootstrap never executes Pacman writes or root commands. Checkpoint before upgrading a running harness.
3. Re-plan after package changes. Explicitly back up selected conflicting files; never use Stow --adopt. Check scripts/render-theme --check. Run bash install/bootstrap.sh --apply REVIEWED_PLAN_SHA256. It rechecks plan, acquires local lock, dry-runs Stow, applies and verifies links, and writes a private receipt. Re-plan after every state change.
4. Verify supported session command (start-hyprland on compatible versions), start from local TTY, inspect compositor logs, run scripts/doctor. Clipboard defaults off; Super+Ctrl+V controls local history. No automatic suspend timer, root power-policy mutation, firmware, kernel, boot or AUR action. Fcitx5 engine selection, portal/keyring/audio and physical checks require validation. Optional modules deferred.
5. Resume from local receipt and observed state; full stage tracking remains agent responsibility. Use install/recovery.md.

First implementation milestone, not a complete tested installer. Advanced keyboard workflows, native session/hardware validation, and upstream module adapters remain gaps. No remote curl | bash or full Omarchy migrations. Local provisioning is not permission to push public changes.

## 5. Real acceptance, not just "packages installed"

Run one integrated session on the approved machine. Record exact checkout revision, kernel/versions, commands, observed results and failure/rollback paths.

- Boot/session: regular login, TTY access, graphical session opens, launcher/terminal works, independent stock and LTS boot paths verified (if required, schedule the approved reboot and resume). Encrypted recovery and rollback instructions checked.
- Desktop: keyboard focus/move/workspace, scratchpad, searchable keybindings, quick settings, browser and PDF, file/content search, screen capture. Verify installed compositor syntax with its own parser/logs rather than assuming it.
- Clipboard: text/image retrieval, clear/delete, pause and resume, safe multiline paste; no duplicate history daemon, no secret sync; never test with real credentials.
- Laptop: internal/external display, correct scaling/refresh, Wi-Fi, Bluetooth when used, audio/mic, camera, lock/idle, hardware video decode and screen sharing. Native suspend first, ten real cycles and overnight drain per hardware and performance docs. Do not claim VM results qualify physical hardware.
- AI: authenticate locally, prove one actual agent call, verify skill discovery/launcher and session continuity after reconnect; test remote integration only if authorized and configured. No account creation, credential access or fake remote verification.
- Recovery and update: doctor and configuration rollback, restore backup without losing user files, check upgrade plan (no scheduled root upgrade), preserve known-good boot.

If a physical test requires the owner to interact or wait for overnight measurement, mark that check pending and give the exact test; do not claim it passed. Return a concise summary with PASS / FAIL / BLOCKED / NOT RUN, completed stages, next smallest action, recovery instructions and optional backlog. The owner should be able to reopen any agent and say "resume onboarding from local checkpoint."

## 6. References

- https://wiki.archlinux.org/title/Archinstall
- https://archlinux.org/packages/extra/x86_64/opencode/
- https://opencode.ai/docs/cli
- https://opencode.ai/docs/cli/providers
- https://opencode.ai/docs/permissions/
- https://opencode.ai/docs/rules/
- [Architecture](architecture.md), [keyboard](keyboard-first.md), [agentic OS](agentic-os.md), [hardware](../hardware/lenovo-14apu8/README.md), [kernel](kernel-performance.md), [visual](visual-system.md), [upstream](upstream.md), [maintenance](update-policy.md).

Initial verification of onboard.sh: Bash syntax, help/prompt, invalid option exit 2, root rejection and non-Arch normal-user rejection on a Debian container. Native Arch success path, full installation, harness integration and physical hardware acceptance have not been executed.
