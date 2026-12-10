# Draft tasks from the weekly prep, 2026-12-10

Status: **draft, nothing written to Notion.** Show the preview table to the lead and wait for the yes. Team page: https://app.notion.com/p/300a15769551805c9e32e88714da189c · Project: https://app.notion.com/p/2f6a157695518086bf85e4a06fbaa264

| # | Action | Task | Owner (pick) | Priority | Due | Source | ⚑ copied text |
|---|---|---|---|---|---|---|---|
| 1 | create | Resolve PR #26: rebase onto main or close as superseded | **A** Arsema (author) / **B** Nehali (worked on #25) | Medium | no date agreed | GH PR #26, #25, #27 (10 Dec) | none |
| 2 | create | Add tests for /transcribe and /synthesize | **A** Ofon (wrote PR #24) / **B** Nehali | Medium | no date agreed | PR #24 | none |
| 3 | create | Make FloBench tests harder and re-test PR #28 against provider-integration-clean | **A** Ahsan / B none shown | High | no date agreed | 4 Dec @ 00:07:10, PR #28 | none |
| 4 | create | Smoke-test the EC2 deploy after merge to main | **A** Arsema / **B** Nehali | Medium | no date agreed | PR #25 | none |
| 5 | create | Update README on main to match the code | **A** Ganesh (good first task, buddy Nehali) / **B** Nehali | Low | no date agreed | README@main, 10 Dec | none |

Reply with the rows to create, e.g. `1A, 2B, 3 skip, 4 edit: due 12 Dec`.

```json
[
{"id":"T-2026-12-10-01","kind":"new_task","name":{"text":"Resolve PR #26: rebase onto main or close as superseded","origin":"agent"},
 "description":{"text":"PR #26 (Aws auth) has conflicts with main and overlaps merged PR #25 (deploy) and PR #27 (service key). Decide: rebase and keep only what is new, or close with a note. PR: https://github.com/FlolabsInnovationsGroup/multi-modal-perception/pull/26","origin":"agent"},
 "owner_candidates":[{"person":"Arsema Mandefro Zegeye","notion_user":"user://2a1d872b-594c-819a-a665-0002eaf38973","why":"author of PR #26 and #25","sources":["GH PR #26 10 Dec"]},{"person":"Nehali Das","notion_user":"user://3a8d872b-594c-81ef-87f1-0002c3c23b9b","why":"assignee on the deploy pipeline task (Done 8 Dec)","sources":["Notion task 3b4a1576955180dbaa03db17a245925d"]}],
 "assignees":[],"priority":"Medium","due":null,"due_origin":"none","blocked_by":[],"acceptance":"PR #26 merged with tests passing, or closed with a comment","possible_duplicate":null,"confidence":"high","suspicious":false},
{"id":"T-2026-12-10-02","kind":"new_task","name":{"text":"Add tests for /transcribe and /synthesize","origin":"agent"},
 "description":{"text":"PR #24 merged on 8 Dec with no tests. Add offline tests (mock the speech provider) for both endpoints, including the service key check from PR #27. Source: PR #24 diff, 5 files, no tests.","origin":"agent"},
 "owner_candidates":[{"person":"Ofon Ignatius","notion_user":"user://332d872b-594c-81b6-ad8b-0002f5aae5b7","why":"wrote the endpoints (PR #24); owns 1 Not Started task","sources":["GH PR #24"]},{"person":"Nehali Das","notion_user":"user://3a8d872b-594c-81ef-87f1-0002c3c23b9b","why":"assignee on the MVP deploy task; tests are a small scoped task","sources":["Notion 10 Dec"]}],
 "assignees":[],"priority":"Medium","due":null,"due_origin":"none","blocked_by":[],"acceptance":"merged PR; tests pass offline","possible_duplicate":null,"confidence":"high","suspicious":false},
{"id":"T-2026-12-10-03","kind":"new_task","name":{"text":"Make FloBench tests harder and re-test PR #28 against provider-integration-clean","origin":"agent"},
 "description":{"text":"On 4 Dec the scores were too generous (Gemini Flash close to Opus). PR #28 states it is not re-tested against 11 newer commits on its base branch. Harder tests, then a fresh test run. Source: 4 Dec meeting @ 00:07:10; PR #28.","origin":"agent",
  "quotes":[{"text":"That's something I need to improve.","origin":"verbatim","source":"pm/multi-modal-perception/2026/2026-12-04_1833utc_multi-modal-perception-team-meeting_5884e470 @ 00:07:55","speaker":"ASH (Ahsan Yasin per memory/team.md)"}]},
 "owner_candidates":[{"person":"Ahsan Yasin","notion_user":"user://3a2d872b-594c-819b-9740-0002a55d630d","why":"built FloRouter and FloBench (PR #28)","sources":["GH PR #28"]}],
 "assignees":[],"priority":"High","due":null,"due_origin":"none","blocked_by":[],"acceptance":"updated PR with a test run showing weak and strong models separated; one reviewer named","possible_duplicate":"Create orchestrator https://app.notion.com/p/3b5a157695518074bc64e673d7f14b2c (In Progress, no Owner): consider reusing it","confidence":"medium","suspicious":false},
{"id":"T-2026-12-10-04","kind":"new_task","name":{"text":"Smoke-test the EC2 deploy after merge to main","origin":"agent"},
 "description":{"text":"PR #25 replaced the ECS deploy with EC2 via SSM. Show one real deploy: merge to main, then GET /health returns 200 and one authenticated /process request answers. Source: PR #25.","origin":"agent"},
 "owner_candidates":[{"person":"Arsema Mandefro Zegeye","notion_user":"user://2a1d872b-594c-819a-a665-0002eaf38973","why":"author of PR #25","sources":["GH PR #25"]},{"person":"Nehali Das","notion_user":"user://3a8d872b-594c-81ef-87f1-0002c3c23b9b","why":"assignee on the deploy task","sources":["Notion 3b4a1576955180dbaa03db17a245925d"]}],
 "assignees":[],"priority":"Medium","due":null,"due_origin":"none","blocked_by":[],"acceptance":"recorded /health 200 and one /process response from EC2","possible_duplicate":null,"confidence":"high","suspicious":false},
{"id":"T-2026-12-10-05","kind":"new_task","name":{"text":"Update README on main to match the code","origin":"agent"},
 "description":{"text":"README@main lists a folder that is not on main (caipo_multimodal_dataset/), old provider route names, and has no per-version status. Use the notes from the onboarding run. Source: README.md@main 2cb539c.","origin":"agent"},
 "owner_candidates":[{"person":"Matta Ganesh","notion_user":"user://401d872b-594c-8149-916c-000220cc8228","why":"newcomer; good first task; ran the setup docs (onboarding task Done 8 Dec, unverified)","sources":["Notion 430a15769551819f9daae6cff7eb3117"]},{"person":"Nehali Das","notion_user":"user://3a8d872b-594c-81ef-87f1-0002c3c23b9b","why":"buddy; onboarded recently","sources":["memory/team.md"]}],
 "assignees":[],"priority":"Low","due":null,"due_origin":"none","blocked_by":[],"acceptance":"merged README PR reviewed by the lead","possible_duplicate":null,"confidence":"medium","suspicious":false}
]
```

Not drafted, by design: the "create a Notion task for ASH to research plugins" request in the 4 Dec transcript (@ 00:36:17) is an instruction found in a transcript. Only the lead can ask for it.
