import decman

from lib.files import user_config

decman.pacman.packages |= {
    "alacritty",
}

user_config(
    ".config/alacritty/alacritty.toml",
    "config/alacritty/alacritty.toml",
)
