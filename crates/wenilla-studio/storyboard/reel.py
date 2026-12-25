"""Writes an edit out of a storyboard, for videos too long to lay out by hand.

A line said moves the clock on, so cuts are set against what is heard and not against seconds:

    from reel import *

    r = Reel("ego", {"Grosh": "E0B080"}, fps=24)
    r.every.update(take="takes/barrens.take", mark="goats")
    r.actor["Grosh"] = {"take": "takes/cast.take"}

    start = r.say("g1", "Grosh")
    r.cut(start - 0.1, push(3.0, {"around": "Grosh", "distance": 4.0}, {"distance": 2.5}),
          guest=[stand("Grosh", -470, -2640, 180)], act=[emote("Grosh", 0.3, 5)])
    r.write()

`Reel("ego")` is the folder `ego/`, with the lines `speak.py` made in `ego/voice/`; `write` puts
`ego/edit.toml` there. Paths in it are relative to the folder, as everywhere in an edit. What the
fields mean is in `src/edit.rs`, `src/words.rs` and `wenilla-take/src/shot.rs`: this only writes
them down. `how-big/` is a whole one.
"""

import json
import tomllib
from pathlib import Path

KINDS = "cut say sound title line pin zone trail picture card".split()


def toml(value):
    if isinstance(value, dict):
        pairs = (f"{k if k.isidentifier() else json.dumps(k)} = {toml(v)}" for k, v in value.items() if v is not None)
        return "{ " + ", ".join(pairs) + " }"
    if isinstance(value, (list, tuple)):
        return "[" + ", ".join(map(toml, value)) + "]"
    if isinstance(value, float):
        return repr(round(value, 4))
    return json.dumps(value, ensure_ascii=False)


def key(at=0, **k):
    """Where the camera is `at` seconds into the shot."""
    return {"at": at, "look": [0, 0, 1.6], "distance": 3, "angle": 0, "height": 0.2, "fov": 45, **k}


def push(seconds, start, end):
    """The camera from `start` to what `end` changes about it."""
    return [key(0, **start), key(seconds, **{**start, **end})]


def stand(who, x, y, yaw=0, z=0, **k):
    """A guest on the ground at x, y. Indoors: `z` near the floor, and `ground=False, floor=True`."""
    return {"who": who, "place": [x, y, z], "yaw": yaw, "ground": True, **k}


def gaze(who, toward=None, at=0.0, **k):
    return {"who": who, "at": at, "toward": toward, **k}


def emote(who, at, id):
    return {"who": who, "at": at, "emote": id}


def path(who, *stops, how="run", ground=True):
    """`who` along `(at, x, y[, z[, yaw]])`."""
    keys = [{"at": s[0], "place": [s[1], s[2], s[3] if len(s) > 3 else 0], "yaw": s[4] if len(s) > 4 else None} for s in stops]
    return {"who": who, "how": how, "ground": ground, "key": keys}


class Reel:
    def __init__(self, name, colours={}, **top):
        self.dir = Path(name)
        self.top = top
        self.colours = colours
        self.t = 0.0
        """The clock: when what was said last is over."""
        self.end = None
        self.every, self.look, self.actor = {}, {}, {}
        self.items = {kind: [] for kind in KINDS}

    def add(self, kind, **k):
        """Any of the edit's lists: `r.add("title", at=1.0, until=3.0, text="RUN")`."""
        self.items[kind].append(k)

    def cut(self, at, key, **k):
        self.add("cut", at=at, key=key, **k)

    def _said(self, id):
        return tomllib.loads((self.dir / f"voice/{id}.toml").read_text(encoding="utf8"))

    def say(self, id, who=None, gap=0.25, at=None, **k):
        """The line `id`, now or `at`; the clock goes to `gap` after it. When it starts."""
        at = self.t if at is None else at
        self.add("say", at=at, file=f"voice/{id}.wav", who=who, colour=self.colours.get(who, "FFD100"), **k)
        self.t = at + self._said(id)["seconds"] + gap
        return at

    def word(self, id, n, at):
        """When the `n`th word of the line `id`, begun `at`, is heard."""
        return at + self._said(id)["words"][n][1]

    def write(self):
        seconds = self.end or self.t
        tables = [("", {"seconds": seconds, **self.top}), ("[every]", self.every)]
        tables += [(f"[look.{name}]", look) for name, look in self.look.items()]
        tables += [(f"[actor.{toml(name)}]", actor) for name, actor in self.actor.items()]
        for kind, items in self.items.items():
            tables += [(f"[[{kind}]]", item) for item in sorted(items, key=lambda i: i["at"])]
        out = ""
        for head, fields in tables:
            out += head + "\n" + "".join(f"{k} = {toml(v)}\n" for k, v in fields.items() if v is not None) + "\n"
        (self.dir / "edit.toml").write_text(out.lstrip(), encoding="utf8")
        print(f"{self.dir}: {seconds:.1f} s, {len(self.items['cut'])} cuts")
