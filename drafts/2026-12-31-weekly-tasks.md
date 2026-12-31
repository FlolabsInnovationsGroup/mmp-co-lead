# Draft tasks from weekly prep 2026-12-31 (nothing written to Notion; needs the lead's yes)

Reply with e.g. `1A, 2A, 3 skip, 4 edit: ...`. Assignees: Owner plus all contributors (preferences 2026-12-12). Due dates are agent suggestions; nobody stated any.

| # | Action | Task | Owner (pick) | Assignees | Priority | Due | Source |
|---|---|---|---|---|---|---|---|
| 1 | create | Add rollback and a test gate to the deploy workflow, then one watched deploy | **A** Wosheng Deng / **B** Arsema | Owner + the other | High | 8 Jan 2027 (suggested) | deploy.yml@2ab7613, PR #45 |
| 2 | create | Finish HTTPS and DNS for the multimodal service | **A** Arsema / **B** Atankeu Natanahel | Owner + the other | High | 8 Jan 2027 (suggested) | meeting 25 Dec @ 00:17:43 |
| 3 | create | Land real errors for failed AI answers as a small PR on current main | **A** Ahsan Yasin / **B** Nehali Das | Owner + the other | Medium | none agreed | PR #44 body, README |
| 4 | create | Refresh FloRouter scores and bind compose to a private network | **A** Atankeu Natanahel / **B** Ahsan Yasin | Atankeu, Ahsan | High | 3 Jan 2027 (suggested, scores expire about then) | PR #30 body |
| 5 | update | Add Anthropic and Grok: add one real /synthesize call and OpenAI key fix; set due date | **A** Nehali Das / **B** Ofon Ignatius (current) | Nehali, Ofon | High | 5 Jan 2027 (suggested, shutdown 6 Jan) | PR #37, meeting 25 Dec @ 00:21:49 |
| 6 | update | GPU environment research: add due date | Wosheng Deng (current Owner) | Wosheng, Atankeu | High | none agreed | meeting 18 Dec @ 00:37:40 |

Possible duplicate for row 1: [Deploy the model in the MVP phase](https://app.notion.com/p/376a1576955180b6bac0de572f3bf176) (no Owner). Row 4 is partly related to [Compare OpenRouter Auto Router with FloRouter](https://app.notion.com/p/43ba157695518110915ccf2492346f83).

```json
[
{"id":"T-2026-12-31-01","kind":"new_task","name":{"text":"Add rollback and a test gate to the deploy workflow, then one watched deploy","origin":"agent"},
 "description":{"text":"deploy.yml runs on every push to main, has a health check but no rollback, and does not wait for tests (tests.yml runs in parallel). PR 45 and 47 say merging deploys automatically. Source: deploy.yml and tests.yml on main 2ab7613.","origin":"agent","quotes":[]},
 "owner_candidates":[{"person":"Wosheng Deng","notion_user":"user://363d872b-594c-81e5-881b-0002c3679a8b","why":"deploy pipeline task (Notion 16 Oct, unverified by PR)","sources":["https://app.notion.com/p/3eda157695518018a13bc7d806d742f2"]},{"person":"Arsema Mandefro Zegeye","notion_user":"user://2a1d872b-594c-819a-a665-0002eaf38973","why":"author of deploy PRs 21 and 26; 1 task in progress as Owner","sources":["https://github.com/FlolabsInnovationsGroup/multi-modal-perception/pull/21"]}],
 "assignees":[],"priority":"High","due":"2027-01-08","due_origin":"suggested by agent","blocked_by":[],
 "acceptance":"Failed health check restores previous commit; tests must pass before deploy; one watched deploy linked","possible_duplicate":"https://app.notion.com/p/376a1576955180b6bac0de572f3bf176","confidence":"medium","suspicious":false},
{"id":"T-2026-12-31-02","kind":"new_task","name":{"text":"Finish HTTPS and DNS for the multimodal service","origin":"agent"},
 "description":{"text":"The backend integration waits for the HTTPS URL; DNS access request had no reply for about 3 hours on 25 Dec.","origin":"agent","quotes":[{"text":"I'm just waiting for the HTTPS to be configuration to be completed, so I can update the URL.","origin":"verbatim","source":"pm/multi-modal-perception/2026/2026-12-25_1834utc_multi-modal-perception-team-meeting_3fe59b55 @ 00:17:43","speaker":"SAQLAIN AHMED"}]},
 "owner_candidates":[{"person":"Arsema Mandefro Zegeye","notion_user":"user://2a1d872b-594c-819a-a665-0002eaf38973","why":"deploy work; the helper named in the meeting may be her (spelling unclear, unverified)","sources":["meeting 3fe59b55 @ 00:18:09"]},{"person":"Atankeu Natanahel","notion_user":"user://af1d1150-a028-49b0-b41a-fba9a63dad68","why":"named among DevOps contacts @ 00:19:16 (names garbled, unverified)","sources":["meeting 3fe59b55 @ 00:19:16"]}],
 "assignees":[],"priority":"High","due":"2027-01-08","due_origin":"suggested by agent","blocked_by":[],
 "acceptance":"HTTPS URL answers /health; URL given to the backend","possible_duplicate":null,"confidence":"low","suspicious":false},
{"id":"T-2026-12-31-03","kind":"new_task","name":{"text":"Land real errors for failed AI answers as a small PR on current main","origin":"agent"},
 "description":{"text":"README lists echo with 200 on provider failure as a known risk. Draft PR 44 returns 502, 503 or 504 instead, but conflicts with main in 7 files and needs the lead and backend owner to approve the error shape.","origin":"agent","quotes":[]},
 "owner_candidates":[{"person":"Ahsan Yasin","notion_user":"user://3a2d872b-594c-819b-9740-0002a55d630d","why":"author of PR 44; holds 1 In Progress and 2 Not Started tasks","sources":["https://github.com/FlolabsInnovationsGroup/multi-modal-perception/pull/44"]},{"person":"Nehali Das","notion_user":"user://3a8d872b-594c-81ef-87f1-0002c3c23b9b","why":"provider work (meeting 25 Dec @ 00:21:49)","sources":["meeting 3fe59b55 @ 00:21:49"]}],
 "assignees":[],"priority":"Medium","due":null,"due_origin":"none","blocked_by":[],
 "acceptance":"PR with test merged: failure returns an error status; README risk line removed","possible_duplicate":null,"confidence":"medium","suspicious":false},
{"id":"T-2026-12-31-04","kind":"new_task","name":{"text":"Refresh FloRouter scores and bind compose to a private network","origin":"agent"},
 "description":{"text":"Score table expires 30 days after 4 Dec (PR 30 body); compose publishes port 8080 on all interfaces (PR 30 automated review, from last week's brief; not re-read).","origin":"agent","quotes":[]},
 "owner_candidates":[{"person":"Atankeu Natanahel","notion_user":"user://af1d1150-a028-49b0-b41a-fba9a63dad68","why":"good first task, no code task yet; buddy Ahsan","sources":["meeting 24624988 @ 00:35:22"]},{"person":"Ahsan Yasin","notion_user":"user://3a2d872b-594c-819b-9740-0002a55d630d","why":"wrote FloRouter (PR 30); possibly away, unverified","sources":["https://github.com/FlolabsInnovationsGroup/multi-modal-perception/pull/30"]}],
 "assignees":["Atankeu Natanahel","Ahsan Yasin"],"priority":"High","due":"2027-01-03","due_origin":"suggested by agent","blocked_by":[],
 "acceptance":"FloBench re-run, new table merged, compose not public","possible_duplicate":"https://app.notion.com/p/43ba157695518110915ccf2492346f83 (partly related)","confidence":"medium","suspicious":false},
{"id":"T-2026-12-31-05","kind":"update_task","name":{"text":"Add Anthropic and Grok to Multimodal service, one real call per provider","origin":"verbatim"},
 "description":{"text":"Add: one real /synthesize call with a working company key before 6 Jan 2027 (PR 37); fix the invalid OpenAI key; Grok keys not yet received. Anthropic live test passed on 25 Dec.","origin":"agent","quotes":[{"text":"live testing was successful only for Anthropic. For OpenAI, I, like, it showed me an invalid key","origin":"verbatim","source":"meeting 3fe59b55 @ 00:21:49","speaker":"Nehali Das"}]},
 "owner_candidates":[{"person":"Nehali Das","notion_user":"user://3a8d872b-594c-81ef-87f1-0002c3c23b9b","why":"holds branch and tests; 25 to 30 h/week this month (@ 00:25:12)","sources":["meeting 3fe59b55"]},{"person":"Ofon Ignatius","notion_user":"user://332d872b-594c-81b6-ad8b-0002f5aae5b7","why":"current Owner","sources":["https://app.notion.com/p/430a1576955181d7bf11d4bac606575a"]}],
 "assignees":["Nehali Das","Ofon Ignatius"],"priority":"High","due":"2027-01-05","due_origin":"suggested by agent","blocked_by":[],
 "acceptance":"Recorded real call per provider plus one real /synthesize call","possible_duplicate":null,"confidence":"medium","suspicious":false},
{"id":"T-2026-12-31-06","kind":"update_task","name":{"text":"Research and recommend GPU environment for MiniCPM","origin":"verbatim"},
 "description":{"text":"Add due date; no date agreed so far. PR 43 stays blocked until this is chosen.","origin":"agent","quotes":[]},
 "owner_candidates":[{"person":"Wosheng Deng","notion_user":"user://363d872b-594c-81e5-881b-0002c3679a8b","why":"current Owner (Wosheng sent regrets for the 25 Dec meeting @ 00:08:23)","sources":["https://app.notion.com/p/434a15769551810d9b57c3b39f675ebd"]}],
 "assignees":["Wosheng Deng","Atankeu Natanahel"],"priority":"High","due":null,"due_origin":"none (no date agreed)","blocked_by":[],
 "acceptance":"Recommendation page with chosen environment","possible_duplicate":null,"confidence":"high","suspicious":false}
]
```

## 25 Dec meeting commitments and whether a task exists (PROMISE_NOT_TASKED check)
Source: meeting 3fe59b55 (2026-12-25); names as written in the machine transcript.
| Commitment | Matching Notion task |
|---|---|
| Ganesh tests OmniGraph 0.18.1 and finishes the evaluation before the next technical meeting @ 00:12:57, 00:13:18 | exists: [Researching and implementing omnigraph](https://app.notion.com/p/40ba1576955180b4856ece98d0fbcc38) (Owner Matta Ganesh) |
| Saqlain updates the URL once HTTPS is done @ 00:17:43 | no task found; row 2 above |
| Ganesh makes videos for the influencer team from next week @ 00:07:18 | outside this team's scope, probably |

## Draft Discord messages (for you to send; not sent)

```
Hi Ahsan! Thanks for PRs 43 and 44. PR 44 now conflicts with main in 7 files. Could you rebase it, or split the real-errors part into a small PR, so we can review it? https://github.com/FlolabsInnovationsGroup/multi-modal-perception/pull/44
```

```
Hi Arsema! On 25 Dec the backend was waiting on DNS access for the multimodal HTTPS setup. Is that sorted, or is something blocking you that I can help with?
```
