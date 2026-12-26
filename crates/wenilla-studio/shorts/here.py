"""Where things are on this machine. A setting comes from the environment, then from `settings.sh`
beside this file, then from the guess below. See `settings.example.sh`."""

import os
import re
import sys
from pathlib import Path

DIR = Path(__file__).resolve().parent
REPO = DIR.parents[2]
BUILT = REPO / "target" / "release"
EXE = ".exe" if os.name == "nt" else ""


def _settings():
    file = DIR / "settings.sh"
    if not file.exists():
        return {}
    pairs = re.findall(r"^\s*(?:export\s+)?(\w+)=(.*)$", file.read_text(encoding="utf8"), re.M)
    return {k: v.strip().strip("\"'") for k, v in pairs}


_SET = _settings()


def setting(name, guess=None):
    return os.environ.get(name) or _SET.get(name) or guess


FILM = setting("FILM", str(BUILT / f"wenilla-film{EXE}"))
EXTRACT = setting("EXTRACT", str(BUILT / f"benilla-extract{EXE}"))
WOW_DATA = setting("WOW_DATA")
if WOW_DATA:
    os.environ["WOW_DATA"] = WOW_DATA


def data():
    if not WOW_DATA or not Path(WOW_DATA).is_dir():
        sys.exit("WOW_DATA is not a folder: set it in settings.sh to the Data folder of a 1.12.1 client")
    return WOW_DATA
