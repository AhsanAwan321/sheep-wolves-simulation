<!--
SPDX-FileCopyrightText: 2026 Stoney Jackson
SPDX-License-Identifier: MIT
-->
# Plans

Implementation plans go here, one per spec, named `YYYY-MM-DD-<topic>.md`.
The superpowers writing-plans workflow writes them by default. A plan is a
living document: tick the steps as they land, and revise it when the spec
changes.

## Work-session plans

Every new session that starts by outlining what to do gets a plan,
`YYYY-MM-DD-work-session.md` (or `…-work-session-2.md` for a second session
the same date), next to that session's spec in `../specs/`. It opens with a
progress table (one row per item, ✅ or ⬜, with dates and commits) and lists
each item's steps. Items left unfinished at the end are marked "carried to"
the next session's plan, which picks them up. Feature plans and per-task
working files (`…-task-N.md`) are still kept as usual; the session plan links
to them rather than copying them. First example: `2026-10-21-work-session.md`.
