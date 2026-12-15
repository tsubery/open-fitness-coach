# Exercise catalog

Exercise pool entries may link to [free-exercise-db](https://github.com/yuhonas/free-exercise-db) (public domain data) for instructions and muscles:

```json
"ref": {"source": "free-exercise-db", "id": "Romanian_Deadlift"}
```

This repository does not copy the catalog. Links are checked against commit `1970b4a8326c2e2f65d289aca7f9b7420fddf48e`; fetch from that commit, not `main`, because upstream IDs are folder names and a rename would break links.

- One entry: `https://raw.githubusercontent.com/yuhonas/free-exercise-db/1970b4a8326c2e2f65d289aca7f9b7420fddf48e/exercises/<id>.json`
- Whole catalog, about 1 MB, for searching: `https://raw.githubusercontent.com/yuhonas/free-exercise-db/1970b4a8326c2e2f65d289aca7f9b7420fddf48e/dist/exercises.json`

Do not use the upstream images; their license is unclear.

## Caching
During setup, and whenever an exercise with a `ref` is added to the pool, fetch its entry and save it to `fitness/coach/catalog-cache/free-exercise-db/<id>.json`:

```json
{"source": "free-exercise-db", "commit": "<sha>", "fetched": "<date>", "entry": { ...upstream JSON unchanged... }}
```

Coaching reads the cache only, so it works without network access. The cache is derived data: it can be deleted and rebuilt, and it is never edited by hand. If a fetch fails, coach from the exercise's own name, `cues` and `muscles`, and retry later.

## Finding new exercises
Searching the whole catalog needs code execution or a filesystem; without either, look up single entries by ID. Upstream `equipment` values are coarse (`other`, `body only`), so set the pool entry's own `equipment` tags from what the exercise really needs. Map upstream `force` (`push`, `pull`, `static`) to categories as a starting point only; the training style decides what belongs together. A new exercise joins the pool only with the athlete's approval.

Exercises missing from the catalog, such as hollow body holds and many mobility drills, get a pool entry without `ref` and with `muscles` and `cues` filled in.
