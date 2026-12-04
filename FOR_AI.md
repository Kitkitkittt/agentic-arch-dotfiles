# FOR AI: canonical project handoff

If the owner gives you this repository URL and says "check the README", start here after reading README.md. This is a portable, upstream-first, keyboard-first AI-native Arch workstation, initially targeting the Lenovo Yoga Slim 7 14APU8 (Ryzen 7 7840S/Radeon 780M/OLED).

**Current state: planning, not an installable release.** Read the current repository and verify status; don't assume all proposed files exist. This is a public repository. Never publish private machine inventory, credentials, device IDs, raw coredumps, clipboard contents or private network details.

## Required reading, in order

1. [README](README.md) — scope and decisions.
2. [AGENTS](AGENTS.md) — operating rules and authorization boundaries.
3. [Architecture](docs/architecture.md) — layers, directory ownership, migration and acceptance.
4. [Agent install](docs/agent-install.md) — bootstrap and reproducible provisioning contract.
5. [Keyboard-first](docs/keyboard-first.md) — launcher, clipboard, navigation, capture, security.
6. [Hardware profile](hardware/lenovo-14apu8/README.md) — conditional suspend/audio fixes.
7. [Kernel performance](docs/kernel-performance.md) — baseline and isolated experiments.
8. [Visual system](docs/visual-system.md) and [Solstice candidate](themes/tidal-copper/variants/solstice.toml) — palette, ASCII and motion limits.
9. [Agentic OS and Omarchy module adoption](docs/agentic-os.md) — dependency-aware reuse, shared skills, launchers, usage collectors and optional Quickshell.
10. [Rolling update policy](docs/update-policy.md) — upstream review, versioned modules and owner-approved workstation upgrades.
11. [Upstream map](docs/upstream.md) — adopt proven upstream tools; verify current compatibility and license before importing.

Read actual linked upstream source and documentation relevant to the task. Do not blindly execute commands or adopt whole distributions. Use current supported APIs; distinguish verified facts, assumptions and experimental proposals.

## Determine mode from owner request

- **Inspect / plan**: read repo and links, report gaps, challenge assumptions, propose and document scoped changes when asked. A URL plus "check README" does not authorize live installation or external writes.
- **Develop repository**: if asked to implement, inspect current files/branches/uncommitted work and build reviewed deterministic assets in scope. Preserve unrelated work, prefer main-first coherent changes, validate what can be validated, report exact changes and blockers.
- **Provision workstation**: only when owner explicitly requests installation on the actual target. The intended flow is manual minimal Arch via archinstall, Git + OpenCode, clone repo, then agent-assisted setup. Confirm target, inventory and recovery; if installer assets missing, identify gap and build/review them before running anything. Never install from a planning-only document. Execute approved reversible steps, ask for specific privileged changes, never repartition, change firmware, remove recovery or deploy elsewhere by implication.

## Core requirements

Native Arch; stock linux and LTS fallback; reliable boot, suspend, audio and GPU; one power policy owner; Hyprland, Fuzzel, Ghostty, Fish and existing Herdr tools; one clipboard history backend; keyboard-first browsing/file/PDF workflows; Git/Stow and declarative package lists; harness-independent skills; reviewed and pinned Omarchy modules where practical without adopting the entire distro; one installation owner per agent; optional Quickshell profile; Tidal Copper with optional finite ASCII motion; experiments disabled until measured. Heavy remote workloads integrate through optional existing adapters, not a new orchestrator.

## Keep the stack current

When asked to review upstream, compare changes against current main and adopted versions. Update planning notes with material evidence and a scoped action; never deploy changes on the strength of a release announcement. Follow the update policy. Prefer replacing bespoke components with upstream equivalents when the compatibility and maintenance benefit is demonstrated.

## Definition of done

For planning, durable linked specs with open decisions, no imaginary tests. For implementation, reproducible reviewed assets and focused checks. For deployment, one real integrated acceptance run with exact commit/environment/results, functioning independent boot recovery and physical hardware checks; no claim of battery/suspend success from VM-only results. Record failure evidence, rollback and next smallest action. Stop scope creep; defer optional extras until core works.
