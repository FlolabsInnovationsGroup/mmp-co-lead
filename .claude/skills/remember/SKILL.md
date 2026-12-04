---
name: remember
description: Save something the lead wants remembered (a preference, a decision, a fact about a team member's availability or skills, a recurring blocker) into the right memory file.
argument-hint: "<what to remember>"
disable-model-invocation: true
---

# /remember $ARGUMENTS

1. Decide the file:
   | It is… | File |
   |---|---|
   | How the lead wants you to work (thresholds, tone, priorities, dismissed flags) | `memory/preferences.md` |
   | A decision | `memory/decisions.md` (new `D-` id, status `confirmed`, source = "lead, <date>") |
   | Availability, skills shown, Discord handle, time zone, "do not assign" | `memory/team.md` |
   | A blocker that keeps coming back | `memory/blockers.md` |
   | Milestone or goal change | `memory/project-state.md` |
2. Show the exact lines you will add or change. The guard asks the lead to approve the edit.
3. Facts about people stay factual and work-related. Refuse to store health details, personal opinions
   about character, or performance ratings; suggest a neutral wording instead.
4. If the lead also wants it in the roster sheet's Notes column, show the cell text and ask; write it only
   after approval (or give the text to paste).
5. End routine (memory changes → proposal PR).
