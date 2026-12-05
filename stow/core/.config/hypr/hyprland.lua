-- Initial Lua profile. Validate against installed version (0.55–0.57).
local colors = require("alloy")
local home = os.getenv("HOME")
local bin = home .. "/.local/bin/"
hl.monitor({ output = "", mode = "preferred", position = "auto", scale = "auto" })
hl.config({
    general = { gaps_in = 3, gaps_out = 6, border_size = 2, layout = "dwindle",
        col = { active_border = colors.accent, inactive_border = colors.surface } },
    decoration = { rounding = 0, active_opacity = 1.0, inactive_opacity = 1.0,
        blur = { enabled = false }, shadow = { enabled = false } },
    animations = { enabled = false },
    input = { kb_layout = "us", follow_mouse = 0, touchpad = { natural_scroll = true } },
    misc = { disable_hyprland_logo = true, force_default_wallpaper = 0 },
})
hl.on("hyprland.start", function()
    hl.exec_cmd("dbus-update-activation-environment --systemd WAYLAND_DISPLAY XDG_CURRENT_DESKTOP HYPRLAND_INSTANCE_SIGNATURE && systemctl --user start hyprpolkitagent.service")
    hl.exec_cmd("mako")
    hl.exec_cmd("waybar")
    hl.exec_cmd("hypridle")
    hl.exec_cmd("fcitx5")
end)
local function command(key, cmd) hl.bind("SUPER + " .. key, hl.dsp.exec_cmd(cmd)) end
command("Return", "ghostty -e fish")
command("Space", "fuzzel")
command("B", "firefox")
command("E", "ghostty -e yazi")
command("A", "ghostty -e opencode")
command("V", '"' .. bin .. 'agentic-clipboard" pick')
command("CTRL + V", '"' .. bin .. 'agentic-clipboard" menu')
command("P", '"' .. bin .. 'agentic-capture"')
command("Escape", "loginctl lock-session")
command("slash", '"' .. bin .. 'agentic-keys"')
hl.bind("SUPER + Q", hl.dsp.window.close())
hl.bind("SUPER + Tab", hl.dsp.window.cycle_next({}))
hl.bind("SUPER + SHIFT + Space", hl.dsp.window.float({ action = "toggle" }))
hl.bind("SUPER + S", hl.dsp.workspace.toggle_special("sessions"))
hl.bind("SUPER + SHIFT + S", hl.dsp.window.move({ workspace = "special:sessions" }))
for key, direction in pairs({H="left", J="down", K="up", L="right"}) do
    hl.bind("SUPER + " .. key, hl.dsp.focus({ direction = direction }))
    hl.bind("SUPER + SHIFT + " .. key, hl.dsp.window.move({ direction = direction }))
end
for i = 1, 9 do
    hl.bind("SUPER + " .. i, hl.dsp.focus({ workspace = i }))
    hl.bind("SUPER + SHIFT + " .. i, hl.dsp.window.move({ workspace = i }))
end
hl.bind("XF86AudioRaiseVolume", hl.dsp.exec_cmd("wpctl set-volume -l 1 @DEFAULT_AUDIO_SINK@ 5%+"), { locked = true, repeating = true })
hl.bind("XF86AudioLowerVolume", hl.dsp.exec_cmd("wpctl set-volume @DEFAULT_AUDIO_SINK@ 5%-"), { locked = true, repeating = true })
hl.bind("XF86AudioMute", hl.dsp.exec_cmd("wpctl set-mute @DEFAULT_AUDIO_SINK@ toggle"), { locked = true })
hl.bind("XF86MonBrightnessUp", hl.dsp.exec_cmd("brightnessctl set +5%"), { locked = true, repeating = true })
hl.bind("XF86MonBrightnessDown", hl.dsp.exec_cmd("brightnessctl --min-value=1 set 5%-"), { locked = true, repeating = true })
