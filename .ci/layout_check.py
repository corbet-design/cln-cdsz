"""Standalone Python check mirroring `cds check` against cds/docs/LAYOUT.md for environments without the Rust binary."""
import pathlib, re, sys, tomllib

ROOT = pathlib.Path(__file__).resolve().parent.parent
NAME = re.compile(r"[a-z0-9]+(-[a-z0-9]+)*")
TYPES = {"number", "range", "choice", "choices", "text", "list", "colour", "ref"}
faults = []


def load(path, allowed):
    where = path.relative_to(ROOT)
    try:
        data = tomllib.loads(path.read_text(encoding="utf-8"))
    except (OSError, ValueError) as error:
        faults.append(f"{where}: {error}")
        return {}
    if data.get("contract") != 1:
        faults.append(f"{where}: contract is not 1")
    faults.extend(f"{where}: unknown key {key}" for key in data.keys() - allowed)
    return data


def fields_of(form, key, groups, sources):
    known = {}
    for field in form.get(key, []):
        name = field.get("id", "")
        if not NAME.fullmatch(name) or name in known:
            faults.append(f"form.toml: {key} {name!r}: no plain name, or twice")
        known[name] = field
        if not field.get("about"):
            faults.append(f"form.toml: {name}: no about")
        if field.get("type") not in TYPES:
            faults.append(f"form.toml: {name}: type {field.get('type')!r}")
        if field.get("type") in ("choice", "choices") and not field.get("values"):
            faults.append(f"form.toml: {name}: a choice without values")
        if field.get("type") == "ref" and not field.get("category"):
            faults.append(f"form.toml: {name}: ref without category")
        if field.get("check") not in ("code", "model", "person"):
            faults.append(f"form.toml: {name}: check is not code, model or person")
        if field.get("group") not in groups:
            faults.append(f"form.toml: {name}: unknown group {field.get('group')!r}")
        for source in field.get("source", []):
            if source not in sources:
                faults.append(f"form.toml: {name}: unknown source {source!r}")
    return known


def values(where, given, known):
    for name, value in given.items():
        field = known.get(name)
        if field is None:
            faults.append(f"{where}: {name} is not in form.toml")
        elif field["type"] in ("choice", "choices") and not field.get("open"):
            listed = {v["id"] for v in field.get("values", [])}
            for one in value if isinstance(value, list) else [value]:
                if one not in listed:
                    faults.append(f"{where}: {name}: {one!r} is not a listed value")


def entry(folder, known, part_known):
    where = folder.relative_to(ROOT)
    if not NAME.fullmatch(folder.name):
        faults.append(f"{where}: not a plain name")
    if not (folder / "entry.toml").is_file():
        faults.append(f"{where}: no entry.toml")
        return
    data = load(folder / "entry.toml", {"contract", "about", "state", "clear", "from", "fields", "part"})
    if not data.get("about"):
        faults.append(f"{where}: no about")
    if data.get("state", "draft") not in ("draft", "agreed"):
        faults.append(f"{where}: state is not draft or agreed")
    values(where, data.get("fields", {}), known)
    faults.extend(f"{where}: clear: {name} is not in form.toml" for name in data.get("clear", []) if name not in known)
    for part in data.get("part", []):
        values(f"{where} part {part.get('id')}", part.get("fields", {}), part_known)
    for child in sorted(p for p in folder.iterdir() if p.is_dir()):
        if child.name != "examples":
            entry(child, known, part_known)
            continue
        for example in sorted(p for p in child.iterdir() if p.is_dir()):
            spot = example.relative_to(ROOT)
            if not (example / "example.toml").is_file():
                faults.append(f"{spot}: no example.toml")
                continue
            shown = load(example / "example.toml", {"contract", "shows", "like", "note"})
            if not shown.get("note"):
                faults.append(f"{spot}: no note")
            faults.extend(f"{spot}: shows: {n} is not in form.toml" for n in shown.get("shows", []) if n not in known and n not in part_known)


form = load(ROOT / "form.toml", {"contract", "category", "shape", "about", "group", "field", "part_field", "source"})
if form.get("shape") not in ("fields", "parts"):
    faults.append("form.toml: shape is not fields or parts")
if form.get("part_field") and form.get("shape") != "parts":
    faults.append("form.toml: part_field needs shape = \"parts\"")
groups = {g.get("id") for g in form.get("group", [])}
sources = {s.get("id") for s in form.get("source", [])}
faults.extend(f"form.toml: source {s.get('id')}: no title or url" for s in form.get("source", []) if not (s.get("title") and s.get("url")))
known = fields_of(form, "field", groups, sources)
part_known = fields_of(form, "part_field", groups, sources)
faults.extend(f"form.toml: the group essence has no field {n}" for n in ("character", "signature", "never") if known.get(n, {}).get("group") != "essence")
for name in ("README.md", "guide.md"):
    if not (ROOT / name).is_file():
        faults.append(f"{name} is missing")
for top in ("entries", "shared"):
    if (ROOT / top).is_dir():
        for folder in sorted(p for p in (ROOT / top).iterdir() if p.is_dir()):
            entry(folder, known, part_known)
    else:
        faults.append(f"{top}/ is missing")
print("\n".join(faults) if faults else f"layout holds: {len(known) + len(part_known)} fields, {len(sources)} sources")
sys.exit(1 if faults else 0)
