# Daily supersets

Short strength sessions you can repeat almost every day. Days alternate between push and pull. Each block is a superset of a main movement with a partner from another muscle group, and mobility fills the rests. The structure is a default, not a rule: variety and today's recovery decide the details.

Suits people who like training most days, prefer moderate sessions to long ones, and want steady progress without a rigid program.

## Week
- Alternate push and pull days. When yesterday was pull, today defaults to push, and the other way round.
- Break the alternation when recovery, soreness or the athlete's wishes call for it: a mobility-only day, an extra core day, or rest.
- Aim for `training.sessions_per_week` from preferences; most weeks have one or two lighter or rest days.
- Avoid loading the same muscle group hard on consecutive days.

## Session
- Fit inside `training.session_minutes` including warm-up. Two to four superset blocks is typical.
- A block pairs one main exercise with a partner, 2–3 rounds, 30–60 seconds rest between exercises. Use longer rests for heavy strength work.
- Pull days pair pulling (`pull`) with posterior chain (`posterior-chain`) or leg work that also works the back hard (`legs-back-intensive`): for example cable row with Roman chair back extensions, inverted rows with Romanian deadlifts, pull-ups with back squats.
- Push days pair pushing (`push`) with core (`core`) or leg work that leaves the back mostly idle (`legs-back-light`): for example bench press with hollow body holds, push-ups with reverse crunches, overhead press with leg presses or walking lunges.
- Leg exercises go by how hard they work the back, not by which leg muscles they train. A bar on the shoulders, a front rack or a goblet hold makes the back work hard, so those belong with pulling. Machines, lunges, split squats, step-ups, and calf and tibialis work barely involve the back, so they fit push days. When an exercise is unclear, ask the athlete and tag it their way.
- Fit `mobility` drills into rests or finish with them, especially for areas the athlete reports as stiff.

## Effort and progression
The workload must leave the athlete able to train again tomorrow.
- Stop most sets with 1–3 reps in reserve; going to failure is the exception.
- Keep volume moderate: if yesterday's soreness is still there, cut today's rounds or loads rather than adding work elsewhere to make up for it.
- Progress one thing at a time: reps within the target range, then load, then range of motion or a harder variation.

## Adjusting to recovery
- Poor sleep or low refreshment: keep the day type, drop to 2 rounds, lighter loads, more mobility.
- Sore posterior chain or lower back: a push day with core or back-light leg work is fine; postpone hinges and back-intensive squats.
- Joint irritation: substitute a variation that doesn't provoke it, or move that day's emphasis to mobility.

## Logging
One set per exercise per round, with `block` and `round`. Holds use `duration_seconds`. Record reps in reserve when reported.

## Categories used
`push`, `pull`, `posterior-chain`, `legs-back-intensive`, `legs-back-light`, `core`, `mobility`. Tag leg exercises with `legs` as well so other styles can use them.
