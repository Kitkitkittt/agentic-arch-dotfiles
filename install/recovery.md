# First bootstrap recovery

This slice never modifies disks, boot entries, firmware, kernel parameters, power policy, system services or package database itself. The printed Pacman command is a separately approved full upgrade. Do not claim Btrfs alone restores ESP or excluded home state.

Before package approval: verify backups and an independently bootable fallback; record existing kernel and package inventory privately. Keep a local TTY. Read Arch news. No automatic downgrade or package removal.

Before configuration: review plan conflicts. Move only explicitly selected existing files to a private backup outside the repo; never use Stow --adopt or replace unknown files. If a session fails, switch to a TTY, log in, stop opt-in clipboard units using systemctl --user stop agentic-clipboard-text.service agentic-clipboard-image.service, and exit the affected graphical session normally. From the exact checkout used to apply:

    stow --no-folding --dir "$PWD/stow" --target "$HOME" --simulate --delete core

Inspect output and link ownership. If correct, repeat without --simulate. Stop if a conflict, unexpected symlink or modified checkout exists; never delete unrelated paths. Restore explicitly backed-up files and reload user units. If the repo was moved, inspect each dangling link and restore the checkout before unlinking. Package transaction is not undone by Stow. Boot recovery and physical acceptance remain target-specific.

Receipt records only linked user config; not a working graphical session. Re-plan on retry and after package changes. The onboarding lock releases on process exit. Do not delete the lock file to force concurrency.
