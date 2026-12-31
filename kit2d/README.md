# kit2d: animated monster stories
One folder per episode: `episodes/DATE-SLOT-name/` with `story.py` (narration, sound cues) and `film.js` (monster, places, one shot per line).
`episodes/2026-12-25-noon-el-silbon/` is the quality bar and the worked example. Read both files before making a new one.

1. `bash kit/make.sh setup` (voice model)
2. `python3 kit2d/sound.py EPISODE_DIR` writes build/mix2d.wav (voice, effects, song) and build/t2d.json with the timings (about 4 minutes; the next runs under 1 minute, because spoken lines are kept in build/tts)
3. `python3 kit2d/render.py EPISODE_DIR sheet T1 T2 ...` draws up to 20 moments into build/sheet2d.jpg (seconds)
4. `python3 kit2d/render.py EPISODE_DIR film build/out.mp4` renders everything (about 6 minutes; run it in the background)
5. Only the sound changed and the timings are the same? `python3 kit2d/render.py EPISODE_DIR audio build/out.mp4` puts the new sound on the finished film

Engine (`engine.js`): canvas 1080x1920. `cam(x,y,zoom)` then `L(depth, fn)` for parallax layers (0 sky, 1 main plane). Shapes `P` polygon, `B` smooth blob, `E` ellipse, `RR` rounded box, `limb`, `ik`, `glow`, `at`, `T` text, `rings`, `notes`.
Ready-made: `hero`, `dog`, `bone`, `card` (monster card), `paper` + `pman` (cut-paper legend), captions and film grain are automatic.
`SHOTS[id]` = `{draw(g,u,t,l)}`: g seconds into the shot, u 0..1, t film time, l seconds since the line started. `SHOTS.intro` is the cold open.
Every episode draws its own monster and places in its own `film.js`. Captions sit at y 1370-1540: keep faces and key objects above that.
Lines with `gap` may have long sentences: captions follow the start of every sentence.
`story.py` may add its own sounds: `SOUNDS={'name': lambda R,rng: array}`.
A line may have a sixth value `dict(voice=, pitch=, rough=1, gap=seconds)` for a second voice such as the monster; `SAYS={'name': (text, dict)}` makes spoken sound effects; an SFX position can be a number (start of that sentence). `am_fenrir` at pitch .78 stays easy to understand, deeper `am_onyx` does not. Example: `episodes/2026-12-28-noon-kallikantzaros/`.

## The song
Every story has its own catchy song in the background: 136 BPM, hard kick, galloping bass, a short sinister tune, and it breaks off and drops back in where the story does. `music.py` plays it from `SONG` in `story.py` and sets the loudness itself: it steps back while somebody speaks and is full in the pauses, the opening and the end. Without a `SONG` a standard song is used, `SONG=None` switches it off. Worked example: `episodes/2026-12-30-noon-mikoshi-nyudo/`.
```
SONG=dict(root='A',scale='japan',bpm=136,folk='koto',drop='shamisen',perc='taiko',
 hook ="1--1--2-4------- 2--2--3-5------- 3--3--4-6------- 5-4-3-2-1-------",bass ="1 2 3 4/1",
 hook2="6---6-5-4---4-3- 4-------5-4-3-4- 5---5-4-3---3-2- 1-------1-2-1---",bass2="1 4 3 1",
 plan=[('intro','full'),('open','groove'),('wind','folk'),('late','stop',dict(at=2.75)),('rustle','tense'),('up','full'),...])
```
**Tune.** `hook` is the tune, 4 bars of 16 signs: `1`-`9` note of the scale (going on into the next octave), `'` octave up, `,` octave down, `#` `b` half a tone, `-` hold, `.` rest. `hook2` is the answer; they are played A A B A. `bass` has one note of the scale per bar, `4/1` = half a bar each.
- Always write a new tune. Never use the melody of an existing song, film, game or video, not even a changed one.
- Catchy means: one short rhythm, repeated three times on different notes, then a run that ends on `1`. Few notes, one bigger jump, long notes at the end of a bar. If you can't hum it after reading it twice, make it simpler.
- Let the tune do what the monster does (Mikoshi-nyudo grows, so every phrase climbs higher).

**Country.** `folk` plays the tune in the legend and under the voice, `drop` (optional) replaces it in the beat.

| Legend from | scale | folk | perc |
|---|---|---|---|
| Japan | japan, hirajoshi | koto, shamisen, flute | taiko |
| Southeast Asia, Indonesia | pelog, pentatonic | gongs, flute | taiko |
| Middle East, North Africa, Turkey | hijaz, byzantine | oud, flute | frame |
| India, Persia | byzantine, hijaz | oud, flute, bells | frame |
| Greece, Balkans, Hungary | hijaz, hungarian | fiddle, guitar, oud | frame |
| Russia, Poland, Ukraine | harmonic, hungarian | accordion, fiddle, choir | frame |
| Germany, Alps, France, Italy | harmonic, minor | accordion, musicbox, bells | wood |
| Scandinavia, Iceland | dorian, minor | fiddle, harp, choir | frame |
| Ireland, Britain | dorian, minor | harp, flute, fiddle | frame |
| Spain, Latin America | phrygian, harmonic | guitar, flute | shaker |
| Africa, Caribbean | pentatonic, dorian | mbira, banjo | shaker |

**Plan.** `(line id, part)` starts a part at the picture cut of that line. `'id:b'` = end of the line, `'id:2'` = its third sentence (only lines with `gap`), third value `dict(at=seconds later, up=half tones higher, gain=)`.
- `full` everything, loudest: the opening, the moment the monster strikes (this is the drop; a build-up before it comes by itself), the last picture
- `groove` beat with a quieter tune: under the voice; `folk` the country's instrument and hand drums: the legend, or `up=12` for something small and silly
- `tense` quiet pulse and trembling strings: before a drop, 4 to 10 seconds; `box` slow music box: a false calm; `hits` one stab per sentence (line with `gap`)
- `stop` dead silence, 2 to 4 seconds: where the story goes silent; `last` one final note
- Use at least two drops with a `tense` or `stop` before each, and not more than about 12 seconds of `stop` in the whole film. Let the opening be `full` from the first picture.

**Check.** `sound.py` prints every part with "voice above song": 8 dB or more in `full`, 10 or more in the other parts. If a line is hard to understand, raise `margin` (normal 10) in `SONG`, and don't put loud effects on top of important words: place them in the pauses. Effects need less loudness than before, the song carries the energy.
