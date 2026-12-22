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
