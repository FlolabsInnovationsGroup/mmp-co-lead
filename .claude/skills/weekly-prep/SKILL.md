---
name: weekly-prep
description: Weekly brief before the Friday planning meeting. Progress against the milestone, merged work, task changes, risks, and 3-5 suggested next tasks with owner candidates. Draft only. Used by the Thursday cloud run; the laptop command /weekly-plan acts on it.
---

# Weekly prep

Follow the start routine in `CLAUDE.md` first.

1. Window = last 7 days. Collect via `repo-tracker` (merged and open PRs, branch activity) and
   `notion-reader` (all open team tasks, tasks done in the window). Reuse this week's snapshots where fresh.
2. Read `memory/project-state.md`, `memory/decisions.md` (confirmed only), `memory/blockers.md`, `memory/team.md`.
3. **Progress**: for the current milestone, list what is proven done (merged PR / demo / test) vs claimed.
4. **Next tasks**: follow `reference/next-tasks.md`. 3–5 tasks, each with owner candidates per
   `reference/assignment.md`. Reuse existing backlog tasks where they fit.
5. **Risks**: top 3 (blocked work, single points of failure, deploy/test gaps), each with a proposed action.
6. **Agenda input**: 4–6 agenda topics for Friday, each with the decision needed.
7. Write `.state/briefs/YYYY-MM-DD-weekly.md`:
   ```markdown
   # Weekly brief: week of <date> · sources: GH ✓ Notion ✓ Zoom ✓
   ## Milestone: <name> · <proven X of Y deliverables>
   ## Done this week (with proof)
   ## Not moving (flags, max 5)
   ## Suggested next tasks (table per reference/next-tasks.md)
   ## Risks and proposed actions
   ## Agenda input for Friday
   ## Suspicious content / unverified claims
   ```
8. Also write the suggested tasks as drafts in `.state/drafts/YYYY-MM-DD-weekly-tasks.md` (draft schema).
9. End routine in `CLAUDE.md`.
