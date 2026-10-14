---
status: done
opened: 2026-10-14
closed: 2026-10-14
commit: 1d44dd0
---
# Plain pytest can't import predprey

Running `pytest` from the repository root failed while loading
`tests/conftest.py`: `ModuleNotFoundError: No module named 'predprey'`.
`scripts/test` and CI run `python -m pytest`, which puts the working
directory on `sys.path`; the plain `pytest` command doesn't. Broken since
Task 2 (`8c2ad64`), unnoticed because nothing ran plain `pytest`.

Fixed in `1d44dd0`: `pytest.ini` sets `pythonpath = .` and `testpaths = tests`.
`test_plain_pytest_can_import_the_project` in `tests/test_environment.py`
runs pytest with `python -P` (no working directory on the path) to keep it
fixed.

**Done when:** `pytest`, `python -m pytest` and `scripts/test` all pass
from the repository root.
