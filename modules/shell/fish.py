import decman

from lib.files import user_config

decman.pacman.packages |= {
    "fish",
    "starship",
    "zoxide",
}

user_config(
    ".config/fish/config.fish",
    "config/fish/config.fish",
)

# To make fish default, run: chsh -s "$(command -v fish)"
