# Lead page format fix, run 2027-01-01 17:36 UTC (not written to Notion yet, needs the lead's yes)

The lead asked on 1 Jan: keep the same sections, titles, tables and format, change only the content. Sections 4, 6, 7 and 8 already keep the old format. Sections 1, 2, 3 and 5 go back to the format of 19 Dec with today's content.

## Section 1

- Product goal: unchanged
- Current milestone: <b>not agreed</b>.
  - The co-lead's proposal (1 Jan): "Pictures work in FloBrain chat."
  - Proposed date: by 2027-01-15. Proof: a signed-in user sends a photo in live FloBrain and gets a correct answer about it.
  - After that: MiniCPM on the chosen GPU, reached through the orchestrator.
- Roadmap position (checked against main at commit 2ab7613, 1 Jan):
  - V0 (text): in the code and live: signed-in FloBrain chat gets real answers through our service (the lead's live test, 1 Jan). Web search is missing.
  - V2 (voice): in the code: /transcribe and /synthesize, not tested live yet. Video is missing.
  - Provider routes: /provider/invoke, /provider/transcribe and /provider/validate work with OpenAI in the code ([PR #31](https://github.com/FlolabsInnovationsGroup/multi-modal-perception/pull/31)). Their settings are missing on the live server (live test, 1 Jan).
  - Model choice: FloRouter and FloBench are on main ([PR #30](https://github.com/FlolabsInnovationsGroup/multi-modal-perception/pull/30)), but not in our automatic deploy.
  - V1 image understanding: in the code since 30 Dec ([PR #47](https://github.com/FlolabsInnovationsGroup/multi-modal-perception/pull/47)). FloBrain does not send us pictures yet.
  - Not yet shown: pictures and voice on the live server, MiniCPM on a GPU, and FloBrain memory (V3, being built, [PR #44](https://github.com/FlolabsInnovationsGroup/multi-modal-perception/pull/44)).

## Section 2

## 2. This week's priorities (agreed 18 Dec meeting, updated 1 Jan)

| # | Deliverable | Owner | Reviewer | Due | Proof | Status |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | [GPU environment recommendation for MiniCPM](https://app.notion.com/p/434a15769551810d9b57c3b39f675ebd) | Wosheng Deng (Owner), Atankeu Natanahel | none named | no date agreed | one environment plus a fallback, cost per hour, MiniCPM answers one test request | In Progress; report version 2 is on the task (29 Dec), the test request is missing |
| 2 | [Add MiniCPM to the orchestrator](https://app.notion.com/p/434a1576955181158526ed6c7dbb5f71) | Ahsan Yasin (Owner), Jack LaMaina | none named | no date agreed | a PR plus a demo | In Progress, blocked by row 1; Jack's step plan is on the task, [PR #43](https://github.com/FlolabsInnovationsGroup/multi-modal-perception/pull/43) is a ready draft |
| 3 | Small error fix: real errors when OpenAI fails (replaces the FloRouter demo, whose task was deleted on 19 Dec) | Ahsan Yasin | Mani Basir | no date agreed | PR from the latest main, tests pass | Not opened yet (GitHub, 1 Jan) |
| 4 | [Compare OpenRouter's Auto Router with FloRouter](https://app.notion.com/p/43ba157695518110915ccf2492346f83) | Ahsan Yasin | none named | no date agreed | written result, 5 dollar cap | Not Started |
| 5 | [Add Anthropic and Grok, one real call per provider](https://app.notion.com/p/430a1576955181d7bf11d4bac606575a) | Ofon Ignatius (Owner), Nehali Das | lead (PR) | no date agreed | one real call recorded per provider, plus a PR into main | In Progress; Nehali reports it finished locally, no PR yet (unverified) |
| 6 | [Omnigraph how-to page and demo](https://app.notion.com/p/40ba1576955180b4856ece98d0fbcc38) | Matta Ganesh (Owner), Sumukhi Pandey, Aysenur Erdem | none named | no date agreed | how-to page plus a demo | In Progress |

- Date not from the meeting: OpenAI retires the old speech models on 2027-01-06. Our new speech code is merged ([PR #36](https://github.com/FlolabsInnovationsGroup/multi-modal-perception/pull/36)), but nobody has tested it on the live server yet.
- Ahsan's availability (rows 2 to 4): not confirmed. The order from 30 Dec is: error fix, then M2, then PR #44.

## Section 3

| Workstream | Owner | Status | Last evidence | Next step |
| --- | --- | --- | --- | --- |
| FloRouter and FloBench (model choice) | Ahsan Yasin | On main | Scores from 4 Dec expire on 3 Jan. The orchestration [PR #41](https://github.com/FlolabsInnovationsGroup/multi-modal-perception/pull/41) is paused | Refresh the scores; compare with OpenRouter |
| Provider routes (OpenAI, Anthropic, Grok) | Ofon Ignatius (Owner), Nehali Das | OpenAI on main; Anthropic and Grok reported finished locally (unverified) | Only OpenAI in the code; settings for users' own keys are missing on the live server (1 Jan) | Nehali opens a PR; set up the key settings |
| MiniCPM GPU environment | Wosheng Deng (Owner), Atankeu Natanahel | In Progress | Report version 2 on the task (29 Dec) | One real test request, then choose |
| MiniCPM in the orchestrator | Ahsan Yasin (Owner), Jack LaMaina | In Progress, blocked by the GPU | [PR #43](https://github.com/FlolabsInnovationsGroup/multi-modal-perception/pull/43) is a ready draft, checks pass (30 Dec) | GPU test, then approve the route |
| Speech (/transcribe, /synthesize) | owner unclear | On main, not tested live | PR #36 merged 19 Dec; OpenAI shuts down the old speech models on 2027-01-06 | Test it live before 6 Jan |
| AWS deployment | Arsema Mandefro Zegeye (Owner of the [HTTPS task](https://app.notion.com/p/445a1576955181dcacd0ec107d759025)), Ahsan Yasin | Live over HTTPS, used by signed-in FloBrain chat | the lead's live test, 1 Jan | Make deploys wait for the tests, with a way back |
| PR review gate | Arsema Mandefro Zegeye (Owner), Jack LaMaina | Task overdue (due 20 Nov) | the lead chose to close [PR #21](https://github.com/FlolabsInnovationsGroup/multi-modal-perception/pull/21); still open on 1 Jan | Close it; later a small PR with secret scan and code owners |
| Omnigraph research | Matta Ganesh (Owner), Sumukhi Pandey, Aysenur Erdem | In Progress | Ganesh tested it on Windows (25 Dec @ 00:12:15, self-reported) | How-to page plus a demo |
| Transcription model replacement | Hasnae Ahouzi | Done in Notion (4 Dec) | PR #33 moved transcription to gpt-transcribe (19 Dec) | None |
| Token usage in /process | owner unclear | Finished in the code; the task is still On Hold | PRs #40 and #45 merged (24 and 30 Dec) | Close the task |

## Section 5

Same table. The extra line under the table is removed and becomes one row:

| Old items, proposed to close: MiniCPM step plan (done), FloRouter demo (task deleted), MiniCPM endpoint, 27 Nov items | various | 27 Nov to 18 Dec | F-0005, F-0002, F-0001 |

## Proposed rule for the lead's preferences (through a PR)

### Page updates keep the same format (asked by the lead 2027-01-01)
- When updating the lead page or the weekly agenda page, keep the same sections, titles, tables, columns and order. Change only the content inside them: text, tasks, owners, statuses and dates.
- Never add, rename, remove or move a section, a title, a table or a column, and keep the row names of fixed tables such as Workstreams. If something new does not fit, put it inside an existing place and tell the lead.
- Task rows may be added or removed when the tasks themselves change. A date inside a title may be updated.
