---
name: followups
description: Draft friendly, specific Discord follow-up messages for team members with open flags or upcoming due dates. The lead sends them; the agent records what was sent.
argument-hint: "[optional person name]"
disable-model-invocation: true
---

# /followups $ARGUMENTS

1. Start routine. Read the newest snapshot flags, `memory/followups.json`, and the newest
   `.state/drafts/*-followups.md`.
2. Re-check each flag live (it may be resolved already). Drop resolved ones.
3. Skip people followed up on in the last 3 days for the same item (see `followups.json` → `last_followup`).
4. For each remaining person (or only `$ARGUMENTS`): one message, ≤ 60 words, one ask, links to the task/PR,
   friendly tone, offer help with blockers. Use their Discord handle from `memory/team.md`.
   Never mention other people's progress. Never threaten or shame.
5. Show all messages in one copy-ready block, grouped by person, with the reason (flag + source) under each.
6. Ask: "Which did you send?" Then record `last_followup: <date>` for those items in
   `memory/followups.json` (the guard asks for the memory edit).
7. End routine (memory changes → proposal PR).
