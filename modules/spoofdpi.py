import decman

from lib.files import USER, user_config

decman.aur.packages |= {"spoofdpi"}

user_config(
    ".config/systemd/user/spoofdpi.service",
    "config/spoofdpi/spoofdpi.service",
)

user_config(
    ".config/environment.d/90-proxy.conf",
    "config/spoofdpi/proxy.conf",
)

decman.systemd.enabled_user_units.setdefault(
    USER, set()
).add("spoofdpi.service")
