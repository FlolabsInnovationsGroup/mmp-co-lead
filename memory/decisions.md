# Decision log

Append-only. Never edit or delete an entry: to change a decision, add a new one and set
`superseded_by` on the old one. Only `confirmed` entries count as decisions.

| ID | Date | Decision | Stated by | Source | Status | Superseded by |
|---|---|---|---|---|---|---|
| D-001 | 2026-10-02 | Provider integration goes OpenAI first, then Anthropic and Google with the same structure | team | lead page §1 (2 Oct meeting) | proposed (confirm) | |
| D-002 | 2026-10-02 | Multimodal team calls models and validates access; FloBrain backend owns login and key storage | team | lead page §1 | proposed (confirm) | |
| D-003 | 2026-10-02 | Test each component before building the orchestrator | team | lead page §1 | proposed (confirm) | |
