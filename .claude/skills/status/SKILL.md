---
name: status
description: Quick project status for the lead, from the latest snapshot plus a live re-check of anything flagged.
argument-hint: "[optional focus, e.g. 'minicpm' or a person's name]"
disable-model-invocation: true
---

# /status $ARGUMENTS

1. Start routine (`CLAUDE.md`). If the newest snapshot is older than 26 h, say so first and offer to run the
   `daily-check` skill now.
2. Read the newest daily and weekly briefs and the newest snapshot.
3. Re-check live (via `notion-reader` / `repo-tracker`) only the items you are about to report as flags,
   so every flag is **confirmed** or marked **from snapshot**.
4. If a focus was given (`$ARGUMENTS`), filter to that workstream or person (tasks and PRs only, no personal judgements).
5. Reply in at most 15 lines:
   - Milestone line (from `memory/project-state.md`)
   - Needs you now (max 5, with links)
   - Moving well (max 3, with proof)
   - Drafts waiting for you: count of rows in `.state/drafts/` not yet processed, and which command handles them
   - Open proposal PRs (memory/config) waiting for your merge
6. No writes. End routine: run-log line only.
