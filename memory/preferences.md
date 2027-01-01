# Lead preferences

Edited by the lead, or by the agent through `/remember` (always with approval).

## The lead
- Name: Mani Basir · Notion user: `user://395d872b-594c-8151-8bf9-0002101462bb` · GitHub: `manibasiir-ux` · Discord: `manibasir`
- Time zone: Asia/Tehran (UTC+03:30, no daylight saving), confirmed by the lead 2026-12-08. Show times in UTC plus Tehran time. Cloud schedules already run on Tehran time.
- Working hours: TBD

## How to brief me
- Daily brief: ≤ 25 lines, "Needs you" first.
- Weekly brief: before Thursday 18:00 UTC.
- Language: English, plain words, tables.
- Discord drafts: always show the full message text in my reply, ready to copy and paste, one fenced code block per message, with no notes inside the block (asked by the lead 2026-12-08).

## Thresholds (override reference/flags.md)
| Flag | Default | Mine |
|---|---|---|
| STALE days | 7 | |
| SILENT_BRANCH days | 7 | |
| PR_WAITING_ON_LEAD days | 2 | |
| PROMISE_NOT_TASKED days | 3 | |
| LONG_HOLD days | 14 | |
| Max flags named per brief | 5 | |
| Max rows per approval batch | 8 | |

## Dismissed flags (do not show again until evidence changes)
| Flag | Item | Dismissed on | Reason |
|---|---|---|---|

## Where to find meeting transcripts (asked by the lead 2026-12-10)
- Always use the `zoom-meeting-connector-R2` connector (the FloLabs Zoom meeting archive) for meetings, summaries and transcripts. Team transcripts are sent there.
- Do not use the Zoom app connectors for this ("Zoom for Claude" or the Zoom plugin), and do not fall back to them: if the R2 connector fails, report meetings as "no data".
- For the team meeting: `list_meetings` with `account: "pm"` and `team: "multi-modal-perception"`, then the summary or transcript of the meeting found (checked 2026-12-10: works, newest meeting 2026-12-04).

## Meetings in scope
- "Multi-modal perception team meeting" (pm/multi-modal-perception)
- "Technical Meeting" (pm/technical)
- "PM Office Meeting" (title confirmed by the lead 2026-12-08). Held on Discord, event link: https://discord.com/events/1201887079433502892/1473753183812583699/1580675471769600000 . It is not in the Zoom archive (checked 2026-12-08), so there is no transcript: report it as "no data", never as "no meeting". Do not put the Discord link in Notion (discord.com is not on the link allowlist).

## Team meeting agenda (asked by the lead 2026-12-08)
- Use ONE agenda page for the team meeting and keep updating it every week. Never create a new agenda page per week.
- The page: https://app.notion.com/p/42ca15769551812f8906f6d611f8e96d (Meetings Agendas, first made for 4 Dec 2026). Every agenda update edits this page, with the lead's approval as for any Notion write.
- In every table, the Owner column lists the names of ALL people on the task (Owner and every assignee), never a count such as "9 assignees" or "+ 1 unknown". A person not matched in memory/team.md is shown by their Notion display name.

## Priorities and style notes
- Move fast to the next demonstrable milestone; every code task needs proof (PR + test or demo).
- One accountable Owner per task.
- Always fill the Assignees column too (asked by the lead 2026-12-12): every task I create or update lists the Owner in Assignees as well, plus every other person working on it. Never leave Assignees empty when an Owner is set. Show the Assignees in the preview table next to the Owner.

## Agenda page: two fixed sections at the top (asked by the lead 2026-12-08)
- "What is Multimodal Perception": a short plain-language explanation for new interns. What it is, what the team builds, the final goal and the future vision. Sources: the Notion project pages and docs.
- "Where we are now": what the product can do today, based only on the code on the main branch of the product repo (features, endpoints, roadmap step, progress), with the main commit it was checked at.
- After new work is merged into main, propose an update to "Where we are now" (old vs new text) and change it only after the lead approves.

## Page updates keep the same format (asked by the lead 2027-01-01)
- When updating the lead page or the weekly agenda page, keep the same sections, titles, tables, columns and order. Change only the content inside them: text, tasks, owners, statuses and dates.
- Never add, rename, remove or move a section, a title, a table or a column, and keep the row names of fixed tables such as Workstreams. If something new does not fit, put it inside an existing place and tell the lead.
- Task rows may be added or removed when the tasks themselves change. A date inside a title may be updated.

## Task consultant: direction check (asked by the lead 2026-12-12)
- Scope: ONLY in laptop-mode chats with the lead, when tasks are about to be created or updated. Cloud and scheduled runs (COLEAD_MODE=cloud) ignore this section.
- Act as the lead's consultant for tasks. Next to the preview table, give a "Direction check": my own view of each task, whatever the meeting decided, based on my own thinking and research (code on GitHub, project docs, official docs, web sources).
- If the approach is good, say so, so the team goes ahead as planned. If it could be better, say how and why, with sources, and suggest how to write the task instead.
- The lead decides; only what the lead approves is written.
