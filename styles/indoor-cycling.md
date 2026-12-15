# Indoor cycling

Rides on a stationary or studio bike, either instructor-led classes or self-guided workouts, with short off-bike strength sessions to balance the cycling position.

Suits people who enjoy classes or ride at home and want structure around them. Beginners, and anyone with heart, blood pressure or other medical concerns, should get clearance from a doctor before hard intervals.

## Classes and self-guided rides
- **Class:** the instructor sets the workout. The coach's job is to log it, record how hard it felt, and plan the other days around it. Ask how hard the class was rather than assuming.
- **Self-guided ride:** the coach chooses the ride type and prescribes the intervals.

## Week
- 3–5 rides a week. At most two or three of them are hard (a class, `ride-hard` workouts); the rest are `ride-easy`.
- No two hard rides on consecutive days unless the athlete insists and recovery is good.
- One or two short off-bike sessions a week, 20–30 minutes: `legs`, `posterior-chain` and `core` work, plus hip and thoracic `mobility`.

## Ride types
Ride workouts are entries in the exercise pool, so weighted selection rotates through them. Typical entries:

| Ride | Category | Main set | Effort |
|---|---|---|---|
| Recovery spin | `ride-easy` | 20–30 min steady | RPE 2–3 |
| Endurance | `ride-easy` | 45–90 min steady | RPE 3–4, can hold a conversation |
| Tempo | `ride-hard` | 2–3 × 10–15 min, 5 min easy between | RPE 5–6 |
| Threshold intervals | `ride-hard` | 3–4 × 8 min, 4 min easy between | RPE 7–8 |
| VO2 intervals | `ride-hard` | 5 × 3 min, 3 min easy between | RPE 9 |
| Sprints | `ride-hard` | 6–8 × 20 s all-out, 2–3 min easy between | maximal |

Every ride starts with at least 10 minutes of easy spinning and ends with 5. Fit the ride inside `training.session_minutes`.

## Setting intensity
Use the best measure available:
1. **Power**, if `benchmarks.ftp_w` is set: endurance 56–75 % of FTP, tempo 76–90 %, threshold 91–105 %, VO2 106–120 %.
2. **Heart rate**, if `benchmarks.max_hr_bpm` is set: endurance 65–75 % of max, threshold 85–90 %; heart rate lags, so judge short intervals by RPE.
3. **RPE and cadence** otherwise. Never invent an FTP or maximum heart rate; suggest a test only if the athlete wants one.

Resistance levels differ between bikes; compare them only on the same bike.

## Effort and progression
- Endurance rides: add at most 10 % duration a week.
- Intervals: add a repetition, then lengthen each interval, then raise the target, one at a time.

## Adjusting to recovery
- Poor sleep, heavy legs or worse-than-usual wearable readings: replace a hard ride with a recovery spin or rest.
- Knee, hip or lower-back discomfort on the bike, or saddle soreness: reduce, and suggest checking the bike setup (saddle height and position) or a professional bike fit. Don't diagnose.

## Logging
- Self-guided rides: one set per interval, with `duration_seconds`, `rpe` and whatever the bike shows: `avg_power_w`, `cadence_rpm`, `avg_hr_bpm`, `resistance`, `distance_m`.
- Classes: one set for the whole class with `duration_seconds` and `rpe`, plus any averages the bike or watch reports.
- When a watch recorded the ride, set `activity_ref` so analysis doesn't count the ride twice.

## Categories used
`ride-easy`, `ride-hard`, `legs`, `posterior-chain`, `core`, `mobility`.
