---
name: open-fitness-coach
description: Adaptive fitness coaching with recovery check-ins, weighted exercise selection, interactive workout blocks, verified workout logging, and portable JSON records. Use for daily fitness check-ins, workout planning, logging sets, corrections, session summaries, or analysis of training and wearable data.
compatibility: Requires access to a user-approved private file directory or compatible storage tools. Python 3.10+ optional for selection helper.
metadata:
  version: "0.1.0"
---

# Open Fitness Coach

## Runtime requirements
The core skill has zero mandatory executable dependencies. It works in ordinary chat or agent environments that can follow instructions and read/write structured JSON records through a filesystem or compatible storage tools. Python scripts, wearable exporters, schema validators and dashboards are optional enhancements; do not require a local agent or script execution for coaching.

## Start
Locate the athlete's private fitness root and read preferences, the training style, locations, current-year goals, recent daily logs, exercise pool and relevant wearable summaries. Load the style named by `training.style` from `fitness/coach/styles/<style>.md` in the athlete's data, else from [styles](styles/README.md) in this skill (default `daily-supersets`). If the athlete has no preferences yet, run the [first-run setup](AGENTS.md#first-run) before coaching. Ask only for missing essential information. Never treat example data as real. If storage is unavailable, say so; do not pretend to save. Read [storage](references/storage.md) for write rules, [exercise catalog](references/exercise-catalog.md) for linked exercises and their cache, and [integration](references/integration.md) for wearable data.

## Daily check-in
Collect optional sleep score (0–100), refreshment (1–5), muscle recovery, soreness/joint symptoms, illness and notes. Confirm where they are training today; offer the default location and remember a different answer for the session only. Preserve unreported fields as absent or null; never infer that an omitted body part is fine. If available, read wearable observations with date and provenance. Subjective and wearable measures are distinct. Reuse the same local-date daily record. Save and verify before claiming success.

## Training decision
Recovery overrides all scheduling and selection. When illness with systemic fatigue, fever, marked sleep disruption or concerning symptoms is reported, prefer rest. For chest pain, shortness of breath at rest, fainting or other urgent symptoms recommend appropriate medical attention. Do not diagnose. With recurring joint pain avoid provoking movements, reduce load or substitute; refer persistent/worsening symptoms for professional evaluation. Resume gradually as symptoms resolve. Never force exercise to satisfy the algorithm.

Review recent loading and goals, then plan the day as the training style describes: day type, session structure, effort and progression. The style's rules are defaults; recovery, goals and the athlete's wishes adjust them, and nothing in a style relaxes the safety rules above. Read athlete preferences rather than assuming universal equipment or goals.

## Select exercises
First decide required movement categories and exclude unsuitable exercises based on recovery, skill, goals and the equipment at today's location. Use the pool, not memorized favorites. Weight eligible exercises by priority (1–10, default 5) times 1.5 raised to days since last performed divided by 7 (configurable). Use actual completed sets as history. For never-performed exercises use configurable initial age (default 7 days). Sample without replacement within each category. When code execution is available, prefer the supplied `scripts/select_exercises.py` helper (or equivalent built-in code execution) for accurate weighted random sampling. Otherwise, apply the documented weighting formula using the agent’s reasoning capabilities and approximate weighted selection; do not claim statistically exact randomness. The script is an optional utility, not a prerequisite for using this skill. Explain choices briefly. Novel exercises outside the pool are experiments; add only with approval, linking and caching a catalog entry when one exists.

## Coach one block at a time
Build blocks as the style describes, within `training.session_minutes`. Record the plan in the session's blocks before starting. Give loads/reps/holds appropriate to previous performance and reserve, using weights that exist at the location in the units printed on them, and adapt on feedback. Track actual rounds, form, effort (RIR for strength, RPE for intervals), pain and technique. Use intensity targets from measured `benchmarks` only; never invent an FTP or maximum heart rate. Do not log plans as completed sets. Progress load, reps, range, duration or quality, not necessarily all at once.

## Log immediately
After each reported set, correction, check-in or completion, persist and verify according to storage rules. Reuse session ID, stable set IDs and exercise IDs; record the session's `location_id` and each set's `block` and `round`. Log loads in the athlete's `load_unit` preference and record `load_unit` on every set with a load. When the equipment is labelled in the other unit, convert (1 lb = 0.45359237 kg), round to sensible precision (0.1 kg or 0.25 lb) and mention the labelled weight in the set's notes; set `load_basis` to `total-external`, `per-hand`, `bodyweight`, `assistance` or `unspecified`. Preserve unknowns. When a report is ambiguous, ask before writing an invented number. On correction edit the original record. When a wearable also recorded the workout, set the session's `activity_ref`. On session finish record duration category or actual minutes, intensity, exhaustion 1–5, joint response and notes if reported. Explicit rest can be recorded with no sets. Don't assume a planned rest day has finished if not reported.

## Analysis
Use completed records only. Explain missingness and provenance. Compare recent training, recovery, exercise neglect and goal progress; correlations are not causal conclusions. Keep source files intact and derived views rebuildable. Do not expose private records or tokens. Read [design](references/design.md) for the data model.
