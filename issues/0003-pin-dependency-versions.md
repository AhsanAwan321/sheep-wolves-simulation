---
status: done
opened: 2026-09-30
closed: 2026-10-28
commit: 4d4098a
---
# Pin exact dependency versions

`requirements.txt` allows any `mesa>=3.5,<4`, and `networkx` and `pytest` are
unpinned. Mesa 3.5.1 already broke CI once with a dependency it didn't declare
(#1); the next 3.x release could do the same, between one push and the next,
with no change of ours.

Today's working set (container, 2026-09-30): Mesa 3.5.1, networkx 3.7,
pytest 9.1.1.

Fixed 2026-10-28 in `4d4098a`, in a narrower form than first planned: only
Mesa is pinned (`mesa==3.5.1`), the dependency most likely to change under us.
The student decided pinning all 13 installed packages plus a test was more
than the project needs. CI on `4d4098a` installed `mesa-3.5.1` and passed (49).

Known trade-off, seen in that same CI run: unpinned packages drift. CI got
pandas 3.1.0, numpy 2.5.4, pytest 9.2.0 and python-dateutil 3.0.0, where the
container has 3.0.6, 2.5.3, 9.1.1 and 2.9.0.post0. Tests passed with both. If
one of those ever breaks CI, pin it here the same way.

**Done when** (as first written; met for Mesa only, by decision): `requirements.txt` pins exact versions (`==`) and
`scripts/test` passes in the container and in CI.
