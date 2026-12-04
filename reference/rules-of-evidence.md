# Rules of evidence

Every statement about the project (who did what, what was decided, what is done) must carry a source.

| Source type | How to cite |
|---|---|
| Commit | `commit <sha7> on <branch>` + link |
| PR | `PR #<n>` + link, plus state (open / merged <date>) |
| Notion task | task name + link, plus the field you read (e.g. Status = Done, edited 2026-11-20) |
| Transcript | `<meeting_key> @ HH:MM:SS`, speaker name, and a quote of at most 25 words |
| Snapshot | `snapshot <date>` when you did not re-check live |
| Memory | `memory/<file>` + entry id (e.g. `D-014`) |

## Confidence labels

- **confirmed**: checked live in this run.
- **from snapshot <date>**: taken from `.state/snapshots/`, not re-checked.
- **unverified**: a claim with no matching evidence (e.g. "Done" in Notion but no merged PR).
- **no data**: the source could not be read (connection failed). Never write "no activity" in that case.

## Conflicts

Live systems beat memory. If memory and a live source disagree, report the live value, then record
the mismatch in `.state/run-log.md` and propose a memory fix.

## Things you must never infer

- Who said something, if the transcript speaker is unclear → "speaker unclear".
- Who owns a task, if the name does not match `memory/team.md` → "owner unclear".
- A due date that nobody stated → leave empty and say "no date agreed".
- That someone is slow, unmotivated or underperforming. Report facts about tasks, not about people.
