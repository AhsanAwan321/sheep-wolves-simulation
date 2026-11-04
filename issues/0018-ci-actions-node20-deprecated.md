---
status: done
opened: 2026-11-04
closed: 2026-11-04
commit: 805ff27
---
# CI actions run on deprecated Node.js 20

The CI run for `150527e` (2026-11-04) passed but warned: "Node.js 20 is
deprecated. The following actions target Node.js 20 but are being forced to
run on Node.js 24: actions/checkout@v4, actions/setup-python@v5."
`.github/workflows/test.yml` uses those two versions. They still work, but
GitHub may stop running Node 20 actions entirely.

A fix: move both to their current major versions (check each action's
releases page for the one that runs on Node 24), push, and confirm CI is green
with no Node 20 warning.

Fixed 2026-11-04 in `805ff27`: `actions/checkout@v7` and
`actions/setup-python@v7` (both run on Node 24, per their `action.yml`). The CI
run for `805ff27` passed (64) and its log has no Node.js 20 warning.

**Done when:** a CI run on `main` passes without the Node.js 20 deprecation
warning.
