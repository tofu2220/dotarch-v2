from urllib.parse import quote

import decman

from lib.files import HOME, USER

folders = (
    "Desktop",
    "Documents",
    "Downloads",
    "Music",
    "Pictures",
    "Projects",
    "Public",
    "Templates",
    "Videos",
)

bookmarks = "".join(
    f"file://{quote(str(HOME / folder))}\n"
    for folder in folders
)

decman.files[str(HOME / ".config/gtk-3.0/bookmarks")] = decman.File(
    content=bookmarks,
    owner=USER,
    permissions=0o644,
)
