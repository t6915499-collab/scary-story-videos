# kit2d: animated monster stories
One folder per episode: `episodes/DATE-SLOT-name/` with `story.py` (narration, sound cues) and `film.js` (monster, places, one shot per line).
`episodes/2026-12-25-noon-el-silbon/` is the quality bar and the worked example. Read both files before making a new one.

1. `bash kit/make.sh setup` (voice model)
2. `python3 kit2d/sound.py EPISODE_DIR` writes build/mix2d.wav and build/t2d.json with the timings (about 3 minutes)
3. `python3 kit2d/render.py EPISODE_DIR sheet T1 T2 ...` draws up to 20 moments into build/sheet2d.jpg (seconds)
4. `python3 kit2d/render.py EPISODE_DIR film build/out.mp4` renders everything (about 6 minutes; run it in the background)

Engine (`engine.js`): canvas 1080x1920. `cam(x,y,zoom)` then `L(depth, fn)` for parallax layers (0 sky, 1 main plane). Shapes `P` polygon, `B` smooth blob, `E` ellipse, `RR` rounded box, `limb`, `ik`, `glow`, `at`, `T` text, `rings`, `notes`.
Ready-made: `hero`, `dog`, `bone`, `card` (monster card), `paper` + `pman` (cut-paper legend), captions and film grain are automatic.
`SHOTS[id]` = `{draw(g,u,t,l)}`: g seconds into the shot, u 0..1, t film time, l seconds since the line started. `SHOTS.intro` is the cold open.
Every episode draws its own monster and places in its own `film.js`. Captions sit at y 1370-1540: keep faces and key objects above that.
`story.py` may add its own sounds: `SOUNDS={'name': lambda R,rng: array}`.
A line may have a sixth value `dict(voice=, pitch=, rough=1, gap=seconds)` for a second voice such as the monster; `SAYS={'name': (text, dict)}` makes spoken sound effects; an SFX position can be a number (start of that sentence). `am_fenrir` at pitch .78 stays easy to understand, deeper `am_onyx` does not. Example: `episodes/2026-12-28-noon-kallikantzaros/`.
