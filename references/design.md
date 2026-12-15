# Data model

## Layout
One athlete's private root:

```
fitness/
  coach/
    configuration/preferences.json        timezone, units, default location, training style
    configuration/selection-policy.json   weighted selection parameters
    styles/<name>.md                      optional personal training styles, see styles/README.md
    locations/<id>.json                   places to train and their equipment
    exercise-pool/<id>.json               exercises the coach may choose from
    catalog-cache/free-exercise-db/<id>.json   fetched catalog entries, see exercise-catalog.md
    goals/<id>.json                       each goal records its year
    daily-logs/YYYY-MM-DD.json            check-in and sessions for one local date
  daily-summaries/YYYY-MM-DD.json         written by a wearable exporter, read-only to the coach
```

Each directory has a fixed name and maps to a Homefolder folder, so a producer can be granted access to its own folders only and grants never need renewing as data accumulates. Schemas are in `assets/schemas`; every document carries `schema_version`. Extra fields are allowed for extensions, and missing values are unknown, never zero.

## IDs and history
IDs are lowercase kebab-case and never change; renaming an exercise changes `name` only. Each logged set copies the exercise name so old logs stay readable after a rename. When an exercise was last performed is derived from logged sets, not stored on the exercise.

## Locations and equipment
A location lists equipment tags and, optionally, the loads physically available, keyed by tag and in the unit printed on the equipment: hotel dumbbells in 5 lb steps stay in lb so the coach prescribes a weight that is on the rack. Logged loads use the athlete's `load_unit` preference. Disable a location (`"enabled": false`) rather than deleting it, because old sessions refer to it by `location_id`.

An exercise lists the equipment it needs. Every item is required, and a nested list is satisfied by any one of its tags:

```json
"equipment": ["bench", ["dumbbells", "kettlebells"]]
```

Tags are free-form, so users can add their own machines. Prefer these so pools and locations written by different people match: `barbell`, `plates`, `ez-bar`, `trap-bar`, `dumbbells`, `kettlebells`, `bench`, `squat-rack`, `smith-machine`, `cable`, `lat-pulldown`, `leg-press`, `pull-up-bar`, `dip-station`, `rings`, `suspension-trainer`, `roman-chair`, `glute-ham-developer`, `bands`, `mat`, `foam-roller`, `box`, `medicine-ball`, `stability-ball`, `jump-rope`, `battle-ropes`, `treadmill`, `bike`, `air-bike`, `rower`, `ski-erg`.

Pool entries are anything the coach selects with weighted recency, not only single exercises: indoor-cycling ride workouts such as threshold intervals are pool entries too.

## Sessions, blocks and sets
A session's `blocks` hold the plan: which exercises are paired, rounds, rest and per-exercise targets. `sets` hold only what the athlete reported completing, each with a stable ID and a `block`/`round` reference back to the plan. Comparing the two drives progression and shows where a session was cut short. A set whose exercise couldn't be identified omits `exercise_id` and describes itself in `name` and `notes`; it counts as training but not toward any exercise's selection history. `record_type` marks reports that aren't ordinary sets: `activity-report` for a whole activity such as a class, `partial-report` when key details are unknown.

`load` is external load, never body mass, in the set's own `load_unit`; the unit is stored per set so changing the preference later does not reinterpret history, and analysis converts as needed. `load_basis` says what it measures: `total-external`, `per-hand`, `bodyweight` (no external load), `assistance` (band or machine assistance, as a positive number) or `unspecified`. For unilateral work record `reps_basis: "per-side"`.

Intervals and rides use `duration_seconds`, `rpe` and whatever the equipment measures: `distance_m`, `avg_hr_bpm`, `max_hr_bpm`, `avg_power_w`, `cadence_rpm`, `resistance`. When a wearable recorded the same workout, the session's `activity_ref` names that activity so analysis counts it once.

## Selection
Weight = priority × multiplier^(days since last performed ÷ 7). The weight is unbounded by design so neglected movements resurface; filter by recovery, location and goals first. It is a selection mechanism, not a validated prescription algorithm, and recovery and goals always override it.
