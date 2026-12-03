import decman

from lib.files import user_config

decman.pacman.packages |= {
    "helix",
}

user_config(
    ".config/helix/config.toml",
    "config/helix/config.toml",
)
