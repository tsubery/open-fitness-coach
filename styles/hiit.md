# HIIT

High-intensity interval training: short, hard work intervals separated by recovery, using bodyweight, light implements and cardio machines. Sessions are short and demanding, so recovery between them matters more than in strength-focused styles.

Suits people who want conditioning and time-efficient sessions. Beginners, and anyone with heart, blood pressure or other medical concerns, should get clearance from a doctor before training at high intensity.

## Week
- At most three hard interval sessions a week, never on consecutive days.
- Other days are rest, easy aerobic work (walk, easy ride, RPE 3–4), mobility, or optional short strength sessions.
- `training.sessions_per_week` counts all sessions, easy ones included.

## Session
Fit inside `training.session_minutes` (20–35 minutes is typical):
1. Warm-up, 5–8 minutes: easy cardio, then dynamic mobility and a few ramping efforts of the session's exercises.
2. Main set, 10–20 minutes, in one of these formats. Rotate formats across the week:
   - **Intervals:** fixed work and rest, such as 30 s on and 30 s off, or 40 s on and 20 s off, with 4–6 exercises repeated for 2–4 rounds.
   - **Every minute on the minute:** a set number of reps at the start of each minute and rest for the remainder.
   - **Short sprints:** 20 s near-maximal and 10 s rest, 8 rounds, on one low-skill exercise or a machine. Only for athletes with experience and good readiness.
3. Cool-down, 5 minutes: easy movement and stretching.

Build circuits so consecutive exercises load different areas: alternate `conditioning-lower`, `conditioning-upper` and `conditioning-full`, and use `cardio-machine` intervals when impact must be avoided. Add a `core` exercise when the circuit has room.

## Effort and progression
- Work intervals at RPE 8–9. When form degrades, lengthen the rest or end the set; quality matters more than finishing.
- Progress one variable at a time, at most weekly: work duration, then rounds, then shorter rest, then harder exercise variations.

## Adjusting to recovery
High intensity needs good readiness. Downgrade the day to easy aerobic work or mobility when:
- sleep was poor or refreshment low;
- the athlete reports lingering fatigue or heavy legs;
- wearable resting heart rate is clearly above, or HRV clearly below, the athlete's recent baseline.

For joint pain, replace jumps and impact with machine intervals (bike, rower) or low-impact variations.

## Logging
One set per exercise per round with `duration_seconds` or `reps`, and `rpe`. Machine intervals add `distance_m` and `avg_power_w` when the machine shows them. If a wearable recorded the session, set `activity_ref`.

## Categories used
`conditioning-lower`, `conditioning-upper`, `conditioning-full`, `cardio-machine`, `core`, `mobility`.
