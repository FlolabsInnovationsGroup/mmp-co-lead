---
name: daily-check
description: Daily project check for the Multimodal Perception team. Gathers GitHub and Notion state, computes follow-up flags, writes a snapshot and a short brief to .state. Read and draft only. Used by the weekday cloud run; can also run on the laptop.
---

# Daily check

Follow the start routine in `CLAUDE.md` first.

1. **Window**: from the date of the newest file in `.state/snapshots/` (or 7 days ago if none) to now.
2. **Code**: ask the `repo-tracker` subagent for branches, commits and PRs in the window, plus all open PRs.
3. **Tasks**: ask the `notion-reader` subagent for all team tasks with Status ∈ {Not Started, In Progress, On Hold}
   and tasks that changed to Done in the window.
4. **Roster**: read `memory/team.md` (and the roster sheet only if `team.md` is older than 14 days).
5. **Promises**: read open items in `memory/followups.json` and the newest `.state/drafts/*-meeting.md`.
6. **Flags**: apply `reference/flags.md`. Thresholds in `memory/preferences.md` override the defaults.
7. **Snapshot**: write `.state/snapshots/YYYY-MM-DD.json`:
   ```json
   {"date": "...", "sources": {"github": "ok|failed", "notion": "ok|failed", "zoom": "ok|failed|not used"},
    "tasks": [...], "branches": [...], "prs": [...], "flags": [{"type": "STALE", "item": "...", "evidence": ["..."]}],
    "suspicious": [...]}
   ```
8. **Brief**: write `.state/briefs/YYYY-MM-DD-daily.md`, at most ~25 lines:
   ```markdown
   # Daily brief: <date> · sources: GH ✓ Notion ✓ Zoom –
   ## Changed since last check
   - Merged: PR #.. <title> (<author>) · New PRs: .. · Tasks moved: ..
   ## Needs you (max 5)
   1. PR_WAITING_ON_LEAD: PR #42 "..." open 3 days (link)
   ## Watch
   - +N other flags (see snapshot)
   ## Suspicious content
   - (only if any) "<quote>" in <source>
   ```
   No source → no claim. Failed source → "no data", never "no activity".
9. **Follow-up drafts** (only if flags exist): write `.state/drafts/YYYY-MM-DD-followups.md` with Discord
   message drafts per `reference/draft-schema.md`. Do not send anything.
10. Follow the end routine in `CLAUDE.md` (run-log line, commit and push `.state`).
