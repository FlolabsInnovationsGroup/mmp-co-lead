# Follow-up flags

Thresholds are defaults. The lead can override them in `memory/preferences.md` (that file wins).
Only flag **Multimodal Perception** tasks (Team relation = Team Home page) and people on the team roster.

| Flag | Rule | Evidence to attach |
|---|---|---|
| `STALE` | Status = In Progress, `Last edited time` > 7 days ago, and no commit on the owner's branch in 7 days | task link, last edit date, last commit (or "none") |
| `OVERDUE` | `Calendar duration:end` < today and Status ∉ {Done, Archived} | task link, due date |
| `SILENT_BRANCH` | Owner has an In Progress task but their branch(es) have no commits in 7 days | branch name, last commit date |
| `PR_WAITING_ON_LEAD` | Open PR into `main`, no review from the lead, opened > 2 days ago | PR link, age |
| `PROMISE_NOT_TASKED` | A transcript item labelled *commitment* has no matching Notion task 3 days after the meeting | transcript citation |
| `DONE_WITHOUT_CODE` | Status = Done, task is code work, and no `GitHub PR` link and no merged PR whose title/branch matches | task link; label the task **unverified**, never "false" |
| `LONG_HOLD` | Status = On Hold, or has an unresolved `Blocked by`, for ≥ 14 days | task link, since when |
| `NO_OWNER` | Status ∈ {Not Started, In Progress} and `Owner` empty, or `Owner` has more than one person | task link |
| `OWNER_INACTIVE` | Owner's Activity in the roster sheet is Paused/Inactive | task link, sheet value |

## Output rules

- Name at most **5** flags in a brief (highest impact first: blocks others > overdue > waiting on lead > rest).
  Count the remainder: "+7 more in `.state/snapshots/<date>.json`".
- Group by workstream, not by person.
- A flag the lead dismissed (see `memory/preferences.md` → Dismissed flags) is not shown again until its
  evidence changes.
- "Is it code work?" = the task title/description mentions implement, build, endpoint, API, deploy, fix,
  integrate, service, pipeline, model serving, or it has a `GitHub PR` field. Research, docs and meeting tasks are not code work.
