"""Pictures from a video's cuts on one sheet, each with its cut's number and second, to look a whole
video over at a glance. Needs `ffmpeg` and `pip install pillow`.

    python sheet.py ego/edit.toml draft.mp4 sheet.png
    python sheet.py ego/edit.toml draft.mp4 sheet.png --cuts 3,8 --at .1,.5,.9 --width 400

To scout places for the camera, make every cut of an edit one picture long and use `--at 0`.
"""

import argparse
import subprocess
import tomllib
from concurrent.futures import ThreadPoolExecutor
from io import BytesIO
from pathlib import Path

from PIL import Image, ImageDraw

args = argparse.ArgumentParser()
args.add_argument("edit", type=Path)
args.add_argument("video")
args.add_argument("out")
args.add_argument("--cuts", help="which; all when left out")
args.add_argument("--at", default=".2,.8", help="how far into a cut, 0 to 1")
args.add_argument("--width", type=int, default=270)
args.add_argument("--across", type=int, default=9)
args = args.parse_args()

edit = tomllib.loads(args.edit.read_text(encoding="utf8"))
starts = [cut["at"] for cut in edit["cut"]] + [edit["seconds"]]
cuts = [int(n) for n in args.cuts.split(",")] if args.cuts else range(len(starts) - 1)
stills = [(n, starts[n] + (starts[n + 1] - starts[n]) * float(at)) for n in cuts for at in args.at.split(",")]



def still(job):
    cut, t = job
    look = ["-ss", f"{t:.3f}", "-i", args.video, "-frames:v", "1", "-vf", f"scale={args.width}:-2"]
    png = subprocess.run(["ffmpeg", "-v", "error", *look, "-c:v", "png", "-f", "image2pipe", "-"], capture_output=True, check=True)
    picture = Image.open(BytesIO(png.stdout)).convert("RGB")
    ImageDraw.Draw(picture).text((4, 2), f"{cut}  {t:.1f}", font_size=16, stroke_width=2, stroke_fill="black")
    return picture


with ThreadPoolExecutor(8) as pool:
    pictures = list(pool.map(still, stills))
w, h = pictures[0].size
sheet = Image.new("RGB", (w * min(args.across, len(pictures)), h * -(-len(pictures) // args.across)))
for i, picture in enumerate(pictures):
    sheet.paste(picture, (i % args.across * w, i // args.across * h))
sheet.save(args.out)
