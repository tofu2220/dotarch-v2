import decman

from lib.files import user_config

decman.pacman.packages |= {
    "noctalia",
}

decman.systemd.enabled_units |= {"bluetooth.service"}

user_config(
    ".config/noctalia/dotarch.toml",
    "config/noctalia/dotarch.toml",
)
