import decman

from lib.files import ROOT, user_config

decman.pacman.packages |= {
    "niri",
    "xwayland-satellite",
    "xdg-desktop-portal-gnome",
    "xdg-desktop-portal-gtk",
    "alacritty",
}

for config_file in (ROOT / "config/niri").glob("*.kdl"):
    user_config(
        f".config/niri/{config_file.name}",
        f"config/niri/{config_file.name}",
    )
