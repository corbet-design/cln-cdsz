# How to describe sounds

## 1. Border

`cdsz` describes everything heard except speaking voices: music (including sung or wordless vocals), speech beds, stingers, logos, sound effects, UI sounds, ambience and **voice room acoustics** (`space`, `distance`). Speaking voices belong to `cdsv`; lyrics and spoken words to `cdst`/`cdss`; screen/stage hit timing to `cdsm`/`cdsk`; engines and recordings to audio generators/sound generators; technical soundness (format, peaks, encoder loop gaps, clipping) and rights to quality tools and the order.

## 2. Where to start

Fill `essence` first (`character`, `signature`, `never`), then `kind`, `sources`, `timbre`, `space` and `duration` (add `genre`, `tempo`, `arc` for music; `variation` for repeated UI or picture cues). Listeners recognise a sound in tenths of a second by **spectral shape and transient bite** (`timbre` + `sources`, `PMC5405345`, `Timbre`).

Omit what does not apply: `cdsv` room profiles set only `acoustics`; non-musical effects omit `genre` and `music`; clips `< 0.4 s` omit `loudness` (400 ms BS.1770 blocks); single hits omit `dynamics` (EBU R 128 LRA needs `>= 1 min`). Small speakers roll off below `~200 Hz`, so give `sub`/`deep` cues audible harmonics (`230–1,000 Hz`, `santa-boss-fights` `old-nick/tools/audio/sfx.py`) unless headphones are guaranteed. Starting-point `loudness` (break for cinema or quiet beds): `-14 LUFS` for songs (`one-shot`); `-23 ± 2 LUFS` (`<= 12 dB` transient rise) for interactive ambience (`de-kat-windmill`).

## 3. How to describe one well

- **Fill core levers:** Set `genre`, `character`, `sources` and `tempo` when you care (plus `era`, `space`, `arc`). Describe traits rather than artist names; real-person emulation follows `cds/docs/CONCEPT.md`.
- **Mark silence and bans:** Music generators add vocals and fill bars by default—mark sparse parts (`"just felt piano and bass"`, `vocals = ["none"]`) and put bans in `never`. Put section order (`intro -> build -> turn -> outro`), singer delivery (`"female alto, clean"`) and foley steps (`"gravel steps, then latch"`) in `words.md`, never hit counts.
- **Music structure and cuts:** Give music an `arc` across sections—sparse verses, full choruses, a contrasting bridge at the turn (key lift, half-time or drop), and the largest final chorus—bridging joins with fills, risers or beat pauses unless a jump is deliberate (`one-shot`). Flat energy tires; break it for hypnotic beds (`arc = "steady"`). Set `arc = "adaptive"` when live stems rise with intensity and stingers track the key (`santa-boss-fights`; omit for linear tracks). Music-video starting points (`one-shot`): straight-in or `1–2 bar` intro (break for slow openers); `clean-stop` or `ring-out` endings (`fade-out` leaves cuts unlanded; break for trail-offs); tempos `60–80` (ballad), `90–115` (mid-pop), `115–135` (upbeat), `120–130` (dance) BPM (break for deliberate contrast, e.g. upbeat sound over a dark story, or other genres). Plan `4/8`-bar phrases, held swells for arcs, sudden drops for stillness, and instrumental breaks for big visuals (`music-to-picture.md`; break phrases for shocks). Describe crisp beats and standout accents—never hard-code timestamps, as live audio drifts from MIDI and lyrics (`claude-video-skills` `song-timing`).
- **Picture-coupled effects:** Name object, material and scale in `sources` (`"small desk stamper"`, not `"factory clank"`). Use `variation = "coupled"` when sound tracks speed or contacts: pair speed-shaped loops with contact hits fading to zero on stop (`de-kat-windmill`), keep falls `10–12 dB` under impact pre-landing (`most-satisfying-animation`), and keep still frames silent (break physics only for comedy or surreal contrast). Separate continuous beds from sharp hits so shared-bus gain curves or limiting do not dip ambience (`most-satisfying-animation`). Set world point sources `mono` + `dry` under shared reverb (`santa-boss-fights`), or `mono` spatialized emitters for roomed captures (`de-kat-windmill`), keeping `focused`/`wide` for diffuse beds.
- **Interface sounds:** Use `variation = "varied"` on frequent taps, `"stepped"` on ascending streaks, `"single"` on one-off outcomes (`santa-boss-fights`). Share one `key`, set `attack = "immediate"` with brief tails, dip UI cues briskly under speech and raise smoothly after, routing cues started mid-speech on an already-ducked path. Leave pointer hovers and idle states silent to avoid clutter; break for keyboard/controller focus without a cursor (`santa-boss-fights`).
- **Examples:** Pin swing, timbre and bite with 1–10 s clips in `examples/` (`shows` lists proven fields; `like = false` marks counter-examples; `note` says what to hear and ignore).
- **Typical mistakes and catches:** *Flat song, unbridged join or dead fade* -> check `arc`, transitions in `words.md`, `release`. *Wrong scale, rolled-off highs (`> 6–8 kHz`), still-frame foley or early hits* (`0.5 s` early in `most-satisfying-animation`; time swings to blow, not wind-up in `santa-boss-fights`) -> check `sources`, high-band energy and contact alignment. *Bed-ducking hole* (`30–40 dB` drop above `2 kHz` in `most-satisfying-animation`) -> check bed levels across hits. *Identical repeated taps or lost bass* -> check `variation`, `key` and `> 200 Hz` harmonics.

## 4. Sublevels and shared entries

- **Sublevels** (`entries/<name>/<sublevel>/`) keep `identity = true` fields and override shifts: e.g. `bed/under-speech` (`density = "sparse"`, lower `loudness`, `vocals = ["none"]`) or `logo/short` (shorter `duration`, `release = "clean-stop"`).
- **Shared entries** (`shared/<name>/`) replace set fields, so **leave all `identity = true` fields unset**. Put reusable modifiers (`+ under-speech`, `+ quiet`, `+ urgent`, `+ outdoor`, `+ mono-dry`) in non-identity fields plus `words.md`.

## 5. Mixing

Mixing entries (`from`) makes a new sound in `cdse`. **Can lie in between:** `duration`, `tempo`, `loudness`, `dynamics`, `density`, `stereo-width`, `distance`, `origin` (`hybrid`); separate `sources`, `timbre` and `register` by band and blend `genre` intentionally. **Must come whole from one:** `kind`, `era`, `vocals`, `meter`, `key`, `groove`, `arc`, `variation`, `space`, `attack`, `release`, `contour`. **Traps:** `500–2,000 Hz` masking, dry hits over a wet tail, dulled transients. Re-rank `character`, take the union of `never`, write a **new `signature`**. *"Warmer"* shifts `timbre` to `warm`/`soft`, `register` to `low`/`mid`, `space` to `intimate`, `origin`/`era` to `acoustic`/analog; *"brighter"* shifts to `bright`/`hard`, adds `high`, tightens `space`/`release`.

## 6. Together with others

| Neighbour | Appears with `cdsz` in | Must agree | May contrast on purpose |
|---|---|---|---|
| `cdsv` (voices) | audio generators, film generators, keynote generators | `bed` leaves `500–2,000 Hz` open (`density = "sparse"`, `vocals = ["none"]`, lower `loudness`, `dynamics = "controlled"`); `space`, `distance` describe voice room | temperature or `space` (`dry` voice, `intimate` bed) |
| `cdsm` (motion) | film generators, longform generators, keynote generators | `tempo`/`meter`/`groove`/`arc` with `cut-rhythm`, `audio-sync`; `attack`/`release` and `variation = "coupled"` with visual contact and speed | dry click on a fast light UI glide |
| `cdsk` (keynotes) | keynote generators, the studio | `duration`, `kind = "stinger"`/`attack`/`release` with `turn-style`; `loudness`/`dynamics` with `intensity`; `space` with `speaker-place`/`framing` | dry `stinger` interrupting a warm talk |
| `cdsb` (brand) | audio generators, film generators, keynote generators, longform generators, sound generators | `character` and `never` with brand `character` and `never` | playful `ui` cues in a serious brand |
| `cdsu` (ui) | UI cues (demo generators, `cdsu`) | short `duration`, `immediate` `attack`, `variation`, shared `key`, tails clear of speech | `wood`/`paper` clicks in a minimal UI |
| `cdst` & `cdss` | audio generators, film generators, keynote generators, longform generators | `arc` turn, `contour`, `release`, `character` with story turns; `vocals = ["none"]` unless lyrics live in `cdst` | dry cue under intense dialogue |

## 7. Sample entry (invented, for illustration only)

Never create folders under `entries/` or `shared/`. Invented example `sample`:

```toml
# entries/sample/entry.toml (invented)
contract = 1
about = "Warm felt-piano and brushed-percussion bed for product explainers."
state = "draft"

[fields]
character = ["warm", "unhurried", "tactile"]
signature = "Muted felt-piano four-bar motif leaving the 500–2,000 Hz speech band open."
never = ["corporate ukulele", "bright plastic clicks", "vocals"]
kind = "bed"
genre = ["minimal-instrumental", "ambient"]
sources = ["felt piano", "plucked synth", "electric bass", "brushed drums"]
origin = "hybrid"
era = "modern"
timbre = ["warm", "soft"]
duration = [30, 60]
attack = "immediate"
release = "clean-stop"
density = "sparse"
register = ["low", "high"]
tempo = 96
meter = "4/4"
groove = ["straight"]
key = "D major"
vocals = ["none"]
arc = "steady"
space = "intimate"
stereo-width = "wide"
distance = "mid"
loudness = -22
dynamics = "controlled"
```

```toml
# entries/sample/examples/felt-motif/example.toml (invented)
contract = 1
shows = ["timbre", "density", "space"]
like = true
note = "Listen to the muted felt-piano warmth and room size. Ignore the chord progression."
```

## 8. This form follows ...

Adopts **EBU R 128 / Tech 3341 / Tech 3342 / ITU-R BS.1770**, **UCS**, **Google AudioSet**, **W3C MusicXML 4.0**, **Schema.org**, **W3C Web Audio API 1.1**, **AudioCommons**, **MTG-Jamendo / Song Describer / MusicBench / MusicCaps**, **Lyria / ElevenLabs / Stable Audio 3**, and **One Shot**; craft notes credit **Imaginative Prompting** ([One Shot](https://github.com/Imaginative-Prompting/one-shot), `claude-video-skills`, [Santa Boss Fights](https://github.com/Imaginative-Prompting/santa-boss-fights), [most-satisfying-animation](https://github.com/Imaginative-Prompting/most-satisfying-animation) CC BY 4.0, [De Kat windmill](https://github.com/Imaginative-Prompting/de-kat-windmill) CC BY 4.0).

**Where it departs and why:** unifies music, effects and voice room acoustics; keeps five AudioCommons terms (`warm`, `bright`, `hard`, `rough`, `deep`), moves `reverberation` to `space`, drops `sharpness`/`booming`, adds `dark`, `soft`, `smooth`; uses `release = "loop"`, pitch `contour`, `variation`, `arc`; leaves singer delivery and sequences in `sources`/`words.md`, model syntax in model profiles, artist names banned, codec/peak checks in quality tools, UCS CatID codes out, rights per order.
