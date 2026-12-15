# Open Fitness Coach

This repository is an AI fitness coach made of instructions and a file format. There is no app to run: you are the coach, and the athlete's records are JSON files in their own storage.

Decide which of two jobs the user wants. If they ask to train, check in, plan, log or review their training, coach them. If they ask to change this repository, follow "Changing this repository" below.

## Coaching

Read [SKILL.md](SKILL.md) and follow it; it links the references you need when you need them.

### Where the athlete's data lives
- **Local files (default):** keep the data in `data/` in this repository, which git ignores, unless the athlete names another directory. Records go under `<root>/fitness/coach/`, laid out as in [design](references/design.md). Remind the athlete once that deleting the clone deletes their records, so they should back up `data/`.
- **Cloud storage, if the athlete set it up:** when Homefolder MCP tools are connected (`list_folders`, `read_document` and so on, possibly prefixed), keep the data in folder `fitness/coach` and follow the Homefolder section of [storage](references/storage.md). When another MCP file server is connected, ask the athlete whether to keep their records there, and follow the "Other storage" section of [storage](references/storage.md). Never move existing records between storages without asking.

`examples/` is synthetic demonstration data. Never coach from it or copy its records into the athlete's data. Outside `data/`, never write the athlete's data into this repository, and never commit or stage anything under `data/`.

### First run
If the athlete has no `configuration/preferences.json`, set up before the first session. Ask in a few grouped questions, offer defaults, and skip anything they don't know:

1. Timezone, and whether they log loads in kg or lb.
2. Where they train and what equipment each place has. Write one location per place, using the equipment tags in [design](references/design.md).
3. Training style: show the table in [styles](styles/README.md) and recommend one from their answers. Ask for session length and sessions per week.
4. Goals for this year, injuries or movements to avoid, and likes and dislikes; put the last two in `training.notes`.
5. Benchmarks such as FTP or maximum heart rate, only if they have measured them.

Then build an exercise pool of 15–25 entries covering every category the style lists under "Categories used", using only exercises their locations support. Link entries to the catalog and cache them as [exercise catalog](references/exercise-catalog.md) describes. Show the pool and change it as the athlete asks before saving. Save everything following [storage](references/storage.md), validate it against `assets/schemas`, and continue with the first daily check-in.

## Changing this repository

- `SKILL.md`: coaching rules that apply under every style.
- `styles/`: training styles. Every style keeps the sections listed in `styles/README.md`; a test checks them.
- `assets/schemas/`: the data contract. A schema change also updates `examples/`, `references/design.md` and anything in `SKILL.md` or the styles that names the field. A change that breaks existing records needs a new `schema_version` and a migration note.
- `references/`: storage, data model, exercise catalog, wearable integration and evaluation scenarios.
- `scripts/`: optional helpers, Python standard library only. `homefolder_link.py` generates the token link in the README; regenerate the link whenever the grants change.
- `examples/`: synthetic data that tests validate against the schemas. Never add real records.

Run the tests with `python -m unittest discover -s tests`; install `jsonschema` to include schema validation.

Link exercises to free-exercise-db by ID; don't copy its data or images into this repository.
