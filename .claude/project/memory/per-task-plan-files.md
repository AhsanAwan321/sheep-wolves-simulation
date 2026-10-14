---
name: per-task-plan-files
description: "From sheep-grass Task 3 on, each task being worked on gets its own working plan file in docs/superpowers/plans/, and the master plan is kept updated too"
metadata:
  node_type: memory
  type: feedback
  originSessionId: bd06fbf6-f804-46b2-8d0d-22269838e673
  modified: 2026-10-14T13:42:09.390Z
---

When starting a plan task (from sheep-grass Task 3 on, asked 2026-10-14), create
`docs/superpowers/plans/YYYY-MM-DD-<plan-topic>-task-N.md`: the task's section
copied from the master plan, plus goal, links to the master plan and spec, the
global constraints, where things stand (relevant issues, test count), and the
task's Review Focus items. Do not make files for tasks already done.

Keep the master plan updated as well: any change to a task's steps or code goes
into both files in the same commit, steps get ticked in both, and the master's
progress table stays the record. The convention is written in the master plan's
*Progress* section. First example: `2026-10-14-sheep-grass-task-3.md`.

**Why:** the student wants a focused document for the task in hand, without
losing the single master plan.

**How to apply:** do it at the start of each new task, before writing tests.
Related: [[issue-tracker]] (close issues a task fixes).
