"""How big are they really? Creatures side by side, measured in Grosh. From `scenes/zoo.toml`,
recorded as `zoo.take` beside this file. Run it from `storyboard/`:

    python ../voices/speak.py how-big/script.toml how-big/voice
    WOW_DATA=/path/to/WoW/Data python -m how-big.board
    wenilla-studio edit how-big/edit.toml how-big/draft.mp4 --draft
"""

from props import Props
from reel import Reel, emote, gaze, key, push, stand

SOUTH = 180
# An empty stretch of the Flats: south end of the line, and the ground's height.
X, Y, GROUND = -6330.0, -3990.0, -58.8
GOLD, WHITE = "FFD100", "FFFFFF"

# Name, height in yards as filmed (raised wings and flames count), and the room to leave it.
GROSH = 2.23
LINE = [
    ("Rat", 0.41, 2),
    ("Murloc Forager", 1.27, 2.4),
    ("Hogger", 2.01, 3),
    ("Grosh", GROSH, 3),
    ("Thrall", 2.86, 3.4),
    ("Stitches", 4.58, 5),
    ("Buru the Gorger", 10.48, 10),
    ("Molten Giant", 11.45, 11),
    ("Kel'Thuzad", 15.74, 14),
    ("King Mosh", 20.86, 16),
    ("Lord Kazzak", 25.44, 22),
    ("Onyxia", 25.8, 26),
    ("Nefarian", 27.57, 28),
    ("Sapphiron", 31.3, 32),
    ("Ragnaros", 61.53, 52),
]
SHORT = {"Murloc Forager": "Murloc", "Buru the Gorger": "Buru"}

props = Props("how-big/props")
props.sound("music.mp3", r"Sound\Music\ZoneMusic\Desert\DayDesert01.mp3")
props.sound("thud.wav", r"Sound\Spells\KnockDown.wav")

r = Reel("how-big", {"Morticus": WHITE, "Grosh": "E0B080"}, fps=24, gamma=1.05, grade="vignette=PI/6")
r.every.update({"take": "../zoo.take", "mark": "zoo", "from": 3.0, "minute": 760, "samples": 32, "shutter": 0.5})
# The recorded ones stay out of the picture; the line is made of guests.
r.every["hide"] = [name for name, *_ in LINE] + [
    "Morticus", "Mechanical Chicken", "Edwin VanCleef", "Cairne Bloodhoof", "Devilsaur", "Magmadar",
    "Golemagg the Incinerator", "The Prophet Skeram", "Azuregos", "Ysondre", "Ossirian the Unscarred", "C'Thun",
]  # fmt: skip


def guest(name, x, y, called=None, **k):
    return stand(called or f"{name} 2", x, y, SOUTH, **{"is": name}, take="../zoo.take", **k)


def title(at, until, text, size, y, colour=GOLD):
    r.add("title", at=at, until=until, text=text, size=size, y=y, colour=colour)


y, before, places = Y, 0, {}
for name, height, room in LINE:
    y, before = y + (before + room) / 2, room
    places[name] = y
line = [guest(name, X, places[name]) for name, *_ in LINE]
# A small Grosh at the feet of the big ones.
line += [guest("Grosh", X - h * 0.42, places[n] - w * 0.2, f"Grosh by {n}") for n, h, w in LINE if h > 4]

grosh, morticus = guest("Grosh", X - 40.3, Y + 1.6), guest("Morticus", X - 40, Y)
who_m, who_g = "Morticus 2", "Grosh 2"
sheathed = {"who": who_m, "at": -3, "draw": False}

r.t = 0.2
r.say("m1", who_m, gap=0.15)
both = {"around": who_m, "look": [0, 0.75, 1.45], "distance": 6, "angle": 183, "height": 0.1, "fov": 46}
r.cut(
    0,
    push(4.6, both, {"distance": 4.6}),
    guest=[morticus, grosh],
    act=[sheathed, emote(who_m, 0.3, 6)],
    gaze=[gaze(who_m, tilt=0.0), gaze(who_m, who_g, r.t - 1.1), gaze(who_g, who_m)],
)
title(0, r.t - 0.1, "HOW BIG", 170, 0.11)
title(0, r.t - 0.1, "are they really?", 84, 0.185)

at = r.say("g1", who_g, gap=0.3)
one = {"around": who_g, "look": [0, 0, 1.3], "distance": 4.6, "angle": 181, "height": 0.1, "fov": 46}
r.cut(at - 0.1, push(2, one, {"distance": 4.2}), guest=[grosh], gaze=[gaze(who_g, tilt=0.0)], act=[emote(who_g, 0.15, 5)])
title(at + 0.35, r.t - 0.05, "1 GROSH", 150, 0.12)

# Along the line, a moment at each, as far off as it is tall.
start, t, camera, stops = r.t, 0.0, [], []
for name, height, _ in LINE:
    here = {"look": [X, places[name], GROUND + height * 0.56], "distance": max(3.2, height * 1.75)}
    here |= {"angle": 180, "height": height * 0.04 + 0.15, "fov": 50}
    stay = 0.62 if height < 20 else 0.85
    camera += [key(t, **here), key(t + stay, **here | {"distance": here["distance"] * 0.97})]
    stops.append(t)
    t += stay + 0.5
camera.append(key(t + 0.2, **here | {"distance": here["distance"] * 0.95}))
r.cut(start, camera, guest=line)
for (name, height, _), at, after in zip(LINE, stops, stops[1:] + [t + 0.37]):
    at, until, times = start + max(0.05, at - 0.22), start + after - 0.27, height / GROSH
    title(at, until, SHORT.get(name, name).upper(), 96, 0.1, WHITE)
    title(at, until, f"{times:.1f} GROSH" if times < 9.95 else f"{times:.0f} GROSH", 130, 0.165)
    r.add("sound", at=at + 0.1, file="props/thud.wav", gain=min(12, height / 3) - 16)
r.t = start + t + 0.45

at = r.say("m2", who_m, gap=0.35)
alone = {"around": who_m, "look": [0, 0.3, 1.5], "distance": 4.2, "angle": 182, "height": 0.05, "fov": 46}
r.cut(
    at - 0.2,
    push(2.8, alone, {"look": [0, 0.1, 1.55], "distance": 3}),
    guest=[morticus],
    act=[sheathed, emote(who_m, 0.2, 1)],
    gaze=[gaze(who_m, tilt=0.0)],
)

at = r.say("g2", who_g, gap=0.5, gain=4.0)
by = places["Ragnaros"] - 32
giant = guest("Grosh", X + 30, by + 2, who_g, scale=62.0)
up = {"look": [X, by, GROUND + 66], "distance": 190, "angle": 180, "height": -50, "fov": 54}
r.cut(
    at - 0.15,
    [
        key(0, look=[X - 60, by, GROUND + 4], distance=60, angle=180, height=1.5, fov=54),
        key(0.9, **up),
        key(2.4, **up | {"distance": 200, "height": -52}),
    ],
    guest=[g for g in line if g["who"] != who_g] + [giant],
    act=[emote(who_g, 0.5, 15)],
    shake=1.4,
)

at = r.say("m3", who_m)
close = {"around": f"{who_m}'s head", "look": [0, 0, -0.05], "distance": 1.7, "angle": 182, "height": 0.05, "fov": 42}
r.cut(at - 0.15, push(3, close, {"distance": 1.4}), guest=[morticus], act=[sheathed], gaze=[gaze(who_m, tilt=0.0)], aperture=0.015)
r.end = r.t + 1.55
title(at + 0.35, r.end, "GROSH'S EGO", 130, 0.11)
title(at + 0.7, r.end, "62 GROSH", 100, 0.18)

r.add("sound", at=0, file="props/music.mp3", gain=-11.0, seconds=r.end, fade_in=0.2, fade_out=0.8, under=True)
r.write()
