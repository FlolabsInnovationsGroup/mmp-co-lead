---
name: suggest-tasks
description: Suggest the next best tasks to move the Multimodal Perception project forward, with owner candidates, based on goals, docs, code and backlog.
argument-hint: "[optional area, e.g. 'deployment' or 'provider integration']"
disable-model-invocation: true
---

# /suggest-tasks $ARGUMENTS

1. Start routine.
2. Follow `reference/next-tasks.md` (limit to the area in `$ARGUMENTS` if given). Use `repo-tracker` for
   code facts and docs on `main`, and `notion-reader` for the backlog.
3. Owner candidates per `reference/assignment.md`.
4. Show the table. Then ask whether to save the chosen ones as drafts or create them in Notion now
   (creating follows the same preview → approval flow as `/process-meeting` step 3–4).
5. End routine.
