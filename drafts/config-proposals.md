# Config proposals

The agent cannot edit `CLAUDE.md`, `.claude/`, `reference/` or `.github/`. When it thinks one of them
should change, it writes the proposal here. The lead applies it (if wanted) through a PR to `main`.

| Date | File | Proposed change | Why (with source) | Lead decision |
|---|---|---|---|---|
| 2026-12-04 | `CLAUDE.md` | Add a line at the end: `hello` | Lead asked for it in chat on 2026-12-04 | pending |
| 2026-12-08 | `.claude/hooks/session_start.py` line 91 | Change `git("pull", "--ff-only", cwd=state)` to `git("pull", "--no-rebase", "origin", STATE_BRANCH, cwd=state)` | With `--ff-only` the pull fails every time both the laptop and a cloud run committed to `state` (seen 2026-12-08: 9 laptop and 7 cloud commits). `.state/.gitattributes` now merges `run-log.md` and `logs/*.jsonl` by keeping both sides, so a real merge is safe | pending |
| 2026-12-08 | `.claude/hooks/guard.py` `log()` (line 183), `scan.py` line 57, `session_start.py` line 150 | Write to a file per machine: `actions-laptop.jsonl` / `actions-cloud.jsonl` (same for `health` and `suspicious`), chosen from `COLEAD_MODE` | The guard appends to `logs/actions.jsonl` before every command, so that tracked file is always changed when `git pull` runs, and git refuses to merge a remote change into it ("Your local changes ... would be overwritten"). If each machine writes its own file, the remote never changes the laptop's file and the pull goes through | pending |
| 2026-12-08 | `.claude/hooks/guard.py` SAFE_GIT (line 61) and `CLAUDE.md` End routine step 3 | Allow `git -C .state pull --no-rebase origin state`, and run it in the End routine before `git -C .state push origin state` | Today the agent can only pull with `--ff-only` or no flag; both fail once the branches have diverged, so the push is rejected | pending |
