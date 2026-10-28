---
name: unpinned-dependency-breakage
description: "Only Mesa is pinned; if CI or a rebuilt container breaks with no code change, suspect a newer unpinned package (pandas, numpy, pytest, …) and pin its last good version"
metadata:
  node_type: memory
  type: project
  originSessionId: bd06fbf6-f804-46b2-8d0d-22269838e673
  modified: 2026-10-28T14:31:23.701Z
---

Since 2026-10-28 `requirements.txt` pins only `mesa==3.5.1` (issue #3, the
student's choice). networkx, pytest and everything Mesa pulls in (numpy,
pandas, scipy, tqdm, python-dateutil, …) install at their newest versions. The
same day, CI already got newer ones than the container: pandas 3.1.0 vs
3.0.6, numpy 2.5.4 vs 2.5.3, pytest 9.2.0 vs 9.1.1, python-dateutil 3.0.0 vs
2.9.0.post0 — tests passed with both.

**Why:** the student asked that the fix be remembered in case one of those
breaks.

**How to apply:** when CI or a fresh container fails and our code didn't
change (or the error is inside a library), compare the CI log's
"Successfully installed …" line with `python -m pip show <name>` in the
container. Pin the last good version in `requirements.txt` with a comment
saying why, reinstall, run `scripts/test`, push, check CI, and log or reopen
an issue (see [[issue-tracker]]). The same steps are written at the top of
`requirements.txt`. Precedent: issue #1 (networkx).
