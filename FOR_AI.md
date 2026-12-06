# FOR AI: canonical project handoff

If the owner gives you this repository URL and says "check the README", start here after reading README.md. This is a portable, upstream-first, keyboard-first AI-native Arch workstation, initially targeting the Lenovo Yoga Slim 7 14APU8 (Ryzen 7 7840S/Radeon 780M/OLED).

**Current state: onboarding helper plus first bootstrap, package manifests, Stow profile, doctor and recovery assets; native Arch integration and physical acceptance pending.** Read the current repository and verify status; don't assume all proposed files exist. This is a public repository. Never publish private machine inventory, credentials, device IDs, raw coredumps, clipboard contents or private network details.

## Required reading, in order

1. [README](README.md) — scope and decisions.
2. [AGENTS](AGENTS.md) — operating rules and authorization boundaries.
3. [Architecture](docs/architecture.md) — layers, directory ownership, migration and acceptance.
4. [Agent install](docs/agent-install.md) — authoritative execution stages, default profile, approvals, checkpoint/resume and acceptance.
5. [Keyboard-first](docs/keyboard-first.md) — launcher, clipboard, navigation, capture, security.
6. [Hardware profile](hardware/lenovo-14apu8/README.md) — conditional suspend/audio fixes.
7. [Kernel performance](docs/kernel-performance.md) — baseline and isolated experiments.
8. [Visual system](docs/visual-system.md) and [Tidal Copper Alloy — Metallic Edition (final palette)](themes/tidal-copper/colors.toml) — frozen palette, retro bitmap art and motion limits.
9. [Agentic OS and Omarchy module adoption](docs/agentic-os.md) — dependency-aware reuse, shared skills, launchers, usage collectors and optional Quickshell.
10. [Rolling update policy](docs/update-policy.md) — upstream review, versioned modules and owner-approved workstation upgrades.
11. [Upstream map](docs/upstream.md) — adopt proven upstream tools; verify current compatibility and license before importing.
12. [Omarchy-inspired feature roadmap](docs/omarchy-feature-roadmap.md) — capture, clipboard, app registration and system controls; native acceptance first.
13. [Retro visual system / dithering](docs/retro-visuals.md) — required visual design direction: Bayer-first bitmap art, Atkinson/Floyd–Steinberg comparisons, static default after validation; optional motion. [ASCII archive](docs/ascii-animation.md) is secondary only.

Read actual linked upstream source and documentation relevant to the task. Do not blindly execute commands or adopt whole distributions. Use current supported APIs; distinguish verified facts, assumptions and experimental proposals.

## Determine mode from owner request

- **Inspect / plan**: read repo and links, report gaps, challenge assumptions, propose and document scoped changes when asked. A URL plus "check README" does not authorize live installation or external writes.
- **Develop repository**: if asked to implement, inspect current files/branches/uncommitted work and build reviewed deterministic assets in scope. Preserve unrelated work, prefer main-first coherent changes, validate what can be validated, report exact changes and blockers.
- **Provision workstation (PROVISION)**: explicit request to set up the installed target, including "Read the README and set up this installed Arch workstation." Do not stop at a generic plan. Run bash install/onboard.sh --check (read-only), verify the real target and recovery, apply the core defaults, review existing bootstrap assets first, prepare only missing assets in the authorized local checkout, review/validate them, and execute approved stages through acceptance. Group specific privileged actions, never repartition, change firmware, remove recovery, publish private details or deploy elsewhere by implication. A link alone or "read README" remains inspect-only.

## Execution-first onboarding

Canonical URL: https://github.com/Kitkitkittt/agentic-arch-dotfiles. If not already in its checkout, clone it into a new explicit workspace when authorized; do not overwrite an existing checkout. Inspect status, commit, relevant upstream sources and actual runtime. If the agent runs remotely or lacks local execution access, do not mistake that host for the Yoga; give the exact local handoff and blocker.

The runbook defines ten ordered stages: target, recovery, resolve, prepare, packages, user setup, desktop/services, daily workflow, restart, acceptance. Use one private local checkpoint under XDG_STATE_HOME/agentic-arch-dotfiles/onboarding (default ~/.local/state), exact plan/approval and observed evidence. Resume after a reboot, context loss or new harness by checking actual state. No need to ask for routine low-risk preferences already covered by the core defaults. Make safe progress despite a blocked optional integration. Batch specific privileged operations for approval, keep human-only authentication and recovery boundaries, and never fake or auto-approve permissions.

Only install working core by default; Quickshell and other enhancements are opt-in. Use existing upstream interfaces, prefer compatible Omarchy modules, never import an entire distribution or duplicate the agent/session stack. If an asset does not exist, create the smallest reviewed implementation that satisfies the runbook rather than inventing its execution output. Do not push local provisioning changes to public Git unless specifically authorized.

Use install/bootstrap.sh --plan, separately approve printed Pacman batch, re-plan after installation, then apply current plan hash to link user config. Do not recreate existing assets unnecessarily. Review docs/bootstrap-evidence.md and install/recovery.md. Keep plan and receipt local.

## Core requirements

Native Arch; stock linux and LTS fallback; reliable boot, suspend, audio and GPU; one power policy owner; Hyprland, Fuzzel, Ghostty, Fish and existing Herdr tools; one clipboard history backend; keyboard-first browsing/file/PDF workflows; Git/Stow and declarative package lists; harness-independent skills; reviewed and pinned Omarchy modules where practical without adopting the entire distro; one installation owner per agent; optional Quickshell profile; Tidal Copper Alloy Metallic Edition with retro-dithered static artwork as the intended core visual profile; motion optional, ASCII secondary; experiments disabled until measured. Heavy remote workloads integrate through optional existing adapters, not a new orchestrator.

Do not treat the roadmap as an installation manifest. Preserve current bindings and the final Alloy Metallic Edition. Do not introduce palette drift. Retro dithering is the approved artwork language; follow docs/retro-visuals.md. Exact artwork and rendering remain unapproved/unimplemented. Do not default to ASCII or the prior sunrise concept; do not add a live shader or mandatory renderer. Keep plain Alloy available until static art passes acceptance.

## Keep the stack current

When asked to review upstream, compare changes against current main and adopted versions. Update planning notes with material evidence and a scoped action; never deploy changes on the strength of a release announcement. Follow the update policy. Prefer replacing bespoke components with upstream equivalents when the compatibility and maintenance benefit is demonstrated.

## Definition of done

For planning, durable linked specs with open decisions, no imaginary tests. For implementation, reproducible reviewed assets and focused checks. For deployment, one real integrated acceptance run with exact commit/environment/results, functioning independent boot recovery and physical hardware checks; no claim of battery/suspend success from VM-only results. Record failure evidence, rollback and next smallest action. Stop scope creep; defer optional extras until core works.
