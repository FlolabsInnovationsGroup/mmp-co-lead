---
name: weekly-plan
description: Weekly planning with the lead before the Friday meeting. Review the weekly brief, approve next tasks and owners, update the lead page, and build the meeting agenda.
disable-model-invocation: true
---

# /weekly-plan

1. Start routine. Read the newest `.state/briefs/*-weekly.md`. If it is older than 3 days, run the
   `weekly-prep` skill now (laptop mode).
2. Present, in this order, and wait for the lead after each step:
   a. **Milestone check**: proven vs claimed progress. Ask: "Is the milestone still right?" If the lead
      changes it, propose the edit to `memory/project-state.md`.
   b. **Flags** (max 5): for each, propose an action: follow up, re-scope, re-assign, close, or dismiss
      (dismissed flags go to `memory/preferences.md` → Dismissed flags).
   c. **Suggested next tasks** as a preview table (draft schema). The lead picks rows and owners.
3. Write approved tasks and changes to Notion (the guard asks for each write).
4. Update the lead page sections 1, 2, 3, 5, 6 with the `update-lead-page` skill.
5. **Agenda**: use the `flolabs-team-meeting-agenda` skill to build Friday's agenda from the weekly brief
   and the decisions just made. It saves to Notion only after the lead approves. Put the agenda link
   in lead page section 7.
6. Draft Discord messages for people who got new tasks or have open flags (`/followups` format).
7. End routine (memory changes → proposal PR).
