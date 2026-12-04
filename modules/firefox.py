from pathlib import Path

import decman
from decman import File

root = Path(__file__).resolve().parent.parent

decman.pacman.packages |= {"firefox"}

decman.files["/etc/firefox/policies/policies.json"] = File(
    source_file=str(root / "config/firefox/policies.json"),
    owner="root",
    group="root",
    permissions=0o644,
)

# to make firefox work with spoofdpi, enable proxy, then enable https only mode
