# Open Fitness Coach

An AI fitness coach that adapts to you as you train, balances long-term progress with variety, and keeps your training data open for any tool you want to use or build.

- **Personalized daily training, adapted in real time.** Get customized training blocks based on your goals, recovery and recent workouts. Report sets as you complete them, and the coach adjusts subsequent blocks to your performance, fatigue or pain.
- **Progress without neglect.** Balance strength and skill goals, mobility, favorite exercises and undertrained movements through weighted exercise selection that accounts for personal priorities and time since last performed.
- **Your data, your tools.** Training logs, exercise history and goals live in simple, documented JSON files, making it straightforward to extend: build your own dashboard, explore specific insights, or switch AI assistant without losing your history.
- **Seamless wearable integration.** Combine sleep, recovery and activity data from [Garmin Export](https://github.com/tsubery/garmin-export) with your training history. Use a different wearable? Ask your AI agent to build an exporter that produces simple JSON files, and start incorporating your data into your daily coaching automatically.

## Quick start
Install this directory as an Agent Skill using your client's documented installation procedure, or provide SKILL.md and its references to an agent with file access. Copy `examples/fitness` into a private data directory, remove the synthetic records and configure your own preferences, exercise pool and goals. Tell the agent where the private root is; the timezone lives in `configuration/preferences.json`. Python 3.10+ is optional for the selection helper; install `jsonschema` for schema validation.

```sh
python scripts/select_exercises.py examples/fitness/coach --date 2026-01-05 --category pull --count 2 --location home --seed 42
python -m pip install jsonschema
python -m unittest discover -s tests -v
```

Local files are the default. Wearables are optional; see [integration](references/integration.md). The examples are for illustration purposes only.

### Homefolder
[Homefolder](https://homefolder.ai/) serves the same files over MCP, so you can log sets from a phone chat app mid-workout.

1. **[Approve a token for the coach](https://homefolder.ai/dashboard/permissions/request?request=template.eyJuYW1lIjoiT3BlbiBGaXRuZXNzIENvYWNoIiwiZ3JhbnRzIjpbeyJ0b3BpYyI6ImZpdG5lc3MiLCJzY29wZSI6InN1YnRyZWUiLCJvcGVyYXRpb25zIjpbImxpc3QiLCJkZXNjcmliZSIsInJlYWQiXX0seyJ0b3BpYyI6ImZpdG5lc3MvY29hY2giLCJzY29wZSI6InN1YnRyZWUiLCJvcGVyYXRpb25zIjpbImxpc3QiLCJkZXNjcmliZSIsInJlYWQiLCJjcmVhdGUiLCJ1cGRhdGUiLCJkZWxldGUiLCJtYW5hZ2VfdG9waWMiXX1dfQ)** on Homefolder. It shows the token once.
2. Add your tenant's MCP endpoint (e.g. `https://you.homefolder.ai/mcp`) to your assistant with the token. In Claude Code:
   ```sh
   claude mcp add --transport http homefolder https://you.homefolder.ai/mcp --header "Authorization: Bearer $HOMEFOLDER_TOKEN"
   ```
3. Tell the coach to use Homefolder for storage.

The link asks for read access to everything under `fitness`, so the coach can use data from [garmin-export](https://github.com/tsubery/garmin-export) or any other exporter, and full access to `fitness/coach`, where it keeps its own records. Wearable exporters keep their own tokens, which can't read your workouts. To keep fitness data under another parent topic, generate a link that matches:

```sh
python scripts/homefolder_link.py --prefix health
```

## Design and interoperability

The coaching skill is independent of storage. Local files work out of the box; [Homefolder](https://homefolder.ai/) is an optional remote backend.

Versioned schemas, normalized units, verified writes and explicit corrections make records reusable and reliable. Wearable observations remain separate from coaching records, so independent tools can combine them without coupling their implementations. See [design notes](references/design.md), [wearable integration](references/integration.md) and [agent evaluation cases](references/evaluations.md).

