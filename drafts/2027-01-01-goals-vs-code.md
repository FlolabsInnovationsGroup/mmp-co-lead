# Goals compared with the code, 2027-01-01 (run 17:36 UTC)

Code read on main 2ab7613 of multi-modal-perception and main fe4a7bc of FloBrain. Goals from the Notion project page
(https://app.notion.com/p/2f6a157695518086bf85e4a06fbaa264, edited 2026-10-23) and System Requirements
(https://app.notion.com/p/3a0a1576955180f4a9d3dc14676105b2, edited 2026-08-21).
Nothing was run live by the agent. Live test for the lead: `live-test.ps1` in this folder, result in `live-test-result.txt`.

## Roadmap
| Version | Goal | Code on main |
|---|---|---|
| V0 | Text in, text out | done: POST /process, POST /openAI |
| V0 | Broad web search | missing: the chat call passes no tools; no open task found |
| V1 | Image understanding | done since 30 Dec (PR 47): up to 20 pictures on /process |
| V2 | Voice in | done: POST /transcribe, audio_file on /process (the model gets the transcript) |
| V2 | Audio out | done: POST /synthesize |
| V2 | Video, real-time understanding | missing |
| V3 | FloBrain memory | in progress as the FloBrain memory project: draft PR 44 here, open PRs in FloBrain |
| V3 | Audio translation | missing as a feature |
| V4 | Data from external systems | missing |
| V5 | Robotic activity | missing |

## Other requirements
| Requirement | Code on main |
|---|---|
| Several providers | the service supports OpenAI only; Anthropic and Grok are on a branch that is not pushed (self-reported, Nehali); MiniCPM is draft PR 43 |
| Orchestrator picks the model | FloRouter is built and tested, but deploy.yml does not deploy it; scores go stale 2027-01-03 from 16:36 UTC (tested_at plus 30 days) |
| Users' own API keys | built on both sides (/provider/invoke, FloBrain PR 452); whether the server has the settings is not known (live test 5) |
| Never echo the prompt as success (PRD PI-06) | not met on /process and /openAI: services/openai_service.py returns "Echoing input" with status 200 |
| No cache shared between customers (PRD PI-09) | not met on /process: one answer cache for everybody, key is the full text in lower case, no limit, no expiry |
| Answer length | 256 tokens by default on /process (OPENAI_MAX_TOKENS); server value not known (live test 12) |

## How FloBrain uses the service
- Signed-in chat: only through MultimodalLLMAdapter, POST /process, text only. No other AI provider call found in flobrain-core.
- An old backend answered with "This is a placeholder response. Connect an LLM for real replies." (docs/FIX_LOGIN_AND_CHAT.en.md).
  So a real answer in signed-in chat means our service was used.
- Signed-out chat: FloRouter through the website, if it is online.
- No code found in flobrain-core that sends pictures or sound to the service.
- The backend deploy of FloBrain is manual: merged does not mean live.
