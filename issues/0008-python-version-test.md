---
status: open
opened: 2026-09-30
closed:
commit:
---
# test_python_is_3_12 rejects newer Pythons

`tests/test_environment.py` asserts the Python version is exactly 3.12. Mesa
needs 3.12 or newer, so a move to 3.13 would fail this test with nothing
actually broken. It may still be wanted: it catches the container and CI
drifting apart.

**Done when:** we've decided between "exactly 3.12" and "3.12 or newer", the
reason is written here, and the test matches.
