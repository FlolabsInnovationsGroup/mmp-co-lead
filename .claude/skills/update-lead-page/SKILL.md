---
name: update-lead-page
description: Update one or more sections of the lead's living Notion page, showing old vs new text for approval first. Never touches the Lead notes section.
argument-hint: "[section numbers, e.g. '2 4' or 'all']"
---

# Update the lead page

1. Fetch the lead page (`reference/sources.md`). Check that the section markers from
   `reference/lead-page-template.md` exist.
   - **First time (no markers)**: propose the full layout: current content moved unchanged under
     "Lead notes", new sections above it, and the page title "Multimodal Perception: Lead Dashboard".
     Show it and ask for approval. This is a one-off `replace_content` on the page; after that, never again.
2. Build the new text for each requested section from current data (snapshots, memory, live re-checks).
   Every row cites a source.
3. Show, per section: **old** (short) → **new** (full). Ask for approval per section.
4. For each approved section: `notion-update-page` with `update_content`, replacing exactly the text from
   that section's marker to the next marker. Update the "Last updated" line.
5. If an update fails (page too large, marker changed): stop, show the new section text, and ask the lead
   to paste it. Log the error in the run-log.
6. Never edit anything below the `‹‹END››` marker.
