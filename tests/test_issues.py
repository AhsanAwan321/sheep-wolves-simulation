import os
import subprocess
import sys
from pathlib import Path

import pytest

SCRIPT = Path(__file__).resolve().parent.parent / "scripts" / "issues"

DEFAULT_HEADER = "#     opened      title"
ALL_HEADER = "#     status  opened      title"


def issues(*args, cwd=None):
    """Run scripts/issues with the test's Python and capture its output."""
    return subprocess.run(
        [sys.executable, str(SCRIPT), *args],
        capture_output=True,
        text=True,
        encoding="utf-8",
        cwd=cwd,
    )


def write_issue(
    folder,
    name,
    status="open",
    opened="2026-09-30",
    closed="",
    commit="",
    title="A title",
    body="",
):
    text = (
        "---\n"
        f"status: {status}\n"
        f"opened: {opened}\n"
        f"closed: {closed}\n"
        f"commit: {commit}\n"
        "---\n"
        f"# {title}\n"
        "\n"
        f"{body}\n"
    )
    (folder / name).write_text(text, encoding="utf-8")


@pytest.fixture
def three_issues(tmp_path):
    write_issue(tmp_path, "0001-open-one.md", title="Open one")
    write_issue(
        tmp_path,
        "0002-done-one.md",
        status="done",
        closed="2026-10-01",
        commit="abc1234",
        title="Done one",
    )
    write_issue(tmp_path, "0003-parked-one.md", status="parked", title="Parked one")
    return tmp_path


def test_script_is_executable():
    assert os.access(SCRIPT, os.X_OK)


def test_default_lists_only_open_issues(three_issues):
    result = issues("--dir", str(three_issues))
    assert result.returncode == 0, result.stderr
    lines = result.stdout.splitlines()
    assert lines[0] == DEFAULT_HEADER
    assert lines[1:-1] == ["0001  2026-09-30  Open one"]


def test_all_lists_every_issue_with_status(three_issues):
    result = issues("--all", "--dir", str(three_issues))
    assert result.returncode == 0, result.stderr
    lines = result.stdout.splitlines()
    assert lines[0] == ALL_HEADER
    assert lines[1:-1] == [
        "0001  open    2026-09-30  Open one",
        "0002  done    2026-09-30  Done one",
        "0003  parked  2026-09-30  Parked one",
    ]


def test_counts_line(three_issues):
    default = issues("--dir", str(three_issues)).stdout.splitlines()[-1]
    every = issues("--all", "--dir", str(three_issues)).stdout.splitlines()[-1]
    assert default == "1 open · 1 done · 1 parked  (scripts/issues --all to list them)"
    assert every == "1 open · 1 done · 1 parked"


def test_issues_are_sorted_by_number(tmp_path):
    write_issue(tmp_path, "0010-later.md", title="Later")
    write_issue(tmp_path, "0002-earlier.md", title="Earlier")
    rows = issues("--dir", str(tmp_path)).stdout.splitlines()[1:-1]
    assert [row[:4] for row in rows] == ["0002", "0010"]


def test_readme_and_other_files_are_ignored(tmp_path):
    (tmp_path / "README.md").write_text("# Issues\n\nHow to use this folder.\n")
    (tmp_path / "notes.txt").write_text("scratch\n")
    write_issue(tmp_path, "0001-only.md", title="Only")
    result = issues("--dir", str(tmp_path))
    assert result.returncode == 0, result.stderr
    assert result.stdout.splitlines()[1:-1] == ["0001  2026-09-30  Only"]


def test_empty_folder_prints_header_and_zero_counts(tmp_path):
    result = issues("--dir", str(tmp_path))
    assert result.returncode == 0, result.stderr
    assert result.stdout.splitlines() == [
        DEFAULT_HEADER,
        "0 open · 0 done · 0 parked  (scripts/issues --all to list them)",
    ]


def test_windows_line_endings_and_trailing_spaces(tmp_path):
    (tmp_path / "0001-windows.md").write_bytes(
        b"---  \r\n"
        b"status: open  \r\n"
        b"opened: 2026-09-30\r\n"
        b"closed:\r\n"
        b"commit:   \r\n"
        b"---\r\n"
        b"# Windows title  \r\n"
    )
    result = issues("--dir", str(tmp_path))
    assert result.returncode == 0, result.stderr
    assert result.stdout.splitlines()[1:-1] == ["0001  2026-09-30  Windows title"]


def test_rule_and_heading_in_body_do_not_confuse_the_parser(tmp_path):
    write_issue(
        tmp_path,
        "0001-rule.md",
        title="Real title",
        body="Before the rule.\n\n---\n\n# Not the title\nstatus: done\n",
    )
    result = issues("--dir", str(tmp_path))
    assert result.returncode == 0, result.stderr
    assert result.stdout.splitlines()[1:-1] == ["0001  2026-09-30  Real title"]
