# cdsz: design, zound

**Everything heard that is not a speaking voice.**

| | |
|---|---|
| Family | design (`cds`, content design system): what is made to last and what generators draw from |
| Letter | `z`, zound (sound) |
| Belongs here | music (including sung or wordless vocal layers), speech beds, stingers, signature sounds, sound effects, UI sounds, ambience, and the room acoustics (`space`, `distance`) around speaking voices |
| Serves | audio (`cgsa`), sound effects (`cgsz`), film (`cgsf`), longform (`cgsl`), keynotes (`cgsk`, `cdsk`) and product sound |
| Does not belong here | speaking voices (`cdsv`); lyrics and spoken words (`cdst`, `cdss`); motion timing (`cdsm`); live staging (`cdsk`); synthesis or recording choices (`cgs*`) |

## Layout

| Path | Holds |
|---|---|
| [form.toml](form.toml) | what can be decided: every field, its meaning and its values |
| [guide.md](guide.md) | how to describe a sound well, and where the form comes from |
| [entries/](entries/) | one folder per entry (`entry.toml`, `words.md`, `examples/`); sub-folders are sublevels |
| [shared/](shared/) | descriptions that combine with any entry |

See `cds/docs/LAYOUT.md` for the fixed layout, `cds/docs/CONCEPT.md` for the idea, and `cds/docs/LOOP.md` for the feedback loop.

`cds check .` checks this repository; `cds` comes from <https://git.corbet.ch/corbet-design/cln-cds>.
