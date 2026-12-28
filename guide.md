# How to describe sounds

## 1. What this category decides, and its border

`cdsz` describes everything heard that is not a speaking voice: music (including sung or wordless vocal layers), beds under speech, stingers, sonic logos, sound effects, UI sounds, ambience and the **room acoustics around voices** (`space` and `distance`).

- **Speaking voices** and voice identity belong to `cdsv`; **lyrics and spoken words** belong to `cdst` (tone) and `cdss` (stories).
- **When a sound hits on screen or stage** belongs to `cdsm` (motion) and `cdsk` (keynotes).
- **Which engine, synth, sample or model** makes the sound is the generator's answer, never a field here.
- **Technical soundness** (WAV format, 48 kHz / 24-bit, no clipping, silence trim) and **rights** belong to technical quality checks and the order.

## 2. Where to start

Fill in `essence` first (`character`, `signature`, `never`), then start with five core fields: `kind`, `sources`, `timbre`, `space` and `duration` (adding `genre` and `tempo` for music). Perception research (`PMC5405345`, `Timbre`) shows listeners recognise a piece or instrument in tenths of a second by **coarse spectral shape and spectrotemporal bite** (`timbre` + `sources`), even when pitch, loudness and length match. Room-acoustics-only entries paired with a speaking voice in `cdsv` omit `sound` and `music` and set only `acoustics` (`space`, `distance`); non-musical effects omit `genre` and `music`, sounds under `0.4 s` omit `loudness` (400 ms BS.1770 gating blocks), and single-transient hits omit `dynamics` (EBU R 128 LRA applies at `>= 1 min`).

## 3. How to describe one well

- **Fill the main levers when you care:** Name `genre`, mood (`character`), `sources` and `tempo` whenever you do not want the generator to pick its default (adding `era` and `space` when recording aesthetic or room matters).
- **Describe rather than name an artist or a song:** genre, era, instrument interaction and room acoustics say what is meant, and several music models refuse or ignore names. An entry that is meant to emulate a real artist follows the rule in `cds/docs/CONCEPT.md`.
- **Mark silence and exclusions explicitly:** Both Lyria and ElevenLabs Music add vocals or fill empty bars by default, so mark sparse openings and instrumental tracks explicitly (`"just felt piano and bass"`, `vocals = ["none"]`), and keep hard bans in `never` so model profiles translate them into each model's supported exclusion form.
- **Use `words.md` for progression, voice texture and SFX sequences:** Put time-ordered arrangement (`intro -> build -> drop -> outro`), instrument interaction, singer range/delivery (`"female alto, whispered"` when `vocals` is not `["none"]`), and multi-step SFX actions (`"footsteps on gravel, then a metallic door opens"` or specific shapes like `whoosh` / `braam`) in `words.md` rather than overloading fields or asking for exact repetition counts (`"hit 4 times"`).
- **Concise and coherent beats long:** Avoid packing conflicting genres or moods into one entry; use a short 1–10 s audio clip in `examples/` to pin down swing, timbre and attack bite (`shows` lists proven fields; `like = false` marks counter-examples; `note` says what to listen for and what to ignore).

## 4. Sublevels and shared entries

- **Sublevels** (`entries/<name>/<sublevel>/`) keep `identity = true` fields (`essence`, `sound`, `groove`) and override only context shifts: e.g. `bed/under-speech` (`density = "sparse"`, lower `loudness`, `vocals = ["none"]`) or `logo/short` (shorter `duration`, `release = "clean-stop"`).
- **Shared entries** (`shared/<name>/`) replace any field they set rather than merging lists, so **leave all `identity = true` fields (including `character`, `signature`, `never`, `genre`, `era`, `timbre`, `groove`) unset** in shared entries. Express reusable modifiers (`+ urgent`, `+ outdoor`, `+ quiet`) via non-identity fields (`tempo`, `density`, `space`, `distance`, `loudness`, `dynamics`) plus `words.md` (which adds up).

## 5. Mixing

Mixing entries of `cdsz` ("like Ada and Berta, a bit like Claudia", or "Ada, but warmer") produces a new entry with `from`.

- **Can lie in between:** `duration`, `tempo`, `loudness`, `dynamics`, `density`, `stereo-width`, `distance`, and `origin` (`hybrid` blends `acoustic` and `electronic` parents). Assign `sources`, `timbre` and `register` to separate frequency bands so layers do not mask each other; blend `genre` intentionally (`folk + ambient`) rather than piling unrelated styles.
- **Must come whole from one:** `kind`, `era`, `vocals`, `meter`, `key`, `groove`, `space`, `attack`, `release`, and `contour`. Averaging `3/4` with `4/4`, `D major` with `F minor`, `straight` with `swung`, conflicting production eras, opposing `contour` shapes, or a `dry` room with a `vast` hall produces a broken hybrid.
- **What usually goes wrong:** (1) *frequency masking* from two midrange-heavy parents crowding `500–2,000 Hz`; (2) *room mismatch* from dry foreground hits pasted over a wet tail; (3) *timbral soup* from dulling every note transient until `signature` disappears.
- **`character` and `signature` of a mix:** Re-rank `character` adjectives for the blend, take the union of `never` bans, and write a **new `signature`** naming the mix's own hook or contrast.
- **How one adjective moves fields:** *"warmer"* shifts `timbre` toward `warm`/`soft` (dropping `bright`/`hard`), pulls `register` toward `low`/`mid`, nudges `space` toward `intimate`, and favours `acoustic`/`hybrid` or analog `era`; *"brighter"* shifts `timbre` toward `bright`/`hard`, adds `high` to `register`, and tightens `space`/`release`. Leave clip entry (`attack`) independent unless asked.

## 6. Together with others

| Neighbour | Appears with `cdsz` in | Must agree | May contrast on purpose |
|---|---|---|---|
| `cdsv` (voices) | audio, film, keynotes | `bed` leaves speech `mid` open (`density = "sparse"`, `vocals = ["none"]`, lower `loudness`, `dynamics = "controlled"`); `space` and `distance` describe the voice's room | `character` temperature (calm voice over tense sub pulse) or `space` (`dry` voice in an `intimate` bed) |
| `cdsm` (motion) | film, longform, keynotes | `duration`, `attack` (contact frame), `release`, `tempo`/`groove` with `audio-sync` and `cut-rhythm` | tactile weight (hard dry click on a light fast UI glide) |
| `cdsk` (keynotes) | keynotes, live capture | `duration`, `kind = "stinger"`/`attack`/`release` with `turn-style`, cue weight (`loudness`/`dynamics`) with `intensity`, and `space` (`hall` vs `intimate`/`dry`) with `speaker-place`/`framing` (`open-stage`/`stage-view` vs `on-camera`) | sharp dry `stinger` interrupting a warm talk to mark a turn |
| `cdsb` (brand) | audio, film, keynotes, longform, sound | `character` and `never` with brand `character` and `never` | playful `ui` micro-sounds within a serious product brand |
| `cdsu` (ui) | UI micro-sounds (paired in caller/style) | short `duration` and `immediate` `attack` with UI responsiveness (`cdsu` has no `sound` `ref` itself) | organic `wood`/`paper` tactile clicks against a minimal digital interface |
| `cdst` (tone) & `cdss` (stories) | audio, film, keynotes, longform | pitch `contour`, `release` and `character` at story turns; `vocals = ["none"]` unless lyrics come from `cdst` | understated dry cue against intense dialogue |

## 7. Sample entry (invented, for illustration only)

Never create folders under `entries/` or `shared/`. Invented example named `sample`:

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

This form adopts **EBU R 128 / Tech 3341 / Tech 3342 / ITU-R BS.1770** (`loudness` in LUFS, `dynamics` LRA rules), **UCS** and **Google AudioSet** (`kind`, `sources`, `vocals`, `space`), **W3C MusicXML 4.0** and **Schema.org** (`duration`, `tempo`, `meter`, `groove`, `key`), **W3C Web Audio API 1.1** (`space`, `stereo-width`, `distance`, `dynamics`), **AudioCommons** (`timbre`, `space`), and the shared vocabulary of **MTG-Jamendo / Song Describer / MusicBench / MusicCaps** and the **Lyria, ElevenLabs and Stable Audio 3** prompting guides (`genre`, `era`, `character`, `sources`, `tempo`, `key`, `vocals`, `space`).

**Where it departs and why:** combines music, sound effects and voice room acoustics into one shared form instead of splitting music and SFX schemas; keeps five of AudioCommons's eight terms (`warm`, `bright`, `hard`, `rough`, `deep`), moves `reverberation` to `space`, drops `sharpness` and `booming`, and adds `dark`, `soft`, `smooth`; uses `release = "loop"` for seamless loops and a pitch-only `contour` for short cues; leaves singer range/delivery and time-ordered sequences in `sources`/`words.md`, model syntax (`[Verse]`, `TrackType:`, `negative_prompt`) in model profiles, artist names banned, codec/sample-rate/dBTP checks in technical quality checks, full UCS CatID codes out, and rights metadata on each order.
