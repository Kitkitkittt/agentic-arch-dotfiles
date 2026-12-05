if status is-interactive
    if type -q zoxide
        zoxide init fish | source
    end
    fish_add_path $HOME/.local/bin
end
