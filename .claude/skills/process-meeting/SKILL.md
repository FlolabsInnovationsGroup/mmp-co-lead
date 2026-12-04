---
name: process-meeting
description: Turn meeting drafts into real Notion tasks and updates after the lead approves each row, record confirmed decisions, update the lead page section, and draft Discord messages.
argument-hint: "[meeting date YYYY-MM-DD, default = newest]"
disable-model-invocation: true
---

# /process-meeting $ARGUMENTS

1. Start routine. Find `.state/drafts/<date>-meeting.md` for the date given (or the newest).
   If none exists for that date, run the `post-meeting` skill now (laptop mode) to create it.
2. **Re-check before showing**: ask `notion-reader` whether any drafted task already exists now
   (someone may have created it since). Drop or mark those rows.
3. **Show the preview table** (format in `reference/draft-schema.md`), max 8 rows per batch, with ⚑ on copied
   text and a separate **Suspicious content** list. Ask the lead to answer per row (`1A, 2B, 3 skip, 4 edit: ...`).
   Wait for the answer. Do not write anything before it.
4. For approved rows only: create/update the tasks in the Tasks data source with `notion-create-pages` /
   `notion-update-page` (use Notion user IDs from `memory/team.md`; `Owner` = exactly one person;
   `" Team"` = Team Home page; source links in `Description`). The guard will show the lead an approval prompt:
   that is expected. If the lead declines a prompt, skip that row and continue.
5. **Decisions**: show the proposed decisions; for each one the lead confirms, add it to `memory/decisions.md`
   with status `confirmed` (the guard asks for memory edits).
6. **Follow-ups**: add each approved commitment to `memory/followups.json` (who, what, due, source, task link).
7. **Lead page**: offer to update sections 2 (This week) and 4 (Decisions) using the `update-lead-page` skill.
8. **Discord drafts**: for each new owner, write a short message (draft schema) the lead can paste:
   what they own, the due date, the link. Show them in one block for copying.
9. Mark the draft file as processed (add `processed: <date>, created: [...], skipped: [...]` at the top).
10. End routine (memory changes → proposal PR).
