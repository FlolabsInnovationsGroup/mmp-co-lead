# Agenda update proposal (asked by the lead, run started 2026-12-08 20:20 UTC)

Page: https://app.notion.com/p/42ca15769551812f8906f6d611f8e96d
Approved by the lead: A, B, C. All written to the agenda page (7 content edits, no warnings).

Sources: main at c8c7d15 (PR 27 merged 2026-12-08 16:29 UTC, read live); main.py and services/openai_service.py at c8c7d15; PR list read live (26 and 21 open); Notion Tasks query 2026-12-08 (pipeline task Done, edited 18:52 UTC); new task https://app.notion.com/p/430a1576955181d7bf11d4bac606575a

## A. 0.1 Where we are now

| Line | Old | New |
|---|---|---|
| A1 header | commit 158491c, 8 Dec 2026 | commit c8c7d15, 8 Dec 2026 |
| A2 new line after the feature table | (none) | Access: every route except /health now needs the backend's service key (MULTIMODAL_API_KEY), added 8 Dec, PR 27. |
| A3 Recently finished | speech endpoints (PR 24), AWS deployment (PR 25) | adds: service key check (PR 27, merged 8 Dec) |
| A4 Not on main: other providers | Other providers (Anthropic, Google): on provider-integration-clean, no PR yet. | Other providers: Claude and Grok with FloLabs keys are a new task for Ofon (8 Dec); Anthropic and Google with users' own keys are on provider-integration-clean, no PR yet. |
| A5 Not on main: key check | API key check on requests: PR 26, open. | (removed: main has a key check since PR 27; PR 26 is still open) |

## B. Core work: new row (after the Hasnae row)

| Task | Owner | Status | Deadline | Last meeting | To clarify |
|---|---|---|---|---|---|
| Add Claude (Anthropic) and Grok (xAI) to the Multimodal service with FloLabs API keys | Ofon (Owner), Nehali (Assignee) | Not Started | Not set | New on 8 Dec: provider part taken over from Hasnae (away until about 20 Dec) | Ofon to confirm and give a date. Keys shared privately by Mani. |

Hasnae row, To clarify: append "The Claude and Grok part moved to Ofon's new task (8 Dec)."

## C. Optional: rows that are now out of date

| Row | Old | New |
|---|---|---|
| Set up GitHub pipeline to automatically deploy: Status | In Progress | Done (8 Dec) |
| same row: To clarify | PR 25 merged 8 Dec ... Confirm a deploy worked, then close? Set Owner to Nehali as agreed 20 Nov? | PR 25 merged 8 Dec; marked Done in Notion 8 Dec. Confirm a deploy to EC2 worked. |
