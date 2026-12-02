# Work Session 2026-12-02 Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:executing-plans to work through this plan item by item. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Design the browser view and get its spec approved.

**Spec:** `docs/superpowers/specs/2026-12-02-work-session-design.md`

**Starting point:** `15d5040` on `main`, CI green, `scripts/test` 115 passed, 5 open issues.

## Progress

| | Item | Done | Commits |
|---|---|---|---|
| ✅ | 1. Feasibility check (throwaway) | 2026-12-02 | none (scratch only) |
| ✅ | 2. Browser view spec | 2026-12-02 | 0018c90, 2cfba7d, approval commit after |
| ✅ | 3. Browser view implementation plan (added 2026-12-02) | 2026-12-02 | ccd0cf0 |
| ➡️ | 4. Build the browser view plan (native) | carried to the next session | |

---

### Item 1: Feasibility check

- [x] **Step 1:** Brainstorm with the student: the grid with sheep and wolves moving, no grass; a chart of sheep and wolves; Play/Pause; sliders for the two starting counts; Mesa's own browser view.
- [x] **Step 2:** In a scratch Python (not the project), `mesa[rec]==3.5.1` installed (88 packages, Mesa still 3.5.1); a Solara server on port 8765 answered HTTP 200 and Codespaces forwarded it.
- [x] **Step 3:** Two drawing problems found and fixed in the throwaway: grass drawn as a blue dot on every cell, and wolves invisible when they share the sheep's circle marker (16 wolves, 0 drawn; a square marker draws all 16). The student opened the page and saw the red wolves among the sheep.

### Item 2: Browser view spec

- [x] **Step 1:** Draft `docs/superpowers/specs/2026-12-02-browser-view-design.md`.
- [x] **Step 2:** Builder check by a fresh reviewer. One question, the student's: which seed the page uses, since Mesa's Reset rebuilds with no seed. The student chose (a): always seed 42, first load and every Reset.
- [x] **Step 3:** The student approves; commit; then the implementation plan.

### Item 3: Browser view implementation plan (added 2026-12-02)

- [x] **Step 1:** Write `docs/superpowers/plans/2026-12-02-browser-view.md` (3 tasks). Dry-run in the scratch Python with `mesa[rec]==3.5.1`: the 12 view tests pass, the suite is 127 in about 19 s, and the wolves-drawn and seed tests fail under the changes they guard against.
- [x] **Step 2:** The student reviews the plan and picks how it is executed: **native**.

## End of session (2026-12-02)

Spec approved and plan written; nothing built yet. `scripts/test` 115 passed.
**Next session:** build `docs/superpowers/plans/2026-12-02-browser-view.md`
natively (the student's choice), starting at Task 1; carry item 4 into that
session's plan. The throwaway server is stopped; the scratch Python is not part
of the project.
