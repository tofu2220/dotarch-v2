import decman

from lib.files import USER, user_config

decman.aur.packages |= {"spoofdpi"}

user_config(
    ".config/systemd/user/spoofdpi.service",
    "config/spoofdpi/spoofdpi.service",
)

decman.systemd.enabled_user_units.setdefault(
    USER, set()
).add("spoofdpi.service")

# don't use proxy on global (conflict: public internet cafe, steam download)
