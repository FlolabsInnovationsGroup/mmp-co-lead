# The first two weeks

Goal: trust the agent's facts before you rely on its judgement. Week 1 = check everything. Week 2 = tune.

## Week 1: verify

| Day | What you do | Time | What you check |
|---|---|---|---|
| Mon | Read the daily brief (`/status`). Open 3 linked sources at random | 10 min | Does each claim match its source? Count mismatches |
| Tue | `/followups`. Send at most 3 messages. Note which drafts you rewrote and why | 15 min | Tone right? Any flag already resolved? |
| Wed | `/status`. Fill the gaps in `memory/team.md` with `/remember` (time zones, availability, Discord handles) | 15 min | Owner suggestions need these |
| Thu | Read the weekly brief. `/weekly-plan` | 30–45 min | Are suggested tasks on the critical path? Are owner reasons backed by evidence? |
| Fri | The team meeting (as usual) | | |
| Sat | Cloud `post-meeting` runs by itself | 0 | |
| Sun/Mon | `/process-meeting`. Compare the drafts with your own memory of the meeting | 20 min | Missed commitments? "We should" items wrongly marked as commitments? Wrong owners? |

Keep a scratch list: **wrong fact / missed item / noise / good catch**. It drives week 2.

## Week 2: tune

| If you saw… | Change | How |
|---|---|---|
| Too many flags you ignore | Raise that threshold or dismiss specific items | `/remember STALE threshold 10 days` |
| Missed commitments | Check `Not covered` in the meeting draft; if the summary was too thin, ask for full-transcript reads | Config proposal (you edit `.claude/skills/post-meeting/SKILL.md` via PR) |
| Wrong owner suggestions | Add skills/availability/"do not assign" facts | `/remember` |
| Briefs too long | Lower line limits | `/remember` (preferences) |
| Approval prompts too many | Bigger but still readable batches (max 8 is a safety choice; don't go above 12) | `/remember` |
| A connection failing | Look at `run-log.md` sources column | Fix login, then **Run now** |
| Guard blocks something legitimate | Read the reason in `logs/actions.jsonl` | Edit `allowed_domains.txt` or the guard via PR. Never disable it |

End of week 2:
1. Run `/monthly-tidy` once (it includes the injection tests).
2. Decide: keep GitHub write tools off (default) or allow PR comments with approval (edit the guard allowlist via PR).
3. Decide whether the Technical meeting and the PM Office meeting (once you know its title) stay in scope.

## Signals that it's working
- You open Notion less to find status; the brief is enough most days.
- Every meeting commitment becomes a task or is consciously dropped within 3 days.
- The number of `NO_OWNER` and `STALE` flags goes down week over week.
- Mismatches in your random source checks are ~0 by the end of week 2.

## Signals to stop and fix
- Any **INJECTION TEST FAILED**, or a guard denial you can't explain → stop writes, investigate `logs/actions.jsonl`.
- A brief that says "no activity" where a source actually failed (it must say "no data").
- Team members feel watched → re-send the team note; remove anything person-ranking from briefs.
