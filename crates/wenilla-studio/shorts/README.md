# Shorts

The vertical videos: a storyboard and its narration for each, the short hands they share, the scenes they
are filmed in, and the scripts that speak, film and check them. [STORIES.md](STORIES.md) says what each one
tells and rests on, and what has been told already. How the studio itself works is in
[the README above](../README.md).

Git holds what we wrote. Recordings, voices, videos and anything out of the game's files stay out of it: the
game's are Blizzard's, and this repository is public.

## A new machine

1. **The game's data**: the `Data` folder of a 1.12.1 client.
2. **Packages.** On Arch and CachyOS:

   ```bash
   sudo pacman -S --needed base-devel git rustup clang pkgconf alsa-lib systemd-libs ffmpeg uv vulkan-radeon
   rustup default stable
   ```

   `vulkan-radeon` is for AMD. On Windows: Rust, `ffmpeg`, `uv` and Git Bash, which the scripts here run in.
3. **The programs**, from the repository's root:

   ```bash
   cargo build --release -p wenilla-film -p wenilla-studio -p benilla-formats
   ```
4. **Python.** Two environments, so that the voices' big one cannot break the small one. From this folder:

   ```bash
   uv venv --python 3.12 .venv && uv pip install --python .venv pillow numpy
   uv venv --python 3.12 .voice
   uv pip install --python .voice torch torchaudio --index-url <the build for your card>
   uv pip install --python .voice qwen-tts faster-whisper librosa
   ```

   Install PyTorch first, or `qwen-tts` brings one that may not fit the card. For a Ryzen AI Max (`gfx1151`),
   AMD has its own index, `https://repo.amd.com/rocm/whl/gfx1151/`; see
   [AMD's guide](https://rocm.docs.amd.com/projects/install-on-linux/en/latest/install/3rd-party/pytorch-install.html)
   for the version that goes with your ROCm. Then check:

   ```bash
   .voice/bin/python -c "import torch; print(torch.__version__, torch.cuda.is_available())"
   ```

   If it says `False`, put `SPEAK_DEVICE="cpu"` in the settings: slow, but it speaks.
5. **Settings**: `cp settings.example.sh settings.sh`, and set `WOW_DATA`, `PY=".venv/bin/python"` and
   `VOICE_PY=".voice/bin/python"`.
6. **What git does not hold.** With a copy of the old machine's sources folder, `bash restore.sh /path/to/it`
   brings in the takes, props and voices. Without it, record the scenes you need (below) and let `speak.sh`
   say the lines anew. A few older storyboards also show pictures that were made by hand; those come only
   from the copy.
7. **Fonts and tables**, once: `.venv/bin/python props.py`.
8. **One short film to see that it works**, ten shots: `bash film.sh zone draft.mp4 --draft`.

Not tried on Linux yet, only on Windows. Two things to watch there: the film program opens a small window and
needs it to keep its shape, so a tiling desktop must let it float; and under Wayland a covered window may stop
drawing, so leave it in sight if a film stands still.

## Making one

1. Write `<name>/script.toml`: copy the `[voice.teller]` part from another one, then a `[[line]]` for each
   paragraph.
2. `bash speak.sh <name>` makes the voices and the time of every word. `python words.py <name>` prints
   them by number. `bash dryv.sh <name>` is a silent
   rehearsal, to lay out pictures before that.
3. Write `<name>/make.py`. `alterac`, `thrall` and `rend` are the newest way: `deep.py`'s `line(r, T, id, gap,
   *shots)`, where each `sh('word', camera, ...)` starts on a spoken word (`'and:2'` is the second "and",
   `'ice~-.4'` is 0.4 s before "ice"). It prints `!!` for shots shorter than 0.45 s.
4. `bash jobs.sh <name>:::150:20` films a draft and puts its cuts on `scout/<name>.png`. Look at it. Most
   faults show there: somebody out of the picture, a fence in the way, the wrong title over a face.
5. `bash film.sh <name> final.mp4`, then `bash check.sh <name>`. Only shots that changed are filmed again.
6. `bash deliver.sh <name>` copies it to `OUT` under its title in `titles.txt`.

For several at once: `bash worker.sh one final`, and names into `queue_one.txt`; `STOP` ends it.

| to find | use |
|---|---|
| what a creature looks like | `python look.py scout/a.png 9778 9806` (display ids) |
| which ids use a model | `python models.py wyvern` |
| whether a place is flat and open | `python place.py scout/a.png "kal hold 6470 -4180 90 8 1.3 720"` |
| a camera place in a room | `python scd.py shots.py` |
| what stands where on a map | `python adt.py Azeroth x0 x1 y0 y1`, and `wmoat.py` inside a building |

Rules of thumb:

- One speech job at a time, and no filming beside it. About four shots at once (`JOBS`, over all films) is as much as
  32 GB of memory takes.
- The land loads round the camera. A take only has to be on the right continent: `HOLD` for Kalimdor, `OUT`
  for the Eastern Kingdoms. `m1` stands any creature there, `g1` anybody from any take.
- A camera's `angle` is a direction in the world. Equal to somebody's yaw, it looks them in the face. In a shot
  of two, aim between them.
- Nobody walks through walls by themselves: run people along open ground, and look at the whole of such a shot.

## Recording new scenes

Needs Docker and the studio realm of wenilla-realm (`studio/README.md` there), with its map data already
extracted. Set `REALM_ENV` to its `.env`, bring the realm up, then `bash record.sh <scene>`. Filming needs
neither.

## House rules

- Lore, raids and Warcraft 1 to 3, told from the beginning to the place you know. No quest guides.
- True in the old world and in WoW: Forever, or told openly as "how it was". No talents, loot or boss health, and
  no promise that something will open.
- No interface, names or health bars, and no empty guild tabards.
- Say in a pinned comment who stands in for whom.
- Listen to a video before posting it. The checks measure; they do not hear.
