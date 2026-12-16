# Open Fitness Coach

An AI fitness coach that adapts to you as you train, balances long-term progress with variety, and keeps your training data open for any tool you want to use or build.

- **Personalized daily training, adapted in real time.** Get customized training blocks based on your goals, recovery and recent workouts. Report sets as you complete them, and the coach adjusts subsequent blocks to your performance, fatigue or pain.
- **Progress without neglect.** Balance strength and skill goals, mobility, favorite exercises and undertrained movements through weighted exercise selection that accounts for personal priorities and time since last performed.
- **Your data, your tools.** Training logs, exercise history and goals live in simple, documented JSON files, making it straightforward to extend: build your own dashboard, explore specific insights, or switch AI assistant without losing your history.
- **Seamless wearable integration.** Combine sleep, recovery and activity data from [Garmin Export](https://github.com/tsubery/garmin-export) with your training history. Use a different wearable? Ask your AI agent to build an exporter that produces simple JSON files, and start incorporating your data into your daily coaching automatically.

## Quick start
Clone this repository and start your coding agent in it:

```sh
git clone https://github.com/tsubery/open-fitness-coach
cd open-fitness-coach
claude    # or codex, gemini, cursor, ...
```

Then say "let's start training". The first time, the coach asks about your equipment, schedule and goals, and keeps your records as plain JSON files in `data/`, which git ignores. Every session after that starts with a short check-in. Nothing else is needed: no account, no server, no cloud storage.

Wearables are optional; see [integration](references/integration.md).

## Optional: cloud storage
Local files are all you need at a computer. To log sets from a phone chat app mid-workout, the coach needs storage that the chat app can reach. Any MCP server that can list, read, create and update files works. To share records between computers, a folder you sync yourself is enough. Every option holds the same JSON files in the same layout, so you can switch later by copying them.

### Homefolder
[Homefolder](https://homefolder.ai/) is one such option. It serves your files over MCP, validates records against the coach's schemas, and gives each tool its own scoped token, so a wearable exporter can add sleep data without being able to read your workouts. Connect it to your assistant in either of two ways:

- **OAuth:** add your tenant's MCP endpoint, e.g. `https://you.homefolder.ai/mcp`, as a custom connector in Claude, ChatGPT or another MCP client. The client opens a browser to sign in and approve access.
- **Token:** **[approve a token for the coach](https://homefolder.ai/dashboard/permissions/request?name=Open+Fitness+Coach&authorization_details=%5B%7B%22type%22%3A%22homefolder_folder%22%2C%22folder%22%3A%22fitness%22%2C%22subtree%22%3Atrue%2C%22actions%22%3A%5B%22list%22%2C%22describe%22%2C%22read%22%5D%7D%2C%7B%22type%22%3A%22homefolder_folder%22%2C%22folder%22%3A%22fitness%2Fcoach%22%2C%22subtree%22%3Atrue%2C%22actions%22%3A%5B%22list%22%2C%22describe%22%2C%22read%22%2C%22create%22%2C%22update%22%2C%22delete%22%2C%22manage_folder%22%5D%7D%5D)**. Homefolder shows the token and your tenant origin once. Then add the endpoint with the token as a header; in Claude Code:
  ```sh
  claude mcp add --transport http homefolder https://you.homefolder.ai/mcp --header "Authorization: Bearer $HOMEFOLDER_TOKEN"
  ```

Then tell the coach to use Homefolder for storage. On first use it creates its folders under `fitness/coach` and installs the schemas from `assets/schemas`, so Homefolder rejects malformed records.

The coach needs read access to everything under `fitness`, so it can use data from [garmin-export](https://github.com/tsubery/garmin-export) or any other exporter, and full access to `fitness/coach`, where it keeps its own records. The token link asks for exactly that; with OAuth, approve the same. Wearable exporters keep their own tokens, which can't read your workouts. To keep fitness data under another parent folder, generate a matching link:

```sh
python scripts/homefolder_link.py --prefix health
```

## Design and interoperability

Versioned schemas, normalized units, verified writes and explicit corrections make records reusable and reliable. Wearable observations remain separate from coaching records, so independent tools can combine them without coupling their implementations. See [design notes](references/design.md), [wearable integration](references/integration.md) and [agent evaluation cases](references/evaluations.md).

## Development
See [AGENTS.md](AGENTS.md) for the repository layout and conventions. Tests need Python 3.10+; install `jsonschema` to include schema validation:

```sh
python -m pip install jsonschema
python -m unittest discover -s tests -v
```
