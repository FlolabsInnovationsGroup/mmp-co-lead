# mmp-co-lead: co-team lead agent for Multimodal Perception

A Claude Code setup that tracks the project, turns meetings into draft tasks, suggests next tasks and
owners, drafts follow-ups, and briefs the lead. **It reads freely and writes nothing without the lead.**

Start with `docs/SETUP.md`, then `docs/FIRST-TWO-WEEKS.md`.

## Commands (laptop)

| Command | When | What |
|---|---|---|
| `/status [focus]` | Any time | Latest state, flags that need you, drafts waiting |
| `/process-meeting [date]` | After a meeting | Preview → you approve → Notion tasks, decisions, Discord drafts |
| `/weekly-plan` | Thu/Fri | Milestone check, flags, next tasks, lead page, agenda |
| `/followups [person]` | ~Tuesday | Copy-ready Discord messages |
| `/suggest-tasks [area]` | Any time | Next best tasks with owner candidates |
| `/update-lead-page [sections]` | Any time | Section-by-section update with before/after |
| `/remember <fact>` | Any time | Save a preference, decision, availability, blocker |
| `/monthly-tidy` | 1st Monday | Memory cleanup, usefulness review, injection tests |

## Automatic runs (cloud, read and draft only)

| Run | Cron (UTC) | Output on branch `state` |
|---|---|---|
| daily-check | `0 5 * * 1-5` | `snapshots/`, `briefs/*-daily.md`, follow-up drafts |
| weekly-prep | `0 12 * * 4` | `briefs/*-weekly.md`, next-task drafts |
| post-meeting | `0 6 * * 6` | `drafts/*-meeting.md` |

## Layout

| Path | Branch | Written by | Purpose |
|---|---|---|---|
| `CLAUDE.md` | main | lead (PR) | Identity, rules, start/end routine |
| `reference/` | main | lead (PR) | Sources and IDs, evidence rules, flags, draft formats, assignment, next tasks, lead page template |
| `.claude/agents/` | main | lead (PR) | `meeting-analyst`, `repo-tracker`, `notion-reader` (read-only) |
| `.claude/skills/` | main | lead (PR) | 3 cloud skills + 8 commands |
| `.claude/hooks/` | main | lead (PR) | `guard.py` (write gate), `scan.py` (suspicious text), `session_start.py` |
| `.claude/settings.json`, `.mcp.json` | main | lead (PR) | Hooks, deny rules, read-only GitHub MCP |
| `memory/` | main | agent via proposal PR, lead merges | team, decisions, follow-ups, project state, blockers, preferences |
| `.state/` (worktree of `state`) | state | cloud + laptop | snapshots, briefs, drafts, logs, run-log |
| `github-settings/` | main | lead | Rulesets, PR template, CI secret scan, security checklist |
| `tests/` | main | lead | Guard unit tests, injection tests |

## Safety layers

1. **Guard hook** (`.claude/hooks/guard.py`), before every tool call: reads allowed; writes denied in
   the cloud and need approval on the laptop; links outside `allowed_domains.txt` blocked; instruction files
   (`CLAUDE.md`, `.claude/`, skills) can't be written anywhere; reader subagents can only read;
   Bash limited to plain git commands; merging, approving, `gh api`, account switching, token access,
   terminal/browser/desktop tools, and any send/share/comment tool are always denied; unknown tools blocked.
   Fails closed.
2. **Permission rules** (`.claude/settings.json`): deny edits to config even if the hook were missing.
3. **Separate bot identity**: the laptop agent works as `flolabs-colead-bot` (Write on this repo, Read on
   the product repo), never with your login. GitHub itself stops the bot from approving its own PRs.
4. **GitHub rulesets**: `main` only changes through a PR that **you approve** in GitHub; nobody can push to
   `main` directly; `state` can't be force-pushed or deleted.
5. **Least privilege**: read-only token for the GitHub MCP; Claude GitHub App only on this repo; cloud runs
   keep only 3 connectors and Limited network. The GitHub MCP's lockdown mode is **off** (decided
   2026-12-04): it needs push access to check authors, so with a Read-only bot it broke PR, review and file
   reads, and it did not hide PR descriptions anyway. Layers 1, 6 and 7 cover text from outsiders.
6. **Suspicious-text scan** (`scan.py`): flags instruction-like text in anything read.
7. **Your approval**: preview tables with ⚑ on copied text, max 8 rows.
8. **Tests**: `tests/test_guard.py` (71 cases) + `tests/injection/` at setup and monthly.

What this does not prevent: misleading facts in sources skewing a brief, and approving without reading.
Status claims therefore need proof (PR, commit, demo), and unproven ones are labelled **unverified**.

## Why memory is files in git
Claude Code does not remember between sessions, and its built-in auto memory is machine-local (cloud runs
can't see it), so it is turned off here. Plain files in this repo are read at the start of every run by
both the cloud and the laptop, are readable by you, and every change is a reviewed, reversible git commit.
