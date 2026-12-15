# Wearable interoperability

Current supported producer: https://github.com/tsubery/garmin-export .

## Contract
Keep the source export unchanged. Read date (local waking day for sleep), sleep score, duration, resting heart rate, HRV, body battery, activities and other available metrics. Map explicit upstream fields and units to a small normalized observation document (schema in assets/schemas/wearable-summary.schema.json). Record source name, source reference and original observation date; preserve missing values. Never infer HRV units or sleep dates. Use read-only access to source files. `examples/fitness/daily-summaries/2026-01-05.json` demonstrates the normalized contract, NOT verified garmin-export output. An agent can inspect actual export and implement the mapping; no automatic mapping is claimed.

Join daily logs and normalized observations by local date; compare user-reported sleep score with wearable score rather than silently overwriting it. If wearable data arrives late, update only the projection. Distinguish activity IDs from coached session IDs; a session's `activity_ref` links it to the wearable activity so a workout recorded in both systems is counted once. Avoid sending full health records to third parties without permission.

