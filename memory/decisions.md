# Decision log

Append-only. Never edit or delete an entry: to change a decision, add a new one and set
`superseded_by` on the old one. Only `confirmed` entries count as decisions.

| ID | Date | Decision | Stated by | Source | Status | Superseded by |
|---|---|---|---|---|---|---|
| D-001 | 2026-10-02 | Provider integration goes OpenAI first, then Anthropic and Google with the same structure | team | lead page §1 (2 Oct meeting) | proposed (confirm) | |
| D-002 | 2026-10-02 | Multimodal team calls models and validates access; FloBrain backend owns login and key storage | team | lead page §1 | proposed (confirm) | |
| D-003 | 2026-10-02 | Test each component before building the orchestrator | team | lead page §1 | proposed (confirm) | |
| D-004 | 2026-12-18 | The rules for choosing an LLM live inside FloRouter; FloBench is a separate component | Ahsan Yasin, asked by Mani Basir | pm/multi-modal-perception/2026/2026-12-18_1834utc_multi-modal-perception-team-meeting_24624988 @ 00:47:27 (asked @ 00:45:01) | confirmed (lead, 2026-12-20) | |
| D-005 | 2026-12-18 | Each model or provider API key gets a limited budget: about 5 dollars for testing, more once users arrive | John Hazlewood, agreed by Mani Basir | same meeting @ 00:25:42 (agreed @ 00:27:32) | confirmed (lead, 2026-12-20) | |
| D-006 | 2026-12-18 | FloBrain offers an auto mode (FloRouter picks the model) plus manual model choice | Mani Basir | same meeting @ 01:16:06 | confirmed (lead, 2026-12-20) | |
| D-007 | 2026-12-18 | Plug in OpenRouter and test it against FloRouter; use whichever is better until FloRouter catches up | John Hazlewood, Ahsan Yasin agreed | same meeting @ 01:32:40 (agreed @ 01:40:28) | proposed (lead keeps it open until the comparison task has a result, 2026-12-20) | |
