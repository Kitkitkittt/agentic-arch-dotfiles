# Kernel and power performance: Zen 4 laptop experiment plan

Date: 2026-12-05. Research only; no benchmark or hardware result exists yet. Target Zen 4 mobile Ryzen 7 7840S / integrated Radeon 780M, OLED. Optimize real responsiveness and energy per task, not synthetic scores.

## Ranked changes

| Priority | Candidate | Rationale / constraint |
|---|---|---|
| P0 | Arch linux + independently bootable linux-lts, amd-ucode, appropriate firmware | Reference + recovery; update together, verify real hardware |
| P0 | Native s2idle and AMD debugging | Sleep loss can dominate battery; do not force deep sleep or inject SSDT without native evidence |
| P0 | AMD P-state active/EPP, platform profile, one power manager | Native CPPC and preferred-core logic; inspect active mode before changing it; supported values only |
| P0 | Mesa AMDGPU and hardware video decode, 60 Hz on battery if supported, OLED dimming | Reduce actual display/CPU load; verify decode, not browser flags alone |
| P0 | Move continuous builds/agents off laptop | Reduce CPU wakeups and sustained heat |
| P1 | systemd/cgroup v2 CPUWeight/IOWeight for local batch scopes | Relative weights under contention; no extra daemon; validate delegation and scheduler semantics |
| P1 | zram-generator, MGLRU readback, PSI | Browser memory pressure; do not over-tune sysctl defaults |
| P2 | linux-zen | Official Arch alternative for desktop latency, compare rather than assume |
| P2 | sched_ext on supported stock kernel, e.g. scx_lavd balanced | Reversible scheduler trial; default scheduler fallback on unload/failure; check kernel/package compatibility |
| P2 | CachyOS kernel (Zen 4 candidate) | ThinLTO, profiling, preemption and scheduler patches; confounding variables; no third-party system repo takeover |
| P3 | Build custom kernel or BORE variant | Only when measured gain justifies update/security/boot maintenance |

### CPU policy

Linux native AMD P-state modes: active (autonomous with EPP), passive, guided. Start by reading actual driver and available preferences; active is preferred for the baseline if supported. Preserve preferred-core defaults and normal boost. Compare balance_power versus power on battery; balance_performance on AC. Compare turbo off as a separate experiment, not a default; lower frequency is not necessarily lower energy per completed task. TLP documentation has version-dependent profile keys (1.11 uses PRF/BAL/SAV, older uses AC/BAT/SAV or AC/BAT). Detect version and inspect tlp-stat; never configure unsupported firmware platform profiles. TLP + tlp-pd is one owner; do not also run power-profiles-daemon or auto-cpufreq. If kernel dynamic EPP is available, test it separately rather than overriding the same setting from two owners.

### Scheduler

EEVDF is the stock fair scheduler and already improves latency-sensitive scheduling. sched_ext allows BPF schedulers to be loaded/unloaded without compiling another kernel when supported. Verify CONFIG_SCHED_CLASS_EXT and BTF; keep the scheduler disabled by default and verify /sys/kernel/sched_ext/state. Test scx_lavd balanced (interactive workload), then any other scheduler only if a measured problem remains. Its upstream targets latency-sensitive single-socket workloads, not guaranteed battery savings. Kernel/BPF ABI is not stable; retest after upgrades. Do not stack BORE, scx and ananicy assumptions. The kernel falls back on scheduler failure; know the actual service stop and emergency recovery method before experimenting.

CachyOS: evaluate documented Zen 4 builds, ThinLTO, AutoFDO and PREEMPT_DYNAMIC as a separate kernel. Inspect current package provenance/keys and supported boot artifacts; no global custom repository or replacement of stock/LTS without approval. Default kernel variants may use a high timer rate, which is not intrinsically energy efficient. Compare total energy and latency, not patch-count. No custom kernel compile at this stage.

### Memory, storage and local batch jobs

Start with a zram device sized to half RAM (logical maximum, not preallocated RAM) and zstd or distro default; compare lz4 only if compression CPU/latency matters. Monitor zramctl, swap usage and /proc/pressure/{cpu,memory,io}. Check MGLRU support rather than forcing it. Higher swappiness can suit zram, but trial a change only under representative pressure. Do not enable zswap and zram blindly, set arbitrary dirty ratios, disable OOM handling or use a blanket RAM cleaner. Keep NVMe scheduler and APST defaults unless evidence implicates them; use periodic fstrim. Test systemd-run --user --scope -p CPUWeight=20 -p IOWeight=20 -- <local-batch-command> only with working cgroup v2 delegation and a comparable sibling workload; not a default global cap. Scheduler-specific weight behavior varies.

### GPU and wakeups

Native mesa/vulkan-radeon; verify actual decode in vainfo, Chrome media internals, Firefox about:support. Preserve PSR, runtime PM and ASPM defaults. Don't assume LCD backlight modulation applies to OLED. No force-enabled VRR, PCIe ASPM, global USB autosuspend disable, forced GPU clocks, disabling mitigations, isolcpus/nohz_full, C-state restrictions or speculative vulnerability flags. Tune a specific proven issue only.

## Read-only inventory (run locally, redact before sharing)

    uname -r
    cat /proc/cmdline
    lscpu
    lspci -nnk
    cat /sys/devices/system/cpu/amd_pstate/status
    cat /sys/devices/system/cpu/cpufreq/policy0/{scaling_driver,scaling_governor,energy_performance_preference,energy_performance_available_preferences}
    cat /sys/firmware/acpi/platform_profile{,_choices}
    cat /sys/power/mem_sleep
    cat /sys/power/suspend_stats/last_hw_sleep
    cat /sys/kernel/sched_ext/state
    cat /sys/kernel/mm/lru_gen/enabled
    cat /proc/pressure/{cpu,memory,io}
    zramctl
    systemd-analyze time
    systemd-analyze critical-chain
    vainfo

Some files/tools are optional and absent on some versions. Treat missing values as unavailable, not failure. Use AMD's upstream amd_s2idle.py and amd_pstate.py after inspecting the exact revision and permissions; do not execute remote scripts blindly. Use powertop for observation, not --autotune across all devices.

## Experiment matrix and acceptance

Baseline first on current OS if possible, then stock Arch and fallback physical boots. Fix panel brightness, refresh rate, Wi-Fi, temperature, charge window (e.g. 40–80%), external display disconnected, workload/versions and power manager. Measure battery energy delta (Wh) over elapsed time and report average W; calibrate battery telemetry and use multiple runs. For AC tests use wall meter if available; don't infer system draw from charging battery current.

| Test | Method | Metric |
|---|---|---|
| Idle | 15 min settled, screen on at fixed brightness | Mean W, wakeups |
| SSH/editor | 20 min scripted representative workflow | Wh, responsiveness |
| Browser | Fixed local/offline page set or reproducible browser benchmark, same build | Wh, score, latency |
| Video | Same 1080p clip and codec, 20 min | Wh, dropped frames, actual decoder |
| Contention | Fixed local build + interaction, repeat | Build seconds and Wh, p95 latency/frame time, CPU/memory/IO PSI |
| Sleep | 10 cycles + 8h unplugged | successful wake, Wh/hour and %/h, hardware residency |
| Recovery | Cold boot both reference kernels, rollback rehearsal | functional boot, boot time, full desktop |

Run three repeats per short condition, report medians and range, randomize order where practical. Compare first stock vs stock with one power-policy change; then stock sched_ext off/on; then linux-zen and CachyOS. Never change kernel, EPP and display simultaneously. Keep a record of kernel package, config/boot arguments, microcode, firmware, graphics/browser versions and temperatures.

Proposed promotion gate (owner can adjust): meaningful >=5% energy-per-task reduction OR >=10% p95 latency improvement beyond repeat variation; no >5% regression in light-use battery or throughput, no loss of hardware functionality, successful sleep and boot recovery. For battery baseline aim at <=0.5%/hour overnight; treat 4–6 W idle and 6–9 W light browsing as hypotheses, not verified results. Reject noisy changes or regressions. Don't ship experiments on the basis of desktop gaming benchmarks.

Evidence template: commit, kernel, OS, actual machine (redacted), variant and one changed variable, commands, three raw samples, median/range, outcome, rollback. No physical evidence yet.

## Sources

- https://wiki.archlinux.org/title/Kernel
- https://docs.kernel.org/admin-guide/pm/amd-pstate.html
- https://docs.kernel.org/scheduler/sched-eevdf.html
- https://docs.kernel.org/scheduler/sched-ext.html
- https://github.com/sched-ext/scx/blob/main/scheds/rust/scx_lavd/README.md
- https://wiki.cachyos.org/features/kernel/
- https://github.com/CachyOS/linux-cachyos
- https://linrunner.de/tlp/settings/processor.html
- https://linrunner.de/tlp/settings/platform.html
- https://linrunner.de/tlp/support/optimizing.html
- https://www.freedesktop.org/software/systemd/man/latest/systemd.resource-control
- https://wiki.archlinux.org/title/ZRAM
- https://docs.kernel.org/admin-guide/mm/multigen_lru.html
- https://docs.kernel.org/accounting/psi.html
- https://wiki.archlinux.org/title/AMDGPU
- https://wiki.archlinux.org/title/VA-API
- https://dri.freedesktop.org/docs/drm/arch/x86/amd-debugging.html
- https://kernel.googlesource.com/pub/scm/linux/kernel/git/superm1/amd-debug-tools/
- https://github.com/lucagoc/yoga-14APU8-linux
