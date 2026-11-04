---
status: done
opened: 2026-09-30
closed: 2026-11-04
commit: db8b10d
---
# test_python_is_3_12 rejects newer Pythons

`tests/test_environment.py` asserts the Python version is exactly 3.12. Mesa
needs 3.12 or newer, so a move to 3.13 would fail this test with nothing
actually broken. It may still be wanted: it catches the container and CI
drifting apart.

Decided 2026-11-04 (student): **exactly 3.12**. "I don't want newer versions
breaking the whole code and tests." The dev container Feature
(`.devcontainer/devcontainer.json`) and CI (`.github/workflows/test.yml`) both
pin 3.12; the test stays as it is and now says why (`db8b10d`). Moving to a newer
Python is a deliberate upgrade that changes all three together.

**Done when:** we've decided between "exactly 3.12" and "3.12 or newer", the
reason is written here, and the test matches.
