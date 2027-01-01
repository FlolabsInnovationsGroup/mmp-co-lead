# Draft tasks, laptop weekly-plan 2027-01-01 (nothing written to Notion yet; needs the lead's yes)

Replaces 2026-12-31-weekly-tasks.md: HTTPS works now (live test 1 Jan), so that row is dropped. Due dates are agent suggestions; nobody stated any.
Activity of all candidates: Active (roster sheet, Multimodal Perception tab, read 1 Jan).

| # | Action | Task | Owner (pick) | Assignees | Priority | Due (suggested) | Source |
|---|---|---|---|---|---|---|---|
| 1 | create | Return real errors when OpenAI fails, then remove the shared answer cache | A Ahsan Yasin / B Nehali Das | Owner | High | 5 Jan | services/openai_service.py on main 2ab7613; lead's message 30 Dec |
| 2 | create | Set up users' own API keys on our server and test one chat with FloBrain | A Arsema Mandefro Zegeye / B Wosheng Deng | Owner, Ofon Ignatius | High | 6 Jan | live test 1 Jan (503); FloBrain PR 452 |
| 3 | create | Make deploys wait for the tests and go back automatically when they fail | A Wosheng Deng / B Arsema Mandefro Zegeye | Owner | High | 8 Jan | deploy.yml and tests.yml on main 2ab7613 |
| 4 | create | Send pictures from FloBrain chat to our service | A Ofon Ignatius / B Arsema Mandefro Zegeye | Owner, Mani Basir | High | 15 Jan | FloBrain multimodal_adapter.py on main fe4a7bc; PR 47 |
| 5 | create | Test pictures, voice and long answers on the live server | A Nehali Das / B Jack LaMaina | Owner | High | 5 Jan | live-test.ps1; speech shutdown 6 Jan (PR 36) |
| 6 | update | Compare OpenRouter's Auto Router with FloRouter: also refresh the FloRouter scores, add a helper | Owner stays Ahsan Yasin; helper A Atankeu Natanahel / B Jack LaMaina | Ahsan, helper | Medium | 8 Jan | https://app.notion.com/p/43ba157695518110915ccf2492346f83; scores stale 3 Jan 16:36 UTC |
| 7 | update | GPU environment for MiniCPM: add a due date and ask for one real test request | Owner stays Wosheng Deng | Wosheng, Atankeu Natanahel | High | 8 Jan | https://app.notion.com/p/434a15769551810d9b57c3b39f675ebd |

Not now: web search (V0 goal, missing in code). The chat call uses Chat Completions, where OpenAI supports web search only with special search models;
the Responses API is the recommended way (developers.openai.com web search guide, read 1 Jan through a web search). Propose after pictures work.

```json
[
{"id":"T-2027-01-01-01","kind":"new_task","name":{"text":"Return real errors when OpenAI fails, then remove the shared answer cache","origin":"agent"},
 "description":{"text":"When OpenAI fails, /process and /openAI answer 200 with the question repeated. Return 502, 503 or 504 instead (small PR from the latest main, keep the three token counts and the picture support). Second small PR: remove the answer cache that all users share and that never expires. Source: main 2ab7613.","origin":"agent","quotes":[]},
 "acceptance":"Two merged PRs with tests: a failed call returns an error status; the same question from two callers is not served from a shared cache","blocked_by":[],"possible_duplicate":null,"confidence":"high","suspicious":false},
{"id":"T-2027-01-01-02","kind":"new_task","name":{"text":"Set up users' own API keys on our server and test one chat with FloBrain","origin":"agent"},
 "description":{"text":"The /provider routes answer 503 on the live server because settings are missing: backend address, service secret, token issuer, token audience and approved targets. FloBrain PR 452 sends chats of users with an own key there. Do this before that backend version goes live. Secrets only through AWS or the password manager.","origin":"agent","quotes":[]},
 "acceptance":"The live test finds the settings (401 without a token) and one chat with a test user's own key gets a real answer","blocked_by":[],"possible_duplicate":null,"confidence":"high","suspicious":false},
{"id":"T-2027-01-01-03","kind":"new_task","name":{"text":"Make deploys wait for the tests and go back automatically when they fail","origin":"agent"},
 "description":{"text":"Today every merge to main deploys at once, in parallel with the tests, and a failed health check leaves the new code on the server. Call the test workflow from the deploy workflow and let the deploy job need it. Remember the running commit before the update and return to it when the health check fails.","origin":"agent","quotes":[]},
 "acceptance":"A failing test stops the deploy; a failed health check brings the previous commit back; one watched deploy is linked","blocked_by":[],"possible_duplicate":"https://app.notion.com/p/376a1576955180b6bac0de572f3bf176 (older, different scope)","confidence":"high","suspicious":false},
{"id":"T-2027-01-01-04","kind":"new_task","name":{"text":"Send pictures from FloBrain chat to our service","origin":"agent"},
 "description":{"text":"Our service accepts up to 20 pictures on /process in the field image_files (PR 47). FloBrain's connector sends only text. Send the picture of the newest message as a file. Limit: the route for users' own keys accepts text only, so agree what those users see. FloBrain backend work; our team answers questions about the format.","origin":"agent","quotes":[]},
 "acceptance":"A signed-in user sends a photo in live FloBrain and gets a correct answer about it","blocked_by":[],"possible_duplicate":null,"confidence":"medium","suspicious":false},
{"id":"T-2027-01-01-05","kind":"new_task","name":{"text":"Test pictures, voice and long answers on the live server","origin":"agent"},
 "description":{"text":"Run the prepared live test with the service key. It checks a text answer, a picture, text to speech, speech to text and whether long answers are cut off at 256 tokens. OpenAI retires its old speech models on 6 January. Get the key from Arsema through a safe channel, never in chat.","origin":"agent","quotes":[]},
 "acceptance":"The result file is on the task; every failed check has a follow-up","blocked_by":[],"possible_duplicate":null,"confidence":"high","suspicious":false},
{"id":"T-2027-01-01-06","kind":"update_task","name":{"text":"Compare OpenRouter's Auto Router with FloRouter on the same FloBench items (pass rate and cost)","origin":"verbatim"},
 "description":{"text":"Add: use the same FloBench run to refresh the FloRouter score table, whose scores expire on 3 January. Cap 5 dollars (D-005).","origin":"agent","quotes":[]},
 "acceptance":"Written result plus a new score table merged","blocked_by":[],"possible_duplicate":null,"confidence":"medium","suspicious":false},
{"id":"T-2027-01-01-07","kind":"update_task","name":{"text":"Research and recommend the GPU environment for running MiniCPM","origin":"verbatim"},
 "description":{"text":"Add a due date. Still missing: one real MiniCPM test request with the measured start time. PR 43 waits for this.","origin":"agent","quotes":[]},
 "acceptance":"One environment and a fallback are named, and one MiniCPM answer is recorded","blocked_by":[],"possible_duplicate":null,"confidence":"high","suspicious":false}
]
```
