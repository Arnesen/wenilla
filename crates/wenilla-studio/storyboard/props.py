"""Things out of the game's own files for a video to show or play: sounds, fonts, icons, a zone's
map with a way growing over it, a chat box, a quest's page.

    from props import Props

    props = Props("props", data="/path/to/WoW/Data")
    props.sound("murloc.wav", r"Sound\\Creature\\Murloc\\mMurlocAggroOld.wav")
    props.chat([("[Zulrek] whispers: port org", WHISPER)], "whispers.png")

Everything lands in the given folder and is made once. It is Blizzard's: never commit it. Needs
`cargo build --release -p benilla-formats --bins` and `pip install pillow`.
"""

import os
import struct
import subprocess
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

EXTRACT = Path(__file__).parents[3] / "target/release/benilla-extract"

# The chat's colours.
SAY, YELL, WHISPER = (255, 255, 255), (255, 64, 64), (255, 128, 255)
GUILD, RAID, WARNING = (64, 255, 64), (255, 127, 0), (255, 72, 0)
GENERAL, SYSTEM, LOOT = (255, 192, 192), (255, 255, 0), (0, 170, 0)

RED, DARK_RED = (255, 40, 20, 255), (60, 0, 0, 255)


def wrap(draw, text, font, width):
    lines = [""]
    for word in text.split():
        longer = f"{lines[-1]} {word}".strip()
        if draw.textlength(longer, font=font) > width:
            lines.append(word)
        else:
            lines[-1] = longer
    return lines


class Props:
    def __init__(self, folder, data=None):
        self.dir = Path(folder)
        self.data = data or os.environ["WOW_DATA"]

    def _extract(self, how, path, name):
        out = self.dir / name
        if not out.exists():
            out.parent.mkdir(parents=True, exist_ok=True)
            subprocess.run([EXTRACT, self.data, how, path, out], capture_output=True)
            if not out.exists():
                raise FileNotFoundError(path)
        return out

    def sound(self, name, path):
        return self._extract("extract", path, name)

    def picture(self, name, path):
        return self._extract("blp", path, name)

    def font(self, name, size):
        """FRIZQT__, MORPHEUS, SKURRI or ARIALN."""
        return ImageFont.truetype(self._extract("extract", f"Fonts\\{name}.TTF", f"fonts/{name}.TTF"), size)

    def _table(self, name):
        """A DBC's rows as whole numbers, and what turns one into its text."""
        raw = self._extract("extract", f"DBFilesClient\\{name}.dbc", f"dbc/{name}.dbc").read_bytes()
        _, rows, columns, size, _ = struct.unpack("<4s4I", raw[:20])
        texts = raw[20 + rows * size :]
        read = [struct.unpack_from(f"<{columns}I", raw, 20 + i * size) for i in range(rows)]
        return read, lambda at: texts[at : texts.index(b"\0", at)].decode("latin1")

    def icon(self, name, display):
        """The icon of an item's display id."""
        rows, text = self._table("ItemDisplayInfo")
        return self.picture(name, f"Interface\\Icons\\{text(next(r[5] for r in rows if r[0] == display))}.blp")

    def zone(self, name):
        """A zone's map, all of it discovered, and what turns a place into a spot on it, 0 to 1."""

        def tile(n):
            path = f"Interface\\WorldMap\\{name}\\{n}.blp"
            return Image.open(self.picture(f"map/{name}/{n}.png", path)).convert("RGBA")

        whole = Image.new("RGBA", (1024, 768))
        for i in range(12):
            whole.paste(tile(f"{name}{i + 1}"), (i % 4 * 256, i // 4 * 256))
        rows, text = self._table("WorldMapArea")
        area = next(r for r in rows if text(r[3]).lower() == name.lower())
        west, east, north, south = struct.unpack("<4f", struct.pack("<4I", *area[4:8]))
        rows, text = self._table("WorldMapOverlay")
        for row in rows:
            if row[1] != area[0] or not text(row[8]):
                continue
            part, (w, h, x, y) = text(row[8]), row[9:13]
            across = -(-w // 256)
            for i in range(across * -(-h // 256)):
                dx, dy = i % across * 256, i // across * 256
                piece = tile(f"{part}{i + 1}")
                piece = piece.crop((0, 0, min(piece.width, w - dx), min(piece.height, h - dy)))
                whole.alpha_composite(piece, (x + dx, y + dy))
        spot = lambda x, y: ((west - y) / (west - east), (north - x) / (north - south))
        return whole.crop((0, 0, 1002, 668)), spot

    def route(self, name, places, out, pictures=12, crop=None, cross=()):
        """A zone's map with a dotted way through `places` growing over it, picture by picture:
        `out` with 00.png and so on after it, for an edit's [[picture]]s."""
        whole, spot = self.zone(name)
        whole = whole.resize((2004, 1336), Image.LANCZOS)
        at = lambda place: (spot(*place)[0] * 2004, spot(*place)[1] * 1336)
        way, dots = [at(p) for p in places], []
        for (ax, ay), (bx, by) in zip(way, way[1:]):
            steps = max(1, round(((bx - ax) ** 2 + (by - ay) ** 2) ** 0.5 / 13))
            dots += [(ax + (bx - ax) * i / steps, ay + (by - ay) * i / steps) for i in range(steps)]
        files = []
        for n in range(pictures + 1):
            picture = whole.copy()
            draw = ImageDraw.Draw(picture)
            for x, y in dots[: max(1, len(dots) * n // pictures)]:
                draw.ellipse((x - 6, y - 6, x + 6, y + 6), fill=DARK_RED)
                draw.ellipse((x - 4.5, y - 4.5, x + 4.5, y + 4.5), fill=RED)
            for x, y in map(at, cross if n == pictures else ()):
                for width, colour in ((16, DARK_RED), (9, RED)):
                    draw.line((x - 20, y - 20, x + 20, y + 20), fill=colour, width=width)
                    draw.line((x - 20, y + 20, x + 20, y - 20), fill=colour, width=width)
            files.append(self.dir / f"{out}{n:02}.png")
            picture.crop(crop or (0, 0, 2004, 1336)).convert("RGB").save(files[-1])
        return files

    def chat(self, lines, out, width=1000, size=40, rows=9):
        """The chat box, showing the last of `(text, colour)`."""
        font, step = self.font("ARIALN", size), size * 1.22
        box = Image.new("RGBA", (width, int(rows * step) + 24), (0, 0, 0, 96))
        draw = ImageDraw.Draw(box)
        shown = [(line, colour) for text, colour in lines for line in wrap(draw, text, font, width - 40)][-rows:]
        for i, (line, colour) in enumerate(shown):
            y = box.height - 12 - (len(shown) - i) * step
            draw.text((21, y + 3), line, font=font, fill=(0, 0, 0, 220))
            draw.text((18, y), line, font=font, fill=colour)
        box.save(self.dir / out)
        return self.dir / out

    def quest(self, title, body, out, tail=(), scale=2.4):
        """A quest giver's page; `tail` is what it asks for, in red under it."""
        page = Image.new("RGBA", (384, 512))
        for part, x, y in (("TopLeft", 0, 0), ("TopRight", 256, 0), ("BotLeft", 0, 256), ("BotRight", 256, 256)):
            path = f"Interface\\QuestFrame\\UI-QuestGreeting-{part}.blp"
            page.paste(Image.open(self.picture(f"quest/{part}.png", path)).convert("RGBA"), (x, y))
        s = lambda v: int(v * scale)
        page = page.resize((s(384), s(512)), Image.LANCZOS)
        draw, font, y = ImageDraw.Draw(page), self.font("FRIZQT__", s(18)), s(118)
        brown = (40, 18, 0, 255)
        draw.text((s(28), s(84)), title, font=self.font("MORPHEUS", s(24)), fill=brown, stroke_width=1, stroke_fill=brown)
        for paragraph in body:
            for line in wrap(draw, paragraph, font, s(272)):
                draw.text((s(28), y), line, font=font, fill=(30, 16, 4, 255))
                y += s(22)
            y += s(9)
        for line in tail:
            draw.text((s(28), y), line, font=self.font("FRIZQT__", s(19)), fill=(110, 16, 0, 255))
            y += s(26)
        page.crop((0, 0, s(352), s(442))).save(self.dir / out)
        return self.dir / out
