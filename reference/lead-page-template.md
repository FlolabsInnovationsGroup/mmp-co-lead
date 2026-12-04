# Lead page template

The lead page (`reference/sources.md` → Lead page) is one living page. Each section starts with a marker
line so you can replace **one section at a time** with `notion-update-page` → `update_content`
(search for the text between two markers and replace it). Never use `replace_content` on the whole page.
The section `Lead notes` is never touched.

If an edit fails (page too large, marker missing), stop and give the lead the new section text to paste.

Never write file names such as `decisions.md` or `server.py` in page text: Notion turns them into links
(`http://decisions.md`), and the guard then blocks every later edit of that section. Describe them in words.
If a section already contains such a link, give the lead the corrected section text to paste instead.

```markdown
Multimodal Perception: Lead Dashboard
Last updated by the co-lead: <YYYY-MM-DD HH:MM UTC> · sources: GH ✓ Notion ✓ Zoom ✓

‹‹1-GOAL››
## 1. Goal and current milestone
- Product goal: <one line, from project page>
- Current milestone: <name> · target <date or "not agreed"> · proof: <what counts as done>
- Roadmap position: V<n> (<what's done, with sources>)

‹‹2-WEEK››
## 2. This week's priorities (agreed <meeting date>)
| # | Deliverable | Owner | Reviewer | Due | Proof | Status |

‹‹3-WORKSTREAMS››
## 3. Workstreams
| Workstream | Owner | Status | Last evidence | Next step |

‹‹4-DECISIONS››
## 4. Latest decisions (last 10, full log in the co-lead's decision log)
| ID | Date | Decision | Source |

‹‹5-FOLLOWUPS››
## 5. Open follow-ups
| What | Who | Since | Source |

‹‹6-RISKS››
## 6. Risks and blockers
| Risk / blocker | Impact | Since | Proposed action |

‹‹7-AGENDA››
## 7. Next meeting
- Date: <next Friday> · Agenda: <link>

‹‹8-SOURCES››
## 8. Sources and caveats
- Snapshot: <date> · Unverified items: <count, listed>

‹‹END››
## Lead notes (the co-lead never edits below this line)
```

The first time, the agent proposes this whole layout (old content moved under "Lead notes" unchanged)
and asks the lead to approve. Renaming the page title also needs approval.
