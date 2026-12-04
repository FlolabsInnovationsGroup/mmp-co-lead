# Project state: Multimodal Perception

Curated summary, rewritten at weekly planning (with approval). Live systems beat this file.
Seeded 2026-12-01 from the lead page (content dated 16 Oct). **Re-check everything at the first /weekly-plan.**

## Goal
A separate, modular AI service that FloBrain calls to understand text, images and voice, and to pick the right
model per request; later also for CAIPO and robotics. (source: lead page §1, project page)

## Roadmap
| Version | Capability | Status (proof) |
|---|---|---|
| V0 | Text input, web-search topics, text response | unverified |
| V1 | Image understanding | unverified |
| V2 | Voice, video, text/audio responses | unverified |
| V3 | Memory context, audio inputs, translation | not started |
| V4 | External-system data | not started |
| V5 | Robotic actions | not started |

## Current milestone
- Name: **TBD: confirm at first /weekly-plan.** Candidate from the 16 Oct agenda: "one end-to-end demo:
  FloBrain → multimodal service → model → back".
- Proof required: TBD
- Target date: not agreed

## Workstreams (as of 16 Oct, unverified)
| Workstream | Owner | Notes |
|---|---|---|
| Provider integration (OpenAI first, then Anthropic, Google, Grok) | TBD (9 assignees on the task) | V2 requirements written, review pending |
| MiniCPM model service on Jarvis GPU | Wosheng Deng | needs endpoint + health check + one request/result |
| Deployment pipeline (GitHub → AWS) | TBD (3 assignees) | credential configuration confusion noted 2 Oct |
| Token usage in /process | TBD | On Hold |
| Orchestrator (model selection) | Ahsan Yasin | should wait for provider + MiniCPM tests |
| Omnigraph research | Sumukhi Pandey | |

## Responsibility boundaries (16 Oct agenda, to confirm)
- Multimodal team: provider adapters, provider-access validation, model calls, safe errors, usage metadata.
- FloBrain backend: auth, credential storage, key lifecycle, trusted request context.
