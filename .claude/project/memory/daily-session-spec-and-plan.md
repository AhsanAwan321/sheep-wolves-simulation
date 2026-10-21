---
name: daily-session-spec-and-plan
description: "Every new session that outlines its work gets its own dated work-session spec and plan in docs/superpowers/, tracking that session's items and whether they're done"
metadata:
  node_type: memory
  type: feedback
  originSessionId: bd06fbf6-f804-46b2-8d0d-22269838e673
  modified: 2026-10-21T14:03:14.807Z
---

Every time a new session starts and an outline of what to do is made, write a
spec and a plan for that session (asked 2026-10-21; corrected the same day
from "one per day" to "one per session"). Sessions are irregular: several on
consecutive days, or days apart.

- `docs/superpowers/specs/YYYY-MM-DD-work-session-design.md`: the session's
  goal, each item (issue or plan task) with what it is and **Done when**, out
  of scope.
- `docs/superpowers/plans/YYYY-MM-DD-work-session.md`: a progress table (✅/⬜,
  date, commits) and steps per item; links to feature plans and per-task files
  instead of copying them.
- Date = the day the session starts. A second session on the same date gets
  `…-work-session-2…`.
- Before writing, read the most recent session plan: carry its unfinished
  items into the new one and mark them "carried to <new plan>" in the old one.

Show the student the draft spec; mark it approved when they say so. Keep the
progress table current as items finish. The convention is written in
`docs/superpowers/specs/README.md` and `docs/superpowers/plans/README.md`.
First example: 2026-10-21.

**Why:** the student wants a record of what each session set out to do and
whether it got done.

**How to apply:** at the first planning step of a new session — before
starting any item. A session that only continues mid-item without a new
outline doesn't need one. Related: [[per-task-plan-files]], [[issue-tracker]].
