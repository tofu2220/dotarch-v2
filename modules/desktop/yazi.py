import decman

from lib.files import user_config

decman.pacman.packages |= {
    "yazi",
}

user_config(
    ".config/yazi/yazi.toml",
    "config/yazi/yazi.toml",
)
