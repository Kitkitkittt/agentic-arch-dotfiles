# Lenovo Yoga Slim 7 14APU8

Hardware profile, planning only. Confirm DMI model, CPU, GPU, firmware, radio, panel, battery and sleep support locally. Public documentation must never contain device serials, private logs or identifying machine details.

Reference: https://github.com/lucagoc/yoga-14APU8-linux (guide last reports M6CN44WW). Reported model-specific SSDT workaround for suspend, custom subwoofer firmware and unresolved hibernation. These are historical community observations, not a diagnosis of this machine or confirmation of current kernel behavior.

1. Test native current stock and fallback LTS suspend first. Record actual sleep mode, hardware sleep residency, journal, AMD debugging tool output and battery energy change.
2. If failing, correlate with upstream AMD/Lenovo reports and inspect exact SSDT revision and ACPI scope. Only with owner approval, apply as a separate reversible boot entry, keep unmodified entry, retest and record.
3. Audio: test speakers, subwoofer, mic and headphone/Bluetooth first; review firmware source, device matching, license and recovery before opting in.
4. Verify 60/90 Hz and scaling on internal OLED, external displays, VA-API browser decode, webcam, microphone and screen sharing. Preserve native GPU power and refresh defaults until measured.
5. Hibernation remains out of scope until native suspend and separately designed encrypted swap/resume are proven. Never force unsupported S3.
6. Perform physical acceptance documented in docs/kernel-performance.md, not VM only.

References: https://dri.freedesktop.org/docs/drm/arch/x86/amd-debugging.html and https://kernel.googlesource.com/pub/scm/linux/kernel/git/superm1/amd-debug-tools/ .
