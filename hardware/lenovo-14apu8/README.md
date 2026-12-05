# Lenovo Yoga Slim 7 14APU8

Hardware profile and power runbook for Lenovo type `83AA`, Ryzen 7 7840S, Radeon 780M and the 2944×1840 OLED. Confirm model, BIOS, kernel and effective boot arguments locally. Keep serials, raw logs and private network or session details out of public Git.

## Resume here — Ubuntu reference, not Arch acceptance

On BIOS `M6CN44WW`, Ubuntu 26.04.1 LTS, kernel `7.0.0-43-generic` and stock ACPI, two explicit s2idle requests with a 60-second RTC alarm returned on the same boot:

| Setup (AC, lid open) | Kernel entry → exit | `last_hw_sleep` / AMD PMC S0i3 | Wake IRQ |
| --- | ---: | --- | --- |
| Dock and external display connected | 3.835 s | 0 µs / 0 µs | Not reported |
| Undocked, internal panel only | 3.313 s | 0 µs / 0 µs | Not reported |

The kernel counted both as successful cycles, but neither reached hardware sleep. The dock is not required to reproduce the failure; the wake trigger is unknown. Separately, GNOME held a `handle-lid-switch` inhibitor with the external monitor connected, blocking logind's lid action before the kernel was involved.

- **Same unchanged Ubuntu setup:** skip those two reproductions. The next unrun comparison is the installed stock `7.0.0-44-generic`, with its stock initrd, undocked on direct AC, lid open. Match the reference's effective PCIe ASPM `powersave` policy and `balanced` power profile; compare readbacks, not GRUB text alone. No ACPI override is installed. Reboot was blocked by a GNOME shutdown inhibitor protecting unsaved work and running processes. Let the owner clear it, preserve live workloads, confirm local recovery and obtain approval for reboot and the next suspend. Do not bypass shutdown inhibitors.
- **New Arch install or changed firmware/kernel:** inventory the actual target and start with native `linux` and an independently bootable `linux-lts` fallback. The Ubuntu failure is a reference, not an Arch result. Do not apply Ubuntu GRUB paths to Arch. Use the installed loader's supported initrd mechanism. Use firmware-advertised s2idle; do not force unsupported S3.

## Stock suspend decision

1. Check `uname -r`, `/proc/cmdline`, `/sys/power/mem_sleep`, the live `LENOVO/UPEP` revision and `systemd-inhibit --list`. Confirm the intended kernel, no existing RTC alarm, Wi-Fi available, a local operator and no blocking sleep inhibitor. Use the [AMD debugging guide] and reviewed [amd-debug-tools] for local probes. The full s2idle tester is not read-only: review its exact revision and options before use; it can change RTC and tracing state.
2. With explicit approval, arm a temporary 60-second RTC wake and request one suspend. Record the alarm deadline, boot ID, kernel PM entry/exit, `/sys/power/suspend_stats/{success,fail,last_hw_sleep,total_hw_sleep}`, AMD PMC `s0ix_stats` and `smu_fw_info` under debugfs, and `/sys/power/pm_wakeup_irq` when available. Clear only the alarm you armed if it remains pending. A refused request is **not run**, not a kernel failure. Pass only if it wakes as intended on the same boot and reports meaningful positive hardware residency consistent with the sleep interval. Early return, zero residency or a hang fails.
3. If stock passes, skip AML and proceed to physical acceptance. If stock still fails and no better-supported fix applies, consider the conditional one-boot comparison below. No upstream fix for this exact configuration has been verified; the closure of [AMD issue #2812] alone does not establish one.

### Conditional UPEP experiment — not a default

The [model guide] and [older GRUB guide] report a workaround. On the `M6CN44WW` reference, the pinned [rev5 AML] has a valid checksum and matches the live `SSDT` / `LENOVO` / `UPEP` OEM revision 1 identity for replacement. Its SHA-256 is `6120644b0183e0a8753ab6b4bba379fa674529b741b7d1f88197f19e25bd258c`. It removes the NVMe Device Wake notification from Microsoft LPS0 `_DSM` function 7. [Linux v7.0] invokes the advertised function during entry; that makes the notification a candidate, not a measured cause.

1. Confirm real access to an unmodified stock boot entry before requesting separate approval for boot-file staging and a one-boot A/B test. A hidden GRUB menu is not a verified recovery path. Keep the A/B kernel, microcode and effective arguments identical. Leave Secure Boot, firmware, the default entry and stock initrds unchanged.
2. Verify the pinned AML hash and pack those exact bytes, not an `iasl` recompile, as `kernel/firmware/acpi/ssdt6.aml` in a separate **uncompressed `newc` cpio**. List the archive and verify its sole payload. Confirm `CONFIG_ACPI_TABLE_UPGRADE=y`. See [Linux ACPI override documentation].
3. On the Ubuntu layout above, stage only a separate `/boot/yoga-upep-rev5.cpio` after approval. At GRUB, edit the stock `-44` entry for one boot: prepend `/boot/yoga-upep-rev5.cpio` to the existing `initrd` line, preserving original components and order. For example, `initrd /boot/yoga-upep-rev5.cpio /boot/initrd.img-7.0.0-44-generic` when the stock line contains only that initrd. On Arch, verify actual loader syntax and preserve its microcode/initramfs ordering after the prefix; never make this a shared hook or default.
4. Read boot logs and live table headers: require exactly one `LENOVO/UPEP` at rev5 (replaced, not appended), retained stock microcode and functional storage. Repeat the same timed comparison. On any failure or ambiguity, boot the untouched stock entry without the cpio; after verifying no entry references it, remove only the approved test file (`sudo rm -- /boot/yoga-upep-rev5.cpio` on the layout above). The prior Ubuntu recovery entry is the unmodified `7.0.0-43-generic` under **Advanced options for Ubuntu**. Do not promote an override on the strength of static validation or one successful wake.

## Physical acceptance — not yet passed

- Ten consecutive actual suspend/resume cycles with positive hardware residency; include physical lid close to sleep and lid open to wake. Verify the real usage topology and record the desktop's docked-lid policy separately. Reference result: **0 of 10**.
- Eight hours unplugged in verified sleep, **less than 3%** of full charge energy lost. Record start/end `energy_now`, `energy_full`, elapsed time and residency; don't extrapolate from a short RTC test. For a 64.6 Wh full capacity, the budget is about 1.94 Wh (0.24 W average).
- Verify Wi-Fi traffic, Bluetooth reconnect, audible playback and Tailscale after wake. Reconnect to an existing Fabric session from another host over the intended transport. Local controller status, service state or a session list is not end-to-end recovery.

## Optimize awake power separately

- Use one power-policy owner and start with native AMD P-state active/EPP and supported platform profiles. Fix workload, brightness, refresh rate and topology; measure battery energy change divided by elapsed time. Compare 60 vs 90 Hz and OLED brightness one variable at a time. Verify actual video hardware decode before tuning browser flags. Do not blanket-apply PowerTOP autotune or PCIe ASPM changes. At 64.6 Wh, 10–12 hours takes about 5.4–6.5 W average from full; measure the workload before making a runtime claim.
- Verify internal and external displays, scaling, webcam, microphone and screen sharing. Test speakers, subwoofer, headphones and Bluetooth before considering custom audio firmware; review provenance, license, exact match and recovery first. Use the workload matrix in [Kernel and power performance](../../docs/kernel-performance.md).

## Hibernation — independent, unproven

Ubuntu exposed `disk`, but logind returned `CanHibernate=na`; the resume device was `0:0`, offset `0`, and available swap was about 8.3 GiB against a 10.6 GiB image-size target (not a hard minimum). Design a persistent resume target accessible from early boot, with an appropriate encryption policy and a filesystem-correct offset for swap files. Check [AMD issue #3047] and test hibernation independently with local recovery. Keep automatic suspend-then-hibernate off until both paths are proven. Do not use zram as a persistent resume target.

[model guide]: https://github.com/lucagoc/yoga-14APU8-linux/blob/59ae510f9b559e2e4aa5a0066ff2efa0b3c4522d/SUSPEND.md
[older GRUB guide]: https://github.com/GiulioDeveloper/Lenovo-Yoga-Slim-7-Gen-8-Linux
[rev5 AML]: https://github.com/lucagoc/yoga-14APU8-linux/blob/59ae510f9b559e2e4aa5a0066ff2efa0b3c4522d/acpi_table/ssdt6.aml
[AMD issue #2812]: https://gitlab.freedesktop.org/drm/amd/-/issues/2812
[AMD issue #3047]: https://gitlab.freedesktop.org/drm/amd/-/issues/3047
[AMD debugging guide]: https://docs.kernel.org/next/arch/x86/amd-debugging.html
[amd-debug-tools]: https://kernel.googlesource.com/pub/scm/linux/kernel/git/superm1/amd-debug-tools/
[Linux ACPI override documentation]: https://docs.kernel.org/admin-guide/acpi/initrd_table_override.html
[Linux v7.0]: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/drivers/acpi/x86/s2idle.c?h=v7.0
