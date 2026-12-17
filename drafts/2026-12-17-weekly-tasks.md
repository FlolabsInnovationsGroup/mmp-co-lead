# Draft tasks from the weekly prep, 2026-12-17

Status: **draft, nothing written to Notion.** Show the preview to the lead and wait for the yes. Team page: https://app.notion.com/p/300a15769551805c9e32e88714da189c · Project: https://app.notion.com/p/2f6a157695518086bf85e4a06fbaa264
Per preferences: when a task is created, Assignees must include the Owner plus everyone else on it. No due date was agreed for any row.

| # | Action | Task | Owner (pick) | Assignees | Priority | Due | Source | ⚑ copied text |
|---|---|---|---|---|---|---|---|---|
| 1 | create | Split PR #30 into reviewable PRs and add a pytest config with a CI test run | **A** Ahsan (author of #30) / B none shown | Ahsan + reviewer (lead picks) | High | no date agreed | PR #30 (GH 17 Dec) | none |
| 2 | create | Resolve PR #26: rebase onto main or close as superseded | **A** Arsema (author) / **B** Nehali | Owner + other | Medium | no date agreed | PR #26 review 11 Dec | none |
| 3 | create | Add offline tests for /transcribe and /synthesize | **A** Ofon (wrote #24) / **B** Nehali | Owner + other | Medium | no date agreed | PR #24, tests/@main | none |
| 4 | create | Smoke-test the EC2 auto-deploy from main | **A** Arsema / **B** Nehali | Owner + other | Medium | no date agreed | PR #25; 11 Dec @ 00:43:23 | none |
| 5 | create | Fix README: /transcribe path conflict and V0 to V5 status | **A** Ganesh (good first task, buddy Nehali) / **B** Nehali | Owner + buddy | Low | no date agreed | README@main, commit e0ec110 | none |

Updates to existing tasks (no new row needed):
| # | Task | Proposed change | Source |
|---|---|---|---|
| U1 | [GPU research](https://app.notion.com/p/434a15769551810d9b57c3b39f675ebd) | add a due date (lead decides; Wosheng said "next meeting", maybe Wednesday, no date agreed) | 11 Dec @ 01:39:05 |
| U2 | [MiniCPM in orchestrator](https://app.notion.com/p/434a1576955181158526ed6c7dbb5f71) | add a due date (lead decides); note the MiniCPM connection code stays unmerged until the environment is chosen | 11 Dec @ 00:55:37 |
| U3 | [OmniGraph task](https://app.notion.com/p/40ba1576955180b4856ece98d0fbcc38) | set one Owner (Ganesh or Sumukhi: lead decides); Ganesh already assignee | 11 Dec @ 01:33:21 |
| U4 | [Deploy the model in the MVP phase](https://app.notion.com/p/376a1576955180b6bac0de572f3bf176) | lead decides: archive or rewrite (called "an old path", 11 Dec @ 01:37:17) | 11 Dec @ 01:37:17 |

Reply with the rows to create, e.g. `1A, 2B, 3 skip, 4 edit: due 22 Dec`.

```json
[
{"id":"T-2026-12-17-01","kind":"new_task","name":{"text":"Split PR #30 into reviewable PRs and add a pytest config with a CI test run","origin":"agent"},
 "description":{"text":"PR #30 adds FloRouter and FloBench in 177 files against main. Split into reviewable PRs (router core, benchmark, deploy files), add pytest config and a CI test run, name one reviewer. PR: https://github.com/FlolabsInnovationsGroup/multi-modal-perception/pull/30","origin":"agent"},
 "owner_candidates":[{"person":"Ahsan Yasin","notion_user":"user://3a2d872b-594c-819b-9740-0002a55d630d","why":"author of PR #30 and #28","sources":["GH PR #30 17 Dec"]}],
 "assignees":[],"priority":"High","due":null,"due_origin":"none","blocked_by":[],"acceptance":"smaller PRs open, CI shows tests passing, one reviewer named","possible_duplicate":null,"confidence":"medium","suspicious":false},
{"id":"T-2026-12-17-02","kind":"new_task","name":{"text":"Resolve PR #26: rebase onto main or close as superseded","origin":"agent"},
 "description":{"text":"PR #26 conflicts with main and overlaps merged PR #25 and #27; automated review (11 Dec) calls it superseded by api/service_auth.py. Rebase keeping only what is new, or close with a note. PR: https://github.com/FlolabsInnovationsGroup/multi-modal-perception/pull/26","origin":"agent"},
 "owner_candidates":[{"person":"Arsema Mandefro Zegeye","notion_user":"user://2a1d872b-594c-819a-a665-0002eaf38973","why":"author of #26 and #25; note lead asked her to keep to 3 tasks (11 Dec @ 00:56:15)","sources":["GH PR #26"]},{"person":"Nehali Das","notion_user":"user://3a8d872b-594c-81ef-87f1-0002c3c23b9b","why":"assignee on deploy work; owns no In Progress task","sources":["Notion 17 Dec"]}],
 "assignees":[],"priority":"Medium","due":null,"due_origin":"none","blocked_by":[],"acceptance":"merged with tests passing, or closed with a comment","possible_duplicate":null,"confidence":"high","suspicious":false},
{"id":"T-2026-12-17-03","kind":"new_task","name":{"text":"Add offline tests for /transcribe and /synthesize","origin":"agent"},
 "description":{"text":"PR #24 merged 8 Dec without tests; main has only tests/test_legacy_routes.py and tests/test_service_auth.py. Add offline tests (mock the speech provider), including the service key check.","origin":"agent"},
 "owner_candidates":[{"person":"Ofon Ignatius","notion_user":"user://332d872b-594c-81b6-ad8b-0002f5aae5b7","why":"wrote the endpoints (PR #24); Owner of 1 Not Started task","sources":["GH PR #24"]},{"person":"Nehali Das","notion_user":"user://3a8d872b-594c-81ef-87f1-0002c3c23b9b","why":"small scoped task; assignee on API-keys task","sources":["Notion 17 Dec"]}],
 "assignees":[],"priority":"Medium","due":null,"due_origin":"none","blocked_by":[],"acceptance":"merged PR; tests pass offline in CI","possible_duplicate":null,"confidence":"high","suspicious":false},
{"id":"T-2026-12-17-04","kind":"new_task","name":{"text":"Smoke-test the EC2 auto-deploy from main","origin":"agent"},
 "description":{"text":"PR #25 replaced the ECS deploy with EC2 via SSM. Show one real deploy: merge to main, GET /health returns 200 and one authenticated /process request answers. Arsema reported remaining conflicts with FloBrain deploys on 11 Dec.","origin":"agent"},
 "owner_candidates":[{"person":"Arsema Mandefro Zegeye","notion_user":"user://2a1d872b-594c-819a-a665-0002eaf38973","why":"author of #25","sources":["GH PR #25"]},{"person":"Nehali Das","notion_user":"user://3a8d872b-594c-81ef-87f1-0002c3c23b9b","why":"assignee on deploy work","sources":["Notion 17 Dec"]}],
 "assignees":[],"priority":"Medium","due":null,"due_origin":"none","blocked_by":[],"acceptance":"recorded /health 200 and one /process response from EC2","possible_duplicate":null,"confidence":"high","suspicious":false},
{"id":"T-2026-12-17-05","kind":"new_task","name":{"text":"Fix README: /transcribe path conflict and V0 to V5 status","origin":"agent"},
 "description":{"text":"README@main lists provider paths /invoke, /transcribe, /validate in the auth section, while commit e0ec110 says the speech /transcribe shares its path with a provider route. Check against the code, correct the README, add a status line per V0 to V5. Code not read by the agent: unverified.","origin":"agent"},
 "owner_candidates":[{"person":"Matta Ganesh","notion_user":"user://401d872b-594c-8149-916c-000220cc8228","why":"newcomer; good first task","sources":["memory/team.md"]},{"person":"Nehali Das","notion_user":"user://3a8d872b-594c-81ef-87f1-0002c3c23b9b","why":"buddy","sources":["memory/team.md"]}],
 "assignees":[],"priority":"Low","due":null,"due_origin":"none","blocked_by":[],"acceptance":"merged README PR reviewed by the lead","possible_duplicate":null,"confidence":"medium","suspicious":false}
]
```

## Proposed memory changes (laptop agent applies via PR; not applied here)
```markdown
### M-2026-12-17-01 → memory/project-state.md
+ Status 17 Dec: main unchanged since 9 Dec (2cb539c). FloRouter/FloBench only in PR #30 (open, 177 files). MiniCPM GPU environment not chosen (11 Dec @ 01:40:46). No milestone agreed. Source: weekly brief 2026-12-17.
### M-2026-12-17-02 → memory/decisions.md
+ D-004 | 2026-12-11 | Write MiniCPM connection code as a PR, keep it unmerged until the GPU environment is chosen | Mani @ 00:55:37 | proposed
+ D-005 | 2026-12-11 | Wosheng's research decides the GPU environment; pick a workable one quickly, it need not be perfect | Mani @ 01:38:19, @ 00:28:49 | proposed
### M-2026-12-17-03 → memory/blockers.md
+ B-003 | MiniCPM GPU environment undecided (Jarvis login block, support email unanswered) | first seen 2026-12-11 | source 11 Dec @ 01:40:46 | open (one sighting so far: add on a second sighting)
```
