# Storage adapters
## Local files (default)
Use `data/` in the repository clone, which git ignores, or another directory the athlete chooses. Never stage or commit athlete data. Read current document before editing. Reuse daily/session IDs; append only explicitly completed sets; use a stable set ID generated once per reported set (and import key if applicable). A repeated tool retry with same ID is idempotent; never dedupe genuinely distinct identical sets by load/reps alone. Corrections modify target IDs. Validate before write, write a temporary file in the same directory and atomically replace; serialize writers with a lock or single-writer assumption. Reread and compare intended changes. On conflict reconcile rather than blindly overwrite. Report unsaved changes and retry safely. Keep logs editable. Back up privately; no automatic destructive actions.

## Other storage (optional)
Any storage the agent can list, read, create and update files in works: an MCP file server, or a directory synced by another tool. Keep the same layout and filenames as local files. Write rules above still apply; where the storage offers revisions or ETags, use them to detect conflicting writes, and otherwise reread before and after each write. If the storage can't update files in place, say so and keep the records locally instead.

## Homefolder MCP (optional)
[Homefolder](https://homefolder.ai/) stores the same JSON files as documents in folders, served over MCP at the athlete's tenant origin (`https://<name>.homefolder.ai/mcp`), so chat apps on a phone can log sets mid-workout. Local directories map one-to-one to folders: `fitness/coach/daily-logs/2026-01-05.json` is document `2026-01-05.json` in folder `fitness/coach/daily-logs`. Reference: https://homefolder.ai/llms.txt. Take tool names and argument schemas from `tools/list`; the client may prefix them.

### Access
The athlete connects either with OAuth (the client opens a browser to sign in and approve) or with a token from the link `scripts/homefolder_link.py` prints, sent as `Authorization: Bearer <token>`. Either way the coach should hold read access (`list`, `read`) to the `fitness` subtree and full access to the `fitness/coach` subtree. Never paste tokens into SKILL.md, examples, logs or Git.

Full access doesn't relax the rules above: write only under `fitness/coach`, and delete documents only when the athlete explicitly asks. Each wearable exporter has its own token limited to its folders and cannot read coaching data. On a `forbidden` error, tell the athlete which folder and operation was refused (`structuredContent` names them) rather than working around it.

### Setup
Approval creates the granted roots and their parents. Create any missing descendants during setup. On first use call `list_folders` with `prefix: "fitness/coach/"` and `include_permissions: true`, then create each missing folder with `set_folder_config` before writing to it, passing the matching schema from `assets/schemas` as its `schema` so Homefolder rejects malformed documents. To add or change the schema of an existing folder call `read_folder_config` and pass its `revision` to `set_folder_schema` as `expected_revision`; Homefolder validates the documents already there first and keeps the old configuration if any fail, so migrate old records before installing a schema:

| Folder | Schema | Folder config |
|---|---|---|
| `fitness/coach/daily-logs` | `daily-log` | `filename_pattern: "{date:YYYY-MM-DD}.json"` |
| `fitness/coach/exercise-pool` | `exercise` | |
| `fitness/coach/locations` | `location` | |
| `fitness/coach/goals` | `goal` | |
| `fitness/coach/configuration`, `styles`, `catalog-cache/free-exercise-db` | none | |

With the date pattern, Homefolder rejects any other filename (`filename_mismatch`) and `list_documents` and `read_documents` accept `from`/`to` bounds on the filename's date, so recent logs come back in one call. A document that fails the folder's schema is rejected with `schema_violation`: validate against `assets/schemas` locally to find the problem, fix it and retry.

### Reading and writing
- Read recent daily logs in bulk with `read_documents` (`folder`, `from`, `to`, `order_by`, `direction`); single documents with `read_document`, which returns `content` and `revision`.
- Create a missing document with `create_document`, giving its `filename` and `exact_name: true`.
- Replace an existing document with `replace_document`, passing the revision from the read as `expected_revision`. On `revision_conflict`, reread, merge by stable IDs and retry.
- Never finalize coach documents: a final document can't be replaced, so later corrections would be impossible.
- Reread after writing to verify. Resending identical content is reported as a duplicate, so retries are safe.
- `not_found` on a coach folder means setup hasn't created it yet; run the setup step above.
- Read wearable folders without changing them. Check `read_folder_config` for their `filename_pattern` (garmin-export uses `{source}.{date:YYYY-MM-DD}.json`) and use field filters and date bounds rather than listing everything.
