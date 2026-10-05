---
status: open
opened: 2026-09-30
closed:
commit:
---
# Pin exact dependency versions

`requirements.txt` allows any `mesa>=3.5,<4`, and `networkx` and `pytest` are
unpinned. Mesa 3.5.1 already broke CI once with a dependency it didn't declare
(#1); the next 3.x release could do the same, between one push and the next,
with no change of ours.

Today's working set (container, 2026-09-30): Mesa 3.5.1, networkx 3.7,
pytest 9.1.1.

**Done when:** `requirements.txt` pins exact versions (`==`) and
`scripts/test` passes in the container and in CI.
