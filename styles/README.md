# Training styles

A style decides how training is organized: the shape of the week, what a session looks like, which exercise categories go together, how hard to push and how to progress. `SKILL.md` rules always apply on top of it; safety, recovery checks and logging rules are never relaxed by a style.

| Style | In short |
|---|---|
| [daily-supersets](daily-supersets.md) | Short strength sessions most days, alternating push and pull, supersets with core, posterior chain and mobility. The default. |
| [hiit](hiit.md) | Short high-intensity interval circuits, at most three a week, with easy days between. |
| [indoor-cycling](indoor-cycling.md) | Classes or self-guided rides with rotating ride types, plus short off-bike strength work. |

Choose one with `training.style` in `configuration/preferences.json`.

## Writing your own
Copy the closest style to `fitness/coach/styles/<name>.md` in your own data and set `training.style` to `<name>`; a style in your data takes precedence over one with the same name here. Keep the same sections so any agent can follow it:

- **Week:** day types, how they rotate, how many hard days.
- **Session:** structure, how long, how blocks are built and which categories pair.
- **Effort and progression:** target effort and what to increase first.
- **Adjusting to recovery:** what changes when the check-in is poor.
- **Logging:** which set fields matter for this style.
- **Categories used:** the categories your exercise pool must cover.

Write rules as defaults with reasons, not fixed programs, so the coach can adapt to the day. Programs published by others belong in your private data unless their license allows redistribution.
