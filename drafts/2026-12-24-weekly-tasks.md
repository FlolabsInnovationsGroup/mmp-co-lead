# Draft tasks from weekly prep 2026-12-24 (nothing written to Notion; needs the lead's yes)

Preview (max 8 rows). Reply with e.g. `1A, 2A, 3 skip, 4 edit: ...`. Assignees: Owner plus all contributors (preferences 2026-12-12). Due dates are agent suggestions; nobody stated any.

| # | Action | Task | Owner (pick) | Assignees | Priority | Due | Source |
|---|---|---|---|---|---|---|---|
| 1 | create | Fix the deploy path: AWS login, health check, rollback, one watched deploy | **A** Wosheng Deng / **B** Arsema | Owner + the other | High | 8 Jan 2027 (suggested) | PR #31, PR #37, deploy.yml@a3d8d2e |
| 2 | update | Set up automatic review of every PR to main: add "tests required on main" | **A** Arsema / **B** Jack LaMaina | Arsema, Jack LaMaina | High | 31 Dec (suggested; task already overdue since 20 Nov) | PR #39, README |
| 3 | create | Return an error instead of echo with 200 when chat fails | **A** Ofon Ignatius / **B** Nehali Das | Owner + the other | Medium | none agreed | README@a3d8d2e, PR #37 review |
| 4 | update | Add Anthropic and Grok: set due date, confirm Owner | **A** Nehali Das / **B** Ofon Ignatius (current) | Nehali, Ofon | Medium | 8 Jan 2027 (suggested) | meeting 18 Dec @ 00:40:51 |
| 5 | create | Refresh FloRouter scores and close compose findings | **A** Atankeu Natanahel / **B** Ahsan Yasin | Atankeu, Ahsan | High | 31 Dec (suggested, score table expires about 3 Jan) | README, PR #30 |
| 6 | update | GPU environment research: add due date | Wosheng Deng (current Owner) | Wosheng, Atankeu | High | next meeting (stated "next meeting", date unknown) | meeting @ 00:37:40 |

```json
[
{"id":"T-2026-12-24-01","kind":"new_task","name":{"text":"Fix the deploy path: AWS login, health check, rollback, one watched deploy","origin":"agent"},
 "description":{"text":"Deploy login step fails today (PR #31 text); deploy.yml has no rollback and does not wait for tests. Source: PR 31, PR 37, deploy.yml on main a3d8d2e.","origin":"agent","quotes":[]},
 "owner_candidates":[{"person":"Wosheng Deng","notion_user":"user://363d872b-594c-81e5-881b-0002c3679a8b","why":"owns the Jarvis/GitHub deploy pipeline task (Notion, 16 Oct, unverified by PR)","sources":["https://app.notion.com/p/3eda157695518018a13bc7d806d742f2"]},{"person":"Arsema Mandefro Zegeye","notion_user":"user://2a1d872b-594c-819a-a665-0002eaf38973","why":"deploy tasks and PR #21 and #26 author; 1 task in progress as Owner","sources":["https://github.com/FlolabsInnovationsGroup/multi-modal-perception/pull/21"]}],
 "assignees":[],"priority":"High","due":"2027-01-08","due_origin":"suggested by agent","blocked_by":[],
 "acceptance":"Watched deploy of main succeeds; failed health check restores previous commit","possible_duplicate":"https://app.notion.com/p/376a1576955180b6bac0de572f3bf176 (Deploy the model in the MVP phase, no Owner)","confidence":"medium","suspicious":false},
{"id":"T-2026-12-24-02","kind":"update_task","name":{"text":"Set up automatic review of every PR to main in MMP repo","origin":"verbatim"},
 "description":{"text":"Add: make the offline tests workflow a required check on main and link one green run.","origin":"agent","quotes":[]},
 "owner_candidates":[{"person":"Arsema Mandefro Zegeye","notion_user":"user://2a1d872b-594c-819a-a665-0002eaf38973","why":"current Owner; author of PR #21","sources":["https://app.notion.com/p/417a1576955181daa056cc0aec569f9b"]},{"person":"Jack LaMaina","notion_user":"user://3fbd872b-594c-810d-afe5-0002102f8b97","why":"current assignee","sources":["https://app.notion.com/p/417a1576955181daa056cc0aec569f9b"]}],
 "assignees":["Arsema","Jack LaMaina"],"priority":"High","due":"2026-12-31","due_origin":"suggested by agent","blocked_by":[],
 "acceptance":"Branch rule requires tests; one green run linked","possible_duplicate":null,"confidence":"medium","suspicious":false},
{"id":"T-2026-12-24-03","kind":"new_task","name":{"text":"Return an error instead of echoing input with status 200 when chat fails","origin":"agent"},
 "description":{"text":"README lists echo on provider failure as a known risk; AGENTS.md says no echo fallback. Needs backend owner's wanted error shape first. Source: README@a3d8d2e, PR 37 review.","origin":"agent","quotes":[]},
 "owner_candidates":[{"person":"Ofon Ignatius","notion_user":"user://332d872b-594c-81b6-ad8b-0002f5aae5b7","why":"worked on /process style endpoints (Notion 16 Oct, unverified)","sources":["https://app.notion.com/p/361a15769551801795d6e99a063e7a78"]},{"person":"Nehali Das","notion_user":"user://3a8d872b-594c-81ef-87f1-0002c3c23b9b","why":"provider integration branch (meeting 18 Dec @ 00:22:09)","sources":["pm/multi-modal-perception/2026/2026-12-18_1834utc_multi-modal-perception-team-meeting_24624988 @ 00:22:09"]}],
 "assignees":[],"priority":"Medium","due":null,"due_origin":"none","blocked_by":[],
 "acceptance":"PR with test: failure returns an error status","possible_duplicate":null,"confidence":"medium","suspicious":false},
{"id":"T-2026-12-24-04","kind":"update_task","name":{"text":"Add Anthropic and Grok to Multimodal service, one real call per provider","origin":"verbatim"},
 "description":{"text":"Add due date; Nehali now has keys and an unpushed branch.","origin":"agent","quotes":[{"text":"I've added credit to our OpenAI's account, and I've shared that API key with Mani, and… Nehali","origin":"verbatim","source":"pm/multi-modal-perception/2026/2026-12-18_1834utc_multi-modal-perception-team-meeting_24624988 @ 00:40:51","speaker":"ASH (speaker as written in transcript)"}]},
 "owner_candidates":[{"person":"Nehali Das","notion_user":"user://3a8d872b-594c-81ef-87f1-0002c3c23b9b","why":"holds the branch and keys","sources":["meeting @ 00:22:03"]},{"person":"Ofon Ignatius","notion_user":"user://332d872b-594c-81b6-ad8b-0002f5aae5b7","why":"current Owner","sources":["https://app.notion.com/p/430a1576955181d7bf11d4bac606575a"]}],
 "assignees":["Nehali Das","Ofon Ignatius"],"priority":"Medium","due":"2027-01-08","due_origin":"suggested by agent","blocked_by":[],
 "acceptance":"Merged PR plus one recorded real call per provider","possible_duplicate":null,"confidence":"medium","suspicious":false},
{"id":"T-2026-12-24-05","kind":"new_task","name":{"text":"Refresh FloRouter scores and close compose findings","origin":"agent"},
 "description":{"text":"Score table expires 30 days after 4 Dec (README, PR 30); compose publishes port 8080 on all interfaces (PR 30 automated review).","origin":"agent","quotes":[]},
 "owner_candidates":[{"person":"Atankeu Natanahel","notion_user":"user://af1d1150-a028-49b0-b41a-fba9a63dad68","why":"good first task, no code task yet (meeting @ 00:35:22); buddy Ahsan","sources":["meeting @ 00:35:22"]},{"person":"Ahsan Yasin","notion_user":"user://3a2d872b-594c-819b-9740-0002a55d630d","why":"wrote FloRouter (PR #30); possibly away for exams, unverified","sources":["https://github.com/FlolabsInnovationsGroup/multi-modal-perception/pull/30"]}],
 "assignees":[],"priority":"High","due":"2026-12-31","due_origin":"suggested by agent","blocked_by":[],
 "acceptance":"FloBench re-run, new table merged, compose not public","possible_duplicate":"https://app.notion.com/p/43ba157695518110915ccf2492346f83 (partly related)","confidence":"medium","suspicious":false},
{"id":"T-2026-12-24-06","kind":"update_task","name":{"text":"Research and recommend GPU environment for MiniCPM","origin":"verbatim"},
 "description":{"text":"Add due date: a recommendation was asked for at the next meeting.","origin":"agent","quotes":[{"text":"you need to tell me… just tell me, till in the next meeting.","origin":"verbatim","source":"meeting 24624988 @ 00:37:40","speaker":"Mani"}]},
 "owner_candidates":[{"person":"Wosheng Deng","notion_user":"user://363d872b-594c-81e5-881b-0002c3679a8b","why":"current Owner","sources":["https://app.notion.com/p/434a15769551810d9b57c3b39f675ebd"]}],
 "assignees":["Wosheng Deng","Atankeu Natanahel"],"priority":"High","due":null,"due_origin":"none (no date agreed)","blocked_by":[],
 "acceptance":"Recommendation page with chosen environment","possible_duplicate":null,"confidence":"high","suspicious":false}
]
```

## 18 Dec commitments and whether a task exists (PROMISE_NOT_TASKED check)
Source: meeting 24624988 (2026-12-18), analyst report; names as written, unresolved speakers marked.
| Commitment | Matching Notion task |
|---|---|
| Mani assigns Atankeu to MiniCPM environment task | exists: GPU research (Atankeu is assignee) |
| Mani assigns Jack to MiniCPM task | exists: Add MiniCPM to the orchestrator (Jack assignee) |
| Ash integrates OpenRouter and compares with FloRouter | exists: Compare OpenRouter Auto Router with FloRouter |
| Ash changes UI to show LLM fit and cost, presents next meeting @ 01:01:42 | **no task found** |
| Ash tells Muhammad to raise OpenAI credits @ 00:28:37 | none needed (credit later said added @ 00:40:51, unverified) |
| Nehali tests provider branch, contacts Goofone/Kyle @ 00:22:03, 00:30:37 | covered by task 4 above (partly) |
| Ganesh and Aysenur finish OmniGraph research this week @ 00:33:49 | exists: Researching and implementing omnigraph |
| Jack posts a roadmap of small steps for MiniCPM @ 01:13:25 | no task found (could be a sub-step) |
| Test FloRouter and user-key changes on AWS, owner unassigned @ 00:42:43 | **no owner, no task found** |

## Draft Discord messages (for you to send; not sent)

```json
{"to":"Ahsan Yasin","discord":"TBD (not in team.md)","reason_flag":"OVERDUE","text":"Hi Ahsan! The pose-to-event prototype task was due 22 Dec. Is it still on your plate with your exams, or should we hand it to someone? Link: https://app.notion.com/p/438a157695518130a395e18857c88f62","sources":["https://app.notion.com/p/438a157695518130a395e18857c88f62","snapshot 2026-12-24"]}
{"to":"Jack LaMaina","discord":"TBD (not in team.md)","reason_flag":"PR_WAITING_ON_LEAD","text":"Hi Jack! Thanks for the MiniCPM bridge in PR 38. The automated review asks what happens if the MINICPM settings are empty. Could you check that case and reply on the PR? https://github.com/FlolabsInnovationsGroup/multi-modal-perception/pull/38","sources":["PR #38"]}
```
