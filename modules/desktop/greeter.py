from pathlib import Path

import decman

root = Path(__file__).resolve().parents[2]

decman.pacman.packages |= {
    "greetd",
    "greetd-tuigreet",
}

decman.systemd.enabled_units |= {"greetd.service"}

decman.files["/etc/greetd/config.toml"] = decman.File(
    source_file=str(root / "config/greetd/config.toml"),
    owner="root",
    group="root",
    permissions=0o644,
)
