# The studio

Stages a scene with bots on a private game server on your own machine, records it once, and films
the recording as often as you like. Nothing here is part of the game or of the browser build.

| crate | what |
|---|---|
| `wenilla-studio` | the director: makes the bots, plays a scene, writes a **take** |
| `wenilla-film` | the camera: the client, replaying a take with no server and writing a video |
| `wenilla-take` | the two file formats they share, a take and a **shot** |

The client's half is `benilla-app`'s `studio` feature (`crates/benilla-app/src/studio`), off
everywhere but in `wenilla-film`.

## Use

The studio realm comes from wenilla-realm (`studio/README.md` there):

```bash
./studio/studioctl up                                                  # in wenilla-realm
cargo run --release -p wenilla-studio -- --env ../wenilla-realm/studio/.env setup   # once
cargo run --release -p wenilla-studio -- --env ../wenilla-realm/studio/.env \
  record crates/wenilla-studio/scenes/proof.toml proof.take
cargo run --release -p wenilla-studio -- info proof.take
WOW_DATA=/path/to/WoW/Data cargo run --release -p wenilla-film -- \
  proof.take crates/wenilla-studio/shots/proof.toml proof.mp4
```

Filming needs the 1.12.1 game data, `ffmpeg` on the path and a graphics card. It does not need the
realm to be up.

## Setting a video to a song

An **edit** lays shots from any number of takes on a song, with the words over them. Its format is
at the top of `src/edit.rs`, and `edits/hound.toml` is a whole one: 69.6 seconds, 43 cuts, filmed
from the three `scenes/hound-*.toml`.

```bash
cargo build --release -p wenilla-film -p wenilla-studio
cargo run --release -p wenilla-studio -- edit song.toml draft.mp4 --draft   # 540x960, 30 a second
cargo run --release -p wenilla-studio -- edit song.toml song.mp4            # 1080x1920, 60 a second
```

A cut is filmed once and kept in `<video>.shots/`, so changing one films only that one. Delete the
folder when the video is done. Songs, takes and videos stay out of the repository.

To find where to put the camera, `wenilla-studio where fight.take pull 3` says where everyone
stands three seconds after the mark `pull`.

## Setting a video to what is said

An edit needs no song. `voices/speak.py` turns a script into voices made up from a description, with
the time of every word beside them; a `[[say]]` plays one, writes its words and moves the mouth of
whoever says it. Titles, pins and rings on the ground, trails, pictures and loot cards go over the
picture (`src/words.rs`).

A video of more than a few cuts is easier to write as a storyboard, a short Python script where a
line said moves the clock on:

| `storyboard/` | what |
|---|---|
| `reel.py` | writes the edit |
| `props.py` | sounds, fonts, icons, zone maps, chat boxes and quest pages out of the game's files |
| `sheet.py` | a video's cuts on one picture, to check it or to scout places for the camera |
| `how-big/` | a whole one: 34 seconds, made from `scenes/zoo.toml` |

`shorts/` is the working folder of the videos made so far, 71 storyboards with what they share, and how to set
up a new machine for them: [shorts/README.md](shorts/README.md).

What saves the most time:

- **Guests.** A shot can stand anyone from any take, or any creature by its model, anywhere on the
  take's map: `[[guest]]`. One take on a continent films all of it, so most videos need no new scene.
  `[actor.Ada]` in an edit says once where a guest comes from.
- **Scout first.** Put the actor at a dozen places, film one picture of each and look at the sheet.
  Outdoors, bushes, fences and slopes are in the way more often than not; in a cave the camera ends
  up behind the wall. `ground = true` stands a guest on the terrain, `floor = true` on the floor of a
  cave or a house.
- **Close-ups follow the head.** `around = "Ada's head"` keeps a face in the picture that breathes,
  sways and leans; `around = "Ada"` frames the spot they stand on.
- Whoever talks or looks somewhere stands still otherwise: no scratching and shuffling at random.
- Nobody wears a guild tabard unless the edit asks: a bot's is blank.
- Videos come out as loud as the apps play them. `loud` changes it.

## Scenes

What a scene can do that is not obvious:

- `.modify faction 35` on a creature makes it friendly, so it can stand for its portrait; `14`
  makes it hostile again. Do it before the raid is near.
- `.npc follow` makes a creature chase the director, who runs ahead of it unseen.
- A bot takes most orders from the whole group (`order`), but an order with a word after it, such
  as `emote wave`, works for one bot only when whispered (`to`).
- Start each shot from a mark. Without one it starts at the take's first second, which is often
  another map.
- Dead creatures the dungeon came with come back when despawned. A shot leaves them out by name:
  `hide = ["Molten Giant"]`.

## How it works

- **Recording.** A game master nobody can see stands in the scene and writes down every packet the
  server sends, with the time it arrived. It asks for the name, creature and item data a client
  would ask for later, so that the answers are in the take.
- **Filming.** The client gets the take in place of a socket. Every clock the world runs on is the
  film's, so a picture that takes a second to draw is still one sixtieth of a second later than the
  last. The recorder's own character is left out, and so are the interface and all names.
- **The same take films the same way** as far as the server decided it: who stands where, who
  casts, who dies. What the client makes up itself differs a little each time: particles, and which
  of its attacks a creature swings.

A take starts being filmed at the last time its recorder changed maps, so a scene should not cross
one in the middle of a shot.

The director only ever connects to 127.0.0.1; there is no setting for another address.
