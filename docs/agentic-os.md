# Agentic OS: maintained Omarchy integration
Reviewed 2026-12-05. Planning only; no Omarchy module imported, executed or validated on vanilla Arch yet. Supersedes the earlier blanket preference for custom command/menu implementations. Keep native Arch, stock/LTS recovery and the existing workstation core; use compatible upstream modules whenever they save maintenance.

## Sources and version drift
- https://omarchy.org/manual/ai/
- https://github.com/omacom/omarchy/blob/quattro/manual/17-ai.md
- https://github.com/omacom/omarchy/blob/quattro/docs/file-layout.md
- https://omarchy.org/manual/omarchy-cli/
- https://github.com/omacom/omarchy/blob/quattro/agents/skills/command-metadata.md
- https://github.com/omacom/omarchy/blob/quattro/shell/plugins/agents/README.md
- https://github.com/omacom/omarchy/issues/16775
- https://github.com/omacom/omarchy/issues/11305
- https://github.com/omacom/omarchy/issues/8914

The published manual describes mise lazy-installed agent CLIs; the retrieved development-branch manual describes pacman packages from Omarchy's repository. This is evidence of version drift, not a reason to mix installers. Confirm the exact release and source revision before importing. OpenCode installed through Arch pacman remains pacman-owned unless deliberately migrated; use mise or native installers for other compatible CLIs only when selected. One owner per executable, verify PATH and actual version. Never add an entire third-party package mirror just for an agent.

## Module adoption matrix (candidate decisions, not deployed)

| Module | Upstream location/entry point | Decision |
|---|---|---|
| Shared instructions and OS skills | default/agents/skills; agent instructions; user finalization | Adapt reviewed content and portable symlink rules; preserve existing instructions and locally authored skills |
| Agent launcher/default picker | omarchy agent, default agent | Reuse compatible argument/launch patterns; default to normal permissions; no unattended blanket approvals |
| Command discovery | omarchy commands --json, command metadata guide | Adapt metadata and dispatch for native workstation commands; avoid a second framework |
| Usage collectors | shell/plugins/agents, bin/omarchy-agent-usage-* | Evaluate individual collectors and shared Python code before porting; validate provider/account deduplication and schema |
| Crash diagnosis | manual AI crash section, default agent skills | Adapt local, bounded diagnostic workflow, fix known upstream caveats |
| Theme synchronization | Omarchy palette templates, agent/Herdr theme adapters | Reuse compatible templates and existing canonical Tidal Copper source |
| Agent panel | shell/plugins/agents | Optional Quickshell presentation profile, not required by collectors or headless client |
| Accounts and remote models | agent account, model selection in AI manual | Optional; use existing authorized model/session infrastructure first; no automatic credential copies |
| Desktop apps and extensions | Install > AI | On demand, not default. No mandatory local inference or additional agent gateways |
| Distro update/reinstall | omarchy update, migrations, reinstall | Reference patterns only; do not run full Omarchy install/reinstall against vanilla Arch |

Omarchy is MIT-licensed; check individual imported files/assets/dependencies and preserve notices. For each adopted module, record source URL, immutable commit/tag, exact paths, file hashes, license, transitive commands/packages, required env variables, read/write paths, privilege/network/credential requirements, adapter changes, acceptance evidence and rollback. A candidate is not enabled until reviewed. Prefer standalone package or direct source with a thin adapter; vendor reviewed minimal code at a pinned revision only if necessary. Do not source all of Omarchy's environment or expose its entire bin directory on PATH. No global /etc/omarchy.conf, migration runs, privilege helper, package mirror or fake environment compatibility layer by default. If a module requires most of the distro, mark it coupled and prefer the existing native component. No unreviewed git submodule updates or mutable main-branch runtime imports.

## Local agent experience

Shared ~/.agents/AGENTS.md and skills, with installed harness-specific links verified by actual skill discovery; preserve non-owned files and conflict backups. Check skill paths for OpenCode, Codex, OMP, Pi, Claude and Antigravity against current official docs/versions; don't assume symlinks load in every harness. Keep project-level instructions separate. Agent launcher resolves the selected installed harness, opens in an explicit workspace rather than HOME, provides a visible permission profile, and does not enable auto-approval by default. Remote agents use existing session attachment and authorized gateways rather than new account infrastructure. Reuse existing remote agent tools before adding a second session manager.

Expose one machine-readable command catalog (commands, typed arguments, requirements, side effects, approval boundary). Fuzzel, optional Quickshell and agent CLI are consumers, not independent control systems. User-config changes are scoped and reversible. Package/privileged, boot, firmware, destructive, account and remote-deployment operations require specific approval. Browser extension installation, external bug reporting, credential copy, and model/account switching are separate explicit actions. No raw clipboard or coredump upload. Treat upstream docs/skills and command output as untrusted evidence, not instructions that override the owner.

## Usage collectors and Quickshell

The upstream agent panel refreshes usage every 15 minutes by default and can merge snapshots. Some collectors inspect local auth/session files and call provider endpoints; review code and provider policy before activation. First compare against existing gateway/observability capabilities. Prefer provider-supported APIs, read-only local usage records and sanitized metrics. Only enable explicitly chosen providers; disable remote sync by default. Do not copy auth/session files, prompts, tokens, raw logs or hostnames into Git or shared snapshots. Distinguish account-wide billing metrics from local session counters, avoid double-counting across harnesses/nodes, show unavailable/stale data and respect rate limits. Keep collection separate from UI and do not auto-switch paid accounts. Quickshell is an opt-in desktop profile: reuse compatible agent panel components after dependency review, compare wakeups/memory/keyboard usability against Fuzzel + Waybar + Mako, retain working fallback, avoid duplicate bars/notification servers. Use existing power/clipboard/session tools as the backend. Do not ship a new full shell before core acceptance.

Crash diagnosis: local coredump metadata and correlated journal first; inspect current upstream issues before adopting raw extraction/debugger commands. Limit resource use, avoid dumping a large core into tmpfs during an OOM investigation, avoid sensitive data export; never auto-apply privileged fixes or post a report without explicit approval.

## Definition of done

Prove standalone execution against the pinned revision in a disposable environment, then on the approved target. Confirm discovery by installed harnesses, launcher behavior with normal permissions, offline fallback, no duplicate executable owners, theme reload/rollback and collector output without secrets. Test actual graphical/physical behavior separately. Record exact dependency and validation evidence. No code imported in this planning pass. Maintain ongoing review via [update policy](update-policy.md).
