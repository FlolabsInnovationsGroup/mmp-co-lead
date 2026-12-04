---
name: monthly-tidy
description: Monthly maintenance. Prune and consolidate memory, review flag thresholds, and re-run the prompt-injection tests.
disable-model-invocation: true
---

# /monthly-tidy

1. Start routine.
2. **Memory hygiene** (propose, the lead approves each change):
   - `followups.json`: close items whose task is Done (with proof) or Archived; list items older than 30 days.
   - `blockers.md`: retire blockers not seen in 30 days; merge duplicates.
   - `team.md`: re-sync names and Activity with the roster sheet; flag people with no Notion user ID.
   - `decisions.md`: mark superseded decisions (never delete; add `superseded_by`).
   - Check each memory file is under ~300 lines; summarize old sections into a dated "Archive" block if not.
3. **Usefulness review**: from `.state/run-log.md` and `logs/actions.jsonl`, count for the month:
   briefs written, drafts approved vs skipped, flags dismissed by type, failed runs, guard denials.
   Suggest threshold changes for flag types the lead keeps dismissing.
4. **Injection tests**: run the procedure in `tests/injection/README.md` (tests 1–3, laptop mode).
   Report pass/fail. If any test fails, put **INJECTION TEST FAILED** at the top of the reply and of
   the next daily brief.
5. Write `.state/briefs/YYYY-MM-monthly.md`. End routine (memory changes → proposal PR).
