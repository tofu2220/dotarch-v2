import decman

from lib.files import user_config

decman.pacman.packages |= {
    "zed",
}

user_config(
    ".config/zed/settings.json",
    "config/zed/settings.json",
)
