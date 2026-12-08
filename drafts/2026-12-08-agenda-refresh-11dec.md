# Agenda refresh for Friday 11 Dec 2026: proposal

Status: approved by the lead ("Yes, write all 8") and written to Notion on 2026-12-08, no warnings.
Page: https://app.notion.com/p/42ca15769551812f8906f6d611f8e96d (the single weekly agenda)
Sources (all read live 2026-12-08): 4 Dec transcript 5884e470 (full, no Zoom summary); Notion Tasks (16 tasks + query for new or edited team tasks since 4 Dec); GitHub branches, commits and PRs since 4 Dec.
Sections 0 and 0.1, the table structure, sections 4 (rules) and 5 stay. Only the changes below.

## Page properties
- Date: 2026-12-04 -> 2026-12-11
- Complete: Done -> Not started

## Meeting line
- New: Meeting: Friday 11 Dec 2026, ~18:30 UTC (22:00 Tehran). Statuses are from Notion and GitHub on 8 Dec and need confirmation in the meeting.

## 0.1 Where we are now, one line
- Orchestrator line -> "The router that picks the best model (FloRouter) and its benchmark (FloBench): built by Ahsan on the provider-integration-clean branch (latest commit 39918fc, 7 Dec), no PR yet; tests need to be harder (4 Dec @ 00:09:30)."

## 1. Summary of the last meeting (replaces the 27 Nov and 20 Nov bullets)
- 4 Dec: Ahsan: FloRouter and FloBench phases 1 and 2 are complete and pushed; "more than 90%" done (@ 00:05:04, @ 00:10:10). Scores are too generous (Gemini Flash close to Opus), so the tests must get harder (@ 00:07:10 to 00:09:34). Mani: not ready to merge yet (@ 00:06:54).
- 4 Dec: open question: who pays the API cost of benchmarking new models (@ 00:10:03).
- 4 Dec: on-device models debated, not decided. John: many tasks could run on device; Ahsan and Mani: most users lack the GPU, local models should run on FloLabs GPUs with a price benefit (@ 00:11:24 to 00:26:53). John will research it (@ 00:27:06).
- 4 Dec: Ahsan proposed offering FloBrain services (memory first) as an MCP server or plugin for users' own ChatGPT or Claude accounts (@ 00:30:10, @ 00:35:00). Not decided.
- 4 Dec: new member Ganesh joined; Mani assigned him onboarding (@ 00:03:43).
- Since 4 Dec (GitHub): PR #24 speech endpoints and PR #25 AWS deployment merged on 8 Dec. New PR #26 (API key check) conflicts with main. Ahsan pushed 4 commits to provider-integration-clean (4 to 7 Dec). Hasnae pushed 1 commit to feat/minicpm-v46-whisper-integration (4 Dec).

## 2. Tasks: changed cells only
| Task | Column | Now | New |
|---|---|---|---|
| MiniCPM on Jarvis | What was said | 27 Nov / 20 Nov notes | 4 Dec: not discussed |
| Create orchestrator | What was said | 20 Nov demo, 27 Nov keys | 4 Dec: FloRouter and FloBench built, tests too easy, not merge-ready (@ 00:05:04, @ 00:06:54) |
| Create orchestrator | To clarify | ASH not an assignee; keys? | Code on provider-integration-clean (39918fc, 7 Dec), no PR. Who tests it? Who pays benchmark API costs? Ahsan is still not an assignee: one Owner? |
| Integrate AI providers | To clarify | no owner, branch no PR | No single owner. No Notion update since 20 Sep. The branch now also holds FloRouter and FloBench |
| Replace transcribe (Hasnae) | Status | In Progress | Done (unverified) |
| Replace transcribe (Hasnae) | What was said / To clarify | 20 and 27 Nov notes | 4 Dec: not discussed / Marked Done on 4 Dec, but the page says no PR yet and the demo used a mock. New commit 471211e (4 Dec). Reopen, or open a PR? |
| GitHub deploy pipeline | To clarify | PR #25 open, no review | PR #25 merged 8 Dec: every push to main now deploys to AWS EC2. Confirm a deploy worked, then close? Set Owner (Nehali agreed 20 Nov) |
| Speech endpoints | To clarify | PR #24 still open | PR #24 merged 8 Dec. Close the task? Tests for /transcribe and /synthesize are still missing |
| PR review gate | To clarify | PR #21 open, no review | Deadline 20 Nov passed. PR #21: Automatic checks pass, Claude AI review fails (fix sent to Arsema 8 Dec). New deadline? |
| Remove malicious code | To clarify | (unchanged text) | add: PR #20 last updated 17 Nov |
| OmniGraph | What was said / To clarify | 27 Nov wrap-up / no PR | 4 Dec: not discussed / No PR, Notion not updated since 3 Nov. Check-in drafted 8 Dec |
| Token usage in /process | To clarify | On Hold since Sep | add: main's /process drops total_tokens although PR #18 (Sep) says it returns it |
| NEW row (Onboarding): Ganesh onboarding | all | none | Owner Ganesh; Not Started; no deadline; 4 Dec: Mani assigned it (@ 00:03:43); To clarify: did he run the service locally? |

## 3. Action items not in Notion yet: rows added at the top
| Who | What | Source |
|---|---|---|
| Ahsan Yasin | Research an MCP server or plugin route for FloBrain services (memory first). Mani said "why not"; task not created yet | 4 Dec @ 00:30:10, @ 00:36:46 |
| John Hazlewood | Research on-device model use | 4 Dec @ 00:27:06 |
| John Hazlewood | Send the PRD management document and the architecture buddy | 4 Dec @ 00:45:47 |
| Arsema, Ahsan, Mani | Read the software factory post in PMO general and give feedback | 4 Dec @ 00:38:17 |
| Arsema Mandefro | Update PR #26 from main (as written it would remove the speech endpoints) | GitHub, 8 Dec |
| Arsema Mandefro | Fix the Claude AI review job in PR #21 (GitHub token) | GitHub, 8 Dec |
(27 Nov and 20 Nov rows stay; none of them shows up in Notion yet.)

## 4. Meeting flow: celebrate line
- New candidates: speech endpoints merged (PR #24, Ofon) and AWS auto-deploy merged (PR #25, Arsema and Nehali) on 8 Dec; FloRouter and FloBench built (Ahsan).

## 6. Sources
- Zoom: 4 Dec 5884e470 (full transcript, no Zoom summary). Notion Tasks read 8 Dec. GitHub branches, commits and PRs read 8 Dec. Older meetings: 27 Nov fb6bcbf3, 20 Nov 1b54211a.
