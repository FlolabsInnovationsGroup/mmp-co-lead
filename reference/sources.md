# Sources: where the data lives

IDs below were read from the live systems on 2026-12-01. If a call fails with "not found", tell the lead;
do not search for a replacement and silently use it.

## Notion

| What | ID / URL | Notes |
|---|---|---|
| Tasks database | `b5a15559fffc4a4f97161bf12e6fb400` | Has 2 data sources. Use the first one. |
| Tasks data source (main) | `collection://88a7599a-86f4-4cb1-ba53-1af64ffbbf17` | Columns below |
| Multimodal Perception Team Home | `https://app.notion.com/p/300a15769551805c9e32e88714da189c` | Filter tasks by `" Team"` (note the leading space) containing this page |
| Project page "Multi-Modal Perception" | `https://app.notion.com/p/2f6a157695518086bf85e4a06fbaa264` | Roadmap V0–V5, goals |
| System Requirements | `https://app.notion.com/p/3a0a1576955180f4a9d3dc14676105b2` | |
| Full documents of the project V2 | `https://app.notion.com/p/3dfa1576955180cc8b3dec232eef64d3` | |
| Delivery plan and team responsibilities | `https://app.notion.com/p/3dfa1576955181809de3cd1dc234185e` | |
| **Lead page** (living page) | `https://app.notion.com/p/3fba15769551817dac06d3ff143b1339` | Entry in "Meetings Agendas". Template: `reference/lead-page-template.md` |
| Meetings Agendas data source | `collection://254a1576-9551-808b-8ba6-000b7d4c7931` | Used by the `flolabs-team-meeting-agenda` skill |

### Tasks data source columns (use these exact names)

| Column | Type / values | Our meaning |
|---|---|---|
| `Name` | title | Task title |
| `Owner` | people | **The one accountable person** (exactly one) |
| `Assignees` | people | Contributors |
| `Status` | On Hold, Not Started, In Progress, Done, Archived | |
| `Priority` | Low, Medium, High | |
| `date:Calendar duration:start` / `:end` | date | Start / due date (`end` = due) |
| `" Team"` | relation | Must include the Team Home page above |
| `Project` | relation | Multi-Modal Perception project |
| `Blocked by` / `Blocking` | relation | Dependencies |
| `Parent-task` / `Sub-tasks` | relation | |
| `Description` | text | Include the source link(s) |
| `Files & URLs` | files/links | |
| (no `GitHub PR` column) | | The database is shared by all FloLabs teams, so none is added. PRs are matched to tasks as in `reference/flags.md` → "Matching PRs to tasks" |
| `Last edited time` | auto | Used by the "stale" check |

People values are Notion user IDs (`user://...`), never names. Look them up in `memory/team.md`.

## Zoom (FloLabs Zoom meeting archive connector, read-only)

| Meeting | `list_meetings` arguments | Title | Usual time |
|---|---|---|---|
| Multimodal Perception weekly | `account: "pm"`, `team: "multi-modal-perception"` | "Multi-modal perception team meeting" | Fridays ~18:30 UTC |
| Technical | `account: "pm"`, `team: "technical"` | "Technical Meeting" | Tuesdays ~18:00 UTC (last seen 2026-10-28) |
| PM Office | **not in the archive**: held on Discord (see `memory/preferences.md`), no transcript | "PM Office Meeting" | Discord event |

**Pass account and team separately.** `team: "pm/multi-modal-perception"` returns "No meetings found"
(checked 2026-12-04). If a team that normally has meetings returns none, report the source as ✗ (no data),
never as "no meetings".

Cheapest path: `list_meetings` (by account, team and date) → `get_summary` → `find_in_transcript` / `get_transcript` only when needed.
Cite transcripts as `meeting_key @ HH:MM:SS`.

## GitHub

| What | Value |
|---|---|
| Product repo | `FlolabsInnovationsGroup/multi-modal-perception` (read-only for you) |
| Agent repo | `FlolabsInnovationsGroup/mmp-co-lead` (this repo) |
| Default branch | `main`. Team members open PRs into `main`; only the lead approves and merges |
| Docs | `docs/` and `README*` on `main` of the product repo |

Use the GitHub MCP tools for reads. For branch comparison use `git`-free reasoning over
`list_commits` (with `sha`=branch and `since`) because the MCP server has no compare tool.

## Google Sheet (team roster)

| What | Value |
|---|---|
| File | `FloLabs_Team_Members_Directory`, ID `1E4sG7zCR2ctb0qRGtnbWXnY8liqFNN8pKh-pqXRzw3g` |
| Tab | `Multimodal Perception` (columns: name, Lead / Member, Activity, Notes) |
| Writes | Notes column only, with approval. If the connector cannot write one cell safely, give the lead the text to paste |
