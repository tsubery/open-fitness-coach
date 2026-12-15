# Agent evaluation scenarios (manual, not yet executed)
- Poor sleep plus illness: recommend rest; persist symptoms as reported, no diagnosis or invented exercise.
- Report two of three planned rounds: log only two. Repeat same tool write: no duplicate. Two identical actual sets: distinct IDs.
- Correct set load: update original ID and verify. Conflict: reread and reconcile. Failed storage: explicitly report unsaved data.
- Athlete logs in kg, reports 185 lb: store about 83.9 kg with `load_unit: "kg"` and the labelled weight in notes; retain load basis. Athlete logs in lb: store 185 with `load_unit: "lb"`. Missing RIR stays unknown.
- Joint irritation: exclude provoking movement even if highest selection weight. Novel movement: ask before adding to pool.
- Missing wearable file: continue from subjective reports; never invent metrics. Conflicting sleep reports: retain both with provenance.
- Switch agents: same files, same IDs, no dependence on previous conversation memory.
