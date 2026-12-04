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
| `DONE_WITHOUT_CODE` | Status = Done, task is code work, and no merged PR links to it (see "Matching PRs to tasks") | task link; label the task **unverified**, never "false" |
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
  integrate, service, pipeline, model serving, or a PR links to it. Research, docs and meeting tasks are not code work.

## Matching PRs to tasks

The Tasks database is shared by all FloLabs teams, so it has **no** `GitHub PR` column (decided 2026-12-04).
A PR and a task match, strongest first, when:
1. the PR body links the Notion task (the product repo's PR template asks for this), or
2. the task's `Files & URLs` or `Description` links the PR, or
3. the PR title or branch name clearly names the task (say "matched by title" in the evidence).
No match → the task is **unverified**, never "not done".
