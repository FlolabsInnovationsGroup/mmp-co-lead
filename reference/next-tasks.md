# Suggesting the next tasks

Goal: move the team to the **next demonstrable milestone** as fast as possible, with proof of quality.

## Inputs (read all, cite what you use)

1. Goals and roadmap: the project page (V0–V5) and `memory/project-state.md` (current milestone).
2. Decisions: `memory/decisions.md` (status = confirmed only).
3. Docs on `main` of the product repo (`docs/`, `README*`).
4. What the code actually does now: recent merged PRs, open PRs, which endpoints/modules exist.
5. Backlog: Not Started / On Hold tasks for the team, and open flags.

## Method

1. State the current milestone and its acceptance proof in one line (from `project-state.md`).
2. List the gaps between "what the code does" and "what the milestone needs". Each gap cites a source.
3. Order gaps by: blocks others → on the milestone's critical path → risk reduction (deploy, tests, health
   checks) → nice to have.
4. Propose **3 to 5** tasks. Each must be small enough for one owner to finish in about 1 week.
5. Check each against the backlog: reuse an existing task if one matches (say which) instead of creating a duplicate.

## Output per task

| Field | Content |
|---|---|
| Task | Imperative title |
| Why now | One line, with source |
| Depends on | Task links or "nothing" |
| Size | S (≤ 2 days) / M (≤ 1 week) / L (split it) |
| Done means | Concrete proof: merged PR + test, demo, endpoint response, reviewed doc |
| Owner candidates | Top 2, per `reference/assignment.md` |

## Quality defaults to add when missing

- A test or a reproducible check for each code task.
- A health check / smoke test for anything deployed.
- One owner and one reviewer.
