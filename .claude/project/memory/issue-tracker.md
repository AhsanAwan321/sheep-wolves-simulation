---
name: issue-tracker
description: "The project's issues live in issues/NNNN-slug.md; list with scripts/issues; how to open, close, park — use whenever the student mentions an issue, bug, problem to log, or \"add to the tracker\""
metadata:
  node_type: memory
  type: project
  originSessionId: bd06fbf6-f804-46b2-8d0d-22269838e673
  modified: 2026-10-05T14:37:40.143Z
---

Since 2026-10-05 the project tracks issues in `issues/`, one Markdown file per
issue. CLAUDE.md's *Where things live* table also lists it; the student wanted both,
so future sessions are sure to know about it.

- **List:** `scripts/issues` (open only), `scripts/issues --all` (every issue).
- **Format and workflow:** `issues/README.md`. The header holds exactly
  `status` (open | done | parked), `opened`, `closed`, `commit`; the title is
  the first `# ` line; the body ends with **Done when:**.
- **New issue:** run `scripts/issues --all` to find the highest number, create
  `NNNN-short-slug.md` with the next one, then run `scripts/test` (a test
  checks the real folder) and commit.
- **Closing:** the fix goes in one commit; the next commit sets `status: done`,
  `closed:` and `commit:` to the fix's short hash, message `Issue N: close`.

**Why:** the student wanted an in-repo tracker for just the two of us, with a
terminal command to see what is open.

**How to apply:** when the student asks to log, add, close or list issues, use
this workflow. **Log issues automatically (student's instruction, 2026-10-18):**
whenever writing or testing code turns up a real problem — a bug, failing or
flaky test, environment breakage, design gap, deprecation warning — that isn't
fixed in the same change, open an issue for it without asking first. Before
creating one, run `scripts/issues --all` and check for an existing issue on the
same problem: if one exists, update/reopen that file; if it is new, create a
new `NNNN-slug.md` file (never fold a new problem into an old issue). Mention
the issue number in the reply afterwards so the student knows it was logged.
Don't log trivia fixed on the spot (typos, a test you just wrote failing first
in TDD). Design: `docs/superpowers/specs/2026-10-05-issue-tracker-design.md`.
Related: [[deferred-grass-withering]] is issue 0009 (parked).
