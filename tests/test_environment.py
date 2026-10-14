import subprocess
import sys
from pathlib import Path

import mesa


def test_python_is_3_12():
    assert sys.version_info[:2] == (3, 12)


def test_mesa_is_3_5_or_later():
    major, minor = (int(part) for part in mesa.__version__.split(".")[:2])
    assert major == 3 and minor >= 5


def test_plain_pytest_can_import_the_project():
    # `python -m pytest` puts the working directory on sys.path; the plain
    # `pytest` command does not. -P makes `python -m pytest` behave like it.
    root = Path(__file__).resolve().parent.parent
    result = subprocess.run(
        [sys.executable, "-P", "-m", "pytest", "--collect-only", "-q", "tests/test_grass.py"],
        cwd=root,
        capture_output=True,
        text=True,
    )
    assert result.returncode == 0, result.stdout + result.stderr
