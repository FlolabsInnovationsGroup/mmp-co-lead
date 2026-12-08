# Agenda top sections: proposal 2026-12-08

Status: waiting for the lead's approval. Nothing written to Notion.
Page: https://app.notion.com/p/42ca15769551812f8906f6d611f8e96d
Placement: at the very top of the page, before the "Meeting:" line. Everything below stays as it is.
Sources: Notion project page (edited 23 Oct), System Requirements (21 Aug), V2 documents index (2 Oct), Delivery plan (28 Sep), all read 2026-12-08; product repo main at commit 158491c (8 Dec 2026), read 2026-12-08 (main.py checked by the co-lead, the rest by the repo-tracker subagent).

## Block to insert

## 0. What is Multimodal Perception?

**In one sentence:** Multimodal Perception is the part of FloBrain that lets it understand people through more than typed text: text, voice, images, video, and later FloBrain's memory and data from other systems. It also picks the right AI model for each request.

**What we build.** A separate AI service that FloBrain calls whenever it needs to understand an input. Inside it:
- connections to AI providers (OpenAI first, then Anthropic, Google and others);
- our own open-source models running on a GPU server (MiniCPM on Jarvis);
- an orchestrator that chooses the best model for each request;
- the deployment that runs the service on AWS.

**Who does what.** FloBrain's backend handles sign-in and stores users' API keys. Our team calls the models, checks that a key works, and returns safe errors and usage numbers.

**The plan, step by step (roadmap V0 to V5):**

| Version | The user can send | The system can |
|---|---|---|
| V0 | Text | Answer general questions (web-search topics) |
| V1 | Text + a photo | Understand what is in the photo |
| V2 | Voice, text, photo, video | Understand real-time video; answer in text or voice |
| V3 | All of the above + FloBrain memory | Use the user's memory as context; translate audio |
| V4 | All of the above + data from other systems | Work with outside data |
| V5 | All of the above | Take actions with a robot |

**Where it ends (the goal):** at V5, FloBrain can see, hear and understand the user in real time, translate speech, remember context, use outside data, and act in the physical world through robots.

Note for newcomers: "V2" in the "Full documents of the project V2" means the provider and own-API-key package, not roadmap V2 above.

## 0.1 Where we are now

Based only on the code on the main branch (commit 158491c, 8 Dec 2026). Updated after new work is merged into main, with the lead's approval.

**Stage:** V0 is mostly done, and the voice part of V2 has started. Images (V1), video, memory and model choice are not on main yet.

**What the service can do today:**

| Feature | What it does | Model |
|---|---|---|
| Text questions (/process, /openAI) | Answers a text question | OpenAI gpt-4o-mini |
| Voice questions (same routes) | Turns an uploaded recording into text, then answers it | OpenAI gpt-4o-mini-transcribe, then gpt-4o-mini |
| Speech to text (/transcribe) | Returns the text of a recording (up to 25 MB) | OpenAI gpt-4o-mini-transcribe |
| Text to speech (/synthesize) | Returns spoken audio (WAV) for up to 4,096 characters | OpenAI gpt-4o-mini-tts |
| Health check (/health) | Shows the service is running | none |

**How it runs:** every push to main deploys automatically to an AWS EC2 server (added 8 Dec, PR #25). A Dockerfile also exists.

**Recently finished:** speech endpoints (PR #24, merged 8 Dec), AWS deployment (PR #25, merged 8 Dec).

**Not on main yet:**
- Image and video understanding (V1, V2).
- MiniCPM in the service: it runs only in separate test scripts (food photo and calorie tests on the Jarvis GPU).
- The orchestrator that picks the best model: being improved by Ahsan, not merge-ready yet (4 Dec meeting @ 00:06:54), no PR.
- Other providers (Anthropic, Google): on the provider-integration-clean branch, no PR yet.
- API key check on requests: PR #26, open.
- Automatic checks and AI review on every PR: PR #21 and PR #20, open.
- Tests for the speech endpoints; text and voice routes have tests with a fake model.
