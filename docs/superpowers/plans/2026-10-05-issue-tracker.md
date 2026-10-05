# Issue Tracker Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** One Markdown file per issue under `issues/`, and a `scripts/issues` command that lists the open ones, fails loudly on a broken file, and is tested by `scripts/test`.

**Architecture:** `scripts/issues` is a single executable Python file using only the standard library. It reads `NNNN-*.md` files, parses the four-key header and the `# ` title, validates them, and prints a table. Tests run it as a subprocess against throwaway folders in `tmp_path` (`--dir`), plus once against the real `issues/` folder.

**Tech Stack:** Python 3.12 standard library (`argparse`, `pathlib`, `re`, `datetime`), pytest.

**Spec:** `docs/superpowers/specs/2026-10-05-issue-tracker-design.md`

## Progress

| | Task | Done | Commit |
|---|---|---|---|
| ✅ | 1. `scripts/issues` lists issues | 2026-10-05 | f29d0f0 |
| ✅ | 2. `scripts/issues` rejects broken issue files | 2026-10-05 | 8435225 |
| ✅ | 3. The `issues/` folder and the first nine issues | 2026-10-05 | 5f31812 |

**Keeping this up to date:** same convention as the sheep-grass plan. Tick
each step's box as it is finished. When a task's tests pass and its code is
committed, change its row here to ✅, fill in the date and the short hash of
the task's code commit, and add ✅ to the task's heading, in a follow-up commit
with the message `Plan: mark Task N done`. A task is only ✅ when
`scripts/test` passes.

## Global Constraints

- Python **3.12**, standard library only. No new entries in `requirements.txt`.
- `scripts/issues` is executable (`chmod +x`, committed as mode `100755`) and starts with `#!/usr/bin/env python3`.
- With no `--dir`, it reads `issues/` next to `scripts/`, whatever the working directory.
- Header: exactly the keys `status`, `opened`, `closed`, `commit`; `status` is `open`, `done` or `parked`; dates are `YYYY-MM-DD`.
- `scripts/test` stays as it is (`python -m pytest -q`); it picks up `tests/test_issues.py` on its own.
- Commit `.claude/project/` and `.cc-history/` with each commit. Push to `main` only when the student says so.

## Review Focus

Inputs the spec doesn't name that are most likely to bite. Each has a test in the task named.

1. **`README.md` and other non-issue files in the folder:** ignored, not counted, not an error. *(Task 1)*
2. **A file saved with Windows line endings or trailing spaces** (`status: open  \r\n`): parsed the same as a clean file. *(Task 1)*
3. **A Markdown horizontal rule (`---`) or a second `# ` heading in the body:** the header ends at the first closing `---`; the title is the first `# ` line after it. *(Task 1)*
4. **An empty `issues/` folder:** prints the header row and `0 open · 0 done · 0 parked …`, exits 0. *(Task 1)*
5. **Running from another directory** (for example `cd tests && ../scripts/issues`): still reads the repository's `issues/`. *(Task 3)*

## File Structure

| File | Responsibility |
|---|---|
| `scripts/issues` | Create: parse, validate and list issues |
| `tests/test_issues.py` | Create: tests for `scripts/issues` |
| `issues/README.md` | Create: how to open, close, park and reopen an issue |
| `issues/0001-…` to `issues/0009-…` | Create: the first nine issues |
| `CLAUDE.md` | Modify: add `issues/` to the *Where things live* table |

**After the final review (2026-10-05):** `a598af8` makes unreadable files
(not UTF-8, or a folder named like an issue) an error that names the file
instead of a crash, and accepts files saved with a byte-order mark. Two tests;
the suite is now 35.

---

### Task 1: `scripts/issues` lists issues ✅

**Files:**
- Create: `scripts/issues`
- Test: `tests/test_issues.py`

**Interfaces:**
- Produces:
  - Command: `scripts/issues [--all] [--dir PATH]`. Exit 0 and a table on stdout; last line is the counts line.
  - In `scripts/issues`: `parse_issue(path) -> dict` with keys `status`, `opened`, `closed`, `commit`, `title`; `load_issues(folder) -> (list[dict], list[str])` (issues with an added `number` key, sorted by number; error messages); `format_table(issues, show_all) -> str`; `main(argv=None) -> int`.
  - In `tests/test_issues.py`: `SCRIPT` (path to the script), `issues(*args, cwd=None) -> subprocess.CompletedProcess`, `write_issue(folder, name, status="open", opened="2026-09-30", closed="", commit="", title="A title", body="")`.

- [x] **Step 1: Write the failing tests**

`tests/test_issues.py`:
```python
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
```

- [x] **Step 2: Run the tests to confirm they fail**

Run: `python -m pytest tests/test_issues.py -v`
Expected: all 9 FAIL. `test_script_is_executable` fails on `assert False`; the rest fail because `python: can't open file '.../scripts/issues'` gives a non-zero exit code.

- [x] **Step 3: Implement the listing**

`scripts/issues`:
```python
#!/usr/bin/env python3
"""List the project's issues: one Markdown file per issue in issues/.

Usage: scripts/issues [--all] [--dir PATH]

The file format and workflow are in issues/README.md; the design is in
docs/superpowers/specs/2026-10-05-issue-tracker-design.md.
"""

import argparse
import re
import sys
from pathlib import Path

DEFAULT_DIR = Path(__file__).resolve().parent.parent / "issues"
STATUSES = ("open", "done", "parked")
ISSUE_FILE = re.compile(r"^(\d{4})-.+\.md$")


def parse_issue(path):
    """Read one issue file's header fields and title."""
    lines = path.read_text(encoding="utf-8").splitlines()
    end = next(i for i in range(1, len(lines)) if lines[i].strip() == "---")
    fields = {}
    for line in lines[1:end]:
        key, _, value = line.partition(":")
        fields[key.strip()] = value.strip()
    fields["title"] = next(
        line[2:].strip() for line in lines[end + 1 :] if line.startswith("# ")
    )
    return fields


def load_issues(folder):
    """Return (issues sorted by number, error messages)."""
    found = []
    for path in sorted(folder.iterdir()):
        match = ISSUE_FILE.match(path.name)
        if match:
            issue = parse_issue(path)
            issue["number"] = match.group(1)
            found.append(issue)
    return found, []


def format_table(issues, show_all):
    shown = issues if show_all else [i for i in issues if i["status"] == "open"]
    if show_all:
        lines = ["#     status  opened      title"]
        lines += [
            f"{i['number']}  {i['status']:<6}  {i['opened']}  {i['title']}"
            for i in shown
        ]
    else:
        lines = ["#     opened      title"]
        lines += [f"{i['number']}  {i['opened']}  {i['title']}" for i in shown]
    counts = {s: sum(i["status"] == s for i in issues) for s in STATUSES}
    summary = f"{counts['open']} open · {counts['done']} done · {counts['parked']} parked"
    if not show_all:
        summary += "  (scripts/issues --all to list them)"
    lines.append(summary)
    return "\n".join(lines)


def main(argv=None):
    parser = argparse.ArgumentParser(description="List the project's issues.")
    parser.add_argument(
        "--all", action="store_true", help="list every issue, not only open ones"
    )
    parser.add_argument(
        "--dir",
        type=Path,
        default=DEFAULT_DIR,
        help="the issues folder (default: issues/ in this repository)",
    )
    args = parser.parse_args(argv)

    issues, errors = load_issues(args.dir)
    if errors:
        for error in errors:
            print(error, file=sys.stderr)
        return 1
    print(format_table(issues, show_all=args.all))
    return 0


if __name__ == "__main__":
    sys.exit(main())
```

Then make it executable:
```bash
chmod +x scripts/issues
```

- [x] **Step 4: Run the tests to confirm they pass**

Run: `python -m pytest tests/test_issues.py -v`
Expected: 9 passed.

- [x] **Step 5: Run the whole suite**

Run: `scripts/test`
Expected: 15 passed.

- [x] **Step 6: Commit**

```bash
git add scripts/issues tests/test_issues.py .claude/project .cc-history
git ls-files -s scripts/issues   # must start with 100755
git commit -m "Add scripts/issues: list open issues, or all with --all"
```

---

### Task 2: `scripts/issues` rejects broken issue files ✅

**Files:**
- Modify: `scripts/issues` (replace `parse_issue` and `load_issues`; add `IssueError`, `check_date`, `KEYS`, `DATE`)
- Test: `tests/test_issues.py` (append)

**Interfaces:**
- Consumes: `issues()`, `write_issue()` from Task 1's tests; `main`, `format_table` unchanged.
- Produces: `parse_issue(path)` raises `IssueError(reason)` for a broken file. `load_issues(folder)` returns every problem as `"<file name>: <reason>"` (or `"scripts/issues: no issues folder at <folder>"`) in its error list; `main` prints them to stderr, prints no table, and exits 1.

- [x] **Step 1: Write the failing tests**

Append to `tests/test_issues.py`:
```python
BROKEN = {
    "no header": "# A title\n",
    "header not closed": (
        "---\nstatus: open\nopened: 2026-09-30\nclosed:\ncommit:\n# A title\n"
    ),
    "missing key": "---\nstatus: open\nopened: 2026-09-30\nclosed:\n---\n# A title\n",
    "extra key": (
        "---\nstatus: open\nopened: 2026-09-30\nclosed:\ncommit:\nowner: me\n---\n"
        "# A title\n"
    ),
    "key twice": (
        "---\nstatus: open\nstatus: done\nopened: 2026-09-30\nclosed:\ncommit:\n---\n"
        "# A title\n"
    ),
    "unknown status": (
        "---\nstatus: closed\nopened: 2026-09-30\nclosed:\ncommit:\n---\n# A title\n"
    ),
    "opened not a date": (
        "---\nstatus: open\nopened: last week\nclosed:\ncommit:\n---\n# A title\n"
    ),
    "closed not a date": (
        "---\nstatus: done\nopened: 2026-09-30\nclosed: 30/09/2026\ncommit: abc1234\n"
        "---\n# A title\n"
    ),
    "done without commit": (
        "---\nstatus: done\nopened: 2026-09-30\nclosed: 2026-10-01\ncommit:\n---\n"
        "# A title\n"
    ),
    "done without closed": (
        "---\nstatus: done\nopened: 2026-09-30\nclosed:\ncommit: abc1234\n---\n"
        "# A title\n"
    ),
    "open with commit": (
        "---\nstatus: open\nopened: 2026-09-30\nclosed:\ncommit: abc1234\n---\n"
        "# A title\n"
    ),
    "parked with closed": (
        "---\nstatus: parked\nopened: 2026-09-30\nclosed: 2026-10-01\ncommit:\n---\n"
        "# A title\n"
    ),
    "no title": (
        "---\nstatus: open\nopened: 2026-09-30\nclosed:\ncommit:\n---\nJust text.\n"
    ),
}


@pytest.mark.parametrize("content", list(BROKEN.values()), ids=list(BROKEN))
def test_broken_issue_fails_and_names_the_file(tmp_path, content):
    (tmp_path / "0001-broken.md").write_text(content, encoding="utf-8")
    result = issues("--dir", str(tmp_path))
    assert result.returncode != 0
    assert "0001-broken.md" in result.stderr
    assert result.stdout == ""


def test_two_files_with_one_number_fail(tmp_path):
    write_issue(tmp_path, "0003-first.md")
    write_issue(tmp_path, "0003-second.md")
    result = issues("--dir", str(tmp_path))
    assert result.returncode != 0
    assert "0003-second.md" in result.stderr
    assert "0003-first.md" in result.stderr
    assert result.stdout == ""


def test_every_broken_file_is_reported(tmp_path):
    write_issue(tmp_path, "0001-good.md")
    write_issue(tmp_path, "0002-bad-status.md", status="closed")
    write_issue(tmp_path, "0003-bad-date.md", opened="soon")
    result = issues("--all", "--dir", str(tmp_path))
    assert result.returncode != 0
    assert "0002-bad-status.md" in result.stderr
    assert "0003-bad-date.md" in result.stderr
    assert "0001-good.md" not in result.stderr
    assert result.stdout == ""


def test_missing_folder_fails(tmp_path):
    result = issues("--dir", str(tmp_path / "nope"))
    assert result.returncode != 0
    assert "no issues folder" in result.stderr
    assert result.stdout == ""
```

- [x] **Step 2: Run the tests to confirm they fail**

Run: `python -m pytest tests/test_issues.py -v`
Expected: the 9 Task 1 tests pass; the 16 new tests FAIL. Task 1's parser either accepts the broken file (exit 0, table printed) or crashes with a traceback that doesn't name the file (`StopIteration`, `KeyError`, `FileNotFoundError`).

- [x] **Step 3: Implement validation**

In `scripts/issues`, change the imports to:
```python
import argparse
import re
import sys
from datetime import date
from pathlib import Path
```
replace the constants with:
```python
DEFAULT_DIR = Path(__file__).resolve().parent.parent / "issues"
KEYS = ("status", "opened", "closed", "commit")
STATUSES = ("open", "done", "parked")
ISSUE_FILE = re.compile(r"^(\d{4})-.+\.md$")
DATE = re.compile(r"^\d{4}-\d{2}-\d{2}$")


class IssueError(Exception):
    """An issue file that doesn't follow the format in issues/README.md."""


def check_date(value, key):
    try:
        if DATE.match(value):
            date.fromisoformat(value)
            return
    except ValueError:
        pass
    raise IssueError(f"{key} must be a YYYY-MM-DD date, not {value!r}")
```
and replace `parse_issue` and `load_issues` with:
```python
def parse_issue(path):
    """Read and check one issue file's header fields and title."""
    lines = path.read_text(encoding="utf-8").splitlines()
    if not lines or lines[0].strip() != "---":
        raise IssueError("no header: the first line must be ---")
    end = next((i for i in range(1, len(lines)) if lines[i].strip() == "---"), None)
    if end is None:
        raise IssueError("the header has no closing ---")

    fields = {}
    for line in lines[1:end]:
        key, colon, value = line.partition(":")
        key = key.strip()
        if not colon or key not in KEYS:
            raise IssueError(f"unexpected header line {line.strip()!r}")
        if key in fields:
            raise IssueError(f"{key} appears twice in the header")
        fields[key] = value.strip()
    missing = [key for key in KEYS if key not in fields]
    if missing:
        raise IssueError("the header is missing " + ", ".join(missing))

    status = fields["status"]
    if status not in STATUSES:
        raise IssueError(f"status must be open, done or parked, not {status!r}")
    check_date(fields["opened"], "opened")
    if status == "done":
        if not fields["closed"] or not fields["commit"]:
            raise IssueError("a done issue needs both closed and commit")
        check_date(fields["closed"], "closed")
    elif fields["closed"] or fields["commit"]:
        raise IssueError(f"a {status} issue must leave closed and commit empty")

    title = next(
        (line[2:].strip() for line in lines[end + 1 :] if line.startswith("# ")), ""
    )
    if not title:
        raise IssueError("no title: add a line starting with '# ' after the header")
    fields["title"] = title
    return fields


def load_issues(folder):
    """Return (issues sorted by number, error messages)."""
    if not folder.is_dir():
        return [], [f"scripts/issues: no issues folder at {folder}"]
    found, errors, numbers = [], [], {}
    for path in sorted(folder.iterdir()):
        match = ISSUE_FILE.match(path.name)
        if not match:
            continue
        number = match.group(1)
        if number in numbers:
            errors.append(f"{path.name}: number {number} is also used by {numbers[number]}")
            continue
        numbers[number] = path.name
        try:
            issue = parse_issue(path)
        except IssueError as error:
            errors.append(f"{path.name}: {error}")
            continue
        issue["number"] = number
        found.append(issue)
    return found, errors
```

- [x] **Step 4: Run the tests to confirm they pass**

Run: `python -m pytest tests/test_issues.py -v`
Expected: 25 passed.

- [x] **Step 5: Look at one error message**

Run: `mkdir -p /tmp/x && printf -- '---\nstatus: closed\n' > /tmp/x/0001-a.md; scripts/issues --dir /tmp/x; echo "exit $?"; rm -r /tmp/x`
Expected: `0001-a.md: the header has no closing ---` and `exit 1`. Check that the message tells a person what to fix.

- [x] **Step 6: Run the whole suite**

Run: `scripts/test`
Expected: 31 passed.

- [x] **Step 7: Commit**

```bash
git add scripts/issues tests/test_issues.py .claude/project .cc-history
git commit -m "scripts/issues: reject broken issue files and name each one"
```

---

### Task 3: The `issues/` folder and the first nine issues ✅

**Files:**
- Create: `issues/README.md`
- Create: `issues/0001-mesa-needs-networkx.md` … `issues/0009-grass-withering.md`
- Modify: `CLAUDE.md` (*Where things live* table)
- Test: `tests/test_issues.py` (append)

**Interfaces:**
- Consumes: `scripts/issues` from Tasks 1–2; `issues()` from the tests.
- Produces: the real `issues/` folder; `scripts/test` now fails if any issue file is broken.

- [x] **Step 1: Write the failing tests**

Append to `tests/test_issues.py`:
```python
def test_real_issues_folder_is_valid():
    result = issues("--all")
    assert result.returncode == 0, result.stderr


def test_runs_from_any_directory(tmp_path):
    result = issues(cwd=tmp_path)
    assert result.returncode == 0, result.stderr
    assert result.stdout.splitlines()[0] == DEFAULT_HEADER
```

- [x] **Step 2: Run the tests to confirm they fail**

Run: `python -m pytest tests/test_issues.py -v -k "real or any_directory"`
Expected: both FAIL with `scripts/issues: no issues folder at /workspaces/cs391-01-awan-a/issues` in the captured stderr.

- [x] **Step 3: Write `issues/README.md`**

````markdown
# Issues

One Markdown file per issue: problems, open questions and parked ideas. List
the open ones with:

```bash
scripts/issues          # open issues
scripts/issues --all    # every issue, with its status
```

`scripts/test` checks every file here, so a mistake in one turns CI red.
Design: `docs/superpowers/specs/2026-10-05-issue-tracker-design.md`.

## A new issue

Name it `NNNN-short-slug.md`, with `NNNN` one higher than the highest number
here. Numbers are never reused.

```markdown
---
status: open
opened: YYYY-MM-DD
closed:
commit:
---
# Short title

What is wrong, how it showed up, links to commits or files.

**Done when:** a yes-or-no condition.
```

- `status` is `open`, `done` or `parked`.
- `opened` is the date the problem first came up.
- `closed` and `commit` stay empty unless the issue is `done`.

## Closing

A commit can't contain its own hash, so:

1. Commit the fix.
2. In the next commit, set `status: done`, `closed:` to today's date and
   `commit:` to the fix's short hash. Message: `Issue N: close`.

## Parking and reopening

- **Park:** `status: parked`, and say in the body why and when to revisit.
- **Reopen:** `status: open`, empty `closed` and `commit`, and say in the body
  why it came back.
````

- [x] **Step 4: Write the nine issues**

`issues/0001-mesa-needs-networkx.md`:
```markdown
---
status: done
opened: 2026-09-30
closed: 2026-09-30
commit: 00a6e46
---
# Mesa 3.5.1 imports networkx but doesn't require it

CI failed on `3e7ed91` while collecting `tests/test_environment.py`:
`ModuleNotFoundError: No module named 'networkx'`. Mesa 3.5.1's
`mesa.discrete_space` imports its network grid on every `import mesa`, but
lists `networkx` only under optional extras, so a plain `pip install mesa`
can't be imported.

Fixed by adding `networkx` to `requirements.txt`; the spec and plan say why.

**Done when:** `import mesa` works after `pip install -r requirements.txt`, in
CI and in the rebuilt container.
```

`issues/0002-seed-deprecated-use-rng.md`:
```markdown
---
status: done
opened: 2026-09-23
closed: 2026-09-30
commit: 27acdfa
---
# Mesa 3.5 deprecates seed=; use rng=

Found while checking the plan's code against the Mesa 3.5.1 source:
`Model(seed=...)` still works but is deprecated in favour of `rng=`. An
integer `rng` gives reproducible runs.

The plan used `rng=` from the start; `27acdfa` brought the spec in line.

**Done when:** the spec, the plan and the code use `rng=` everywhere.
```

`issues/0003-pin-dependency-versions.md`:
```markdown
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
```

`issues/0004-gh-cli-missing.md`:
```markdown
---
status: open
opened: 2026-09-30
closed:
commit:
---
# gh CLI missing in the container; CI checked by hand

The `gh` command isn't installed in the dev container. On 2026-09-30 Claude
read the failed CI run (#1) through GitHub's API with the Codespace's token
instead. Local Docker has no such token, so there CI can't be checked from
inside the container at all.

The CI run for the push of `b56adfa` was never checked.

A likely fix is the `ghcr.io/devcontainers/features/github-cli:1` Feature.
That edits `.devcontainer/devcontainer.json` (invariant 1: it must still build
in Codespaces and local Docker); read `.devcontainer/README.md` first.

**Done when:** `gh run list` works in the container, and the latest CI run on
`main` has been checked and is green.
```

`issues/0005-share-grass-on-helper.md`:
```markdown
---
status: open
opened: 2026-09-30
closed:
commit:
---
# Move the grass_on test helper into conftest

`tests/test_grass.py` defines `grass_on(cell)`, and Task 3 of the sheep-grass
plan pastes the same function into `tests/test_sheep.py`. Two copies will
drift.

Best done before that plan's Task 3, then Task 3 imports it instead.

**Done when:** `grass_on` is defined once, in `tests/conftest.py`, and
`scripts/test` passes.
```

`issues/0006-zero-regrowth-time.md`:
```markdown
---
status: open
opened: 2026-10-05
closed:
commit:
---
# regrowth_time=0 still takes one step to regrow

`GrassPatch.get_eaten()` sets `countdown` to `regrowth_time`, and grass only
regrows inside `step()`. With `regrowth_time=0`, eaten grass is still not
grown until its next step, so 0 behaves like 1. No test covers it.

Either that is fine (and the spec should say regrowth takes at least one
step), or `get_eaten()` should leave the grass grown when `regrowth_time` is 0.

**Done when:** the intended behaviour is written in the sheep-grass spec and a
test in `tests/test_grass.py` pins it.
```

`issues/0007-grass-edible-timing.md`:
```markdown
---
status: open
opened: 2026-09-30
closed:
commit:
---
# Pin down when eaten grass is edible again in the model

A patch counts its own steps, so grass eaten during model step 10 is edible
again at step 40 (with `regrowth_time=30`) only if, inside each model step,
sheep move and eat before the grass updates. Task 5 of the sheep-grass plan
sets that order in `SheepGrass.step()`, but no test checks it, so swapping the
two lines would pass every test.

**Done when:** a test in `tests/test_model.py` fails if the grass is updated
before the sheep within a step.
```

`issues/0008-python-version-test.md`:
```markdown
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
```

`issues/0009-grass-withering.md`:
```markdown
---
status: parked
opened: 2026-09-30
closed:
commit:
---
# Grass withering

Idea from 2026-09-30: grown grass that nobody eats dies after a lifespan of
about 30–40 steps and has to regrow like eaten grass (a `grass_lifespan`
setting and an `age` counter on `GrassPatch`).

Parked because it isn't in the sheep-grass spec, it lowers the total food, and
it risks the whole field dying back at once.

Revisit after Task 6 of the sheep-grass plan, so `run.py` can compare runs
with and without it. If built, it is a spec change first, and
`test_grown_grass_stays_grown` would have to change.

**Done when:** we decide to build it (reopen it) or to drop it.
```

- [x] **Step 5: Run the tests to confirm they pass**

Run: `python -m pytest tests/test_issues.py -v`
Expected: 27 passed.

- [x] **Step 6: Look at the real list**

Run: `scripts/issues && scripts/issues --all`
Expected, for the first command:
```
#     opened      title
0003  2026-09-30  Pin exact dependency versions
0004  2026-09-30  gh CLI missing in the container; CI checked by hand
0005  2026-09-30  Move the grass_on test helper into conftest
0006  2026-10-05  regrowth_time=0 still takes one step to regrow
0007  2026-09-30  Pin down when eaten grass is edible again in the model
0008  2026-09-30  test_python_is_3_12 rejects newer Pythons
6 open · 2 done · 1 parked  (scripts/issues --all to list them)
```
and `--all` lists all nine. Show both to the student.

- [x] **Step 7: Add the issues folder to CLAUDE.md** (replaced 2026-10-05: the student chose a memory note, `.claude/project/memory/issue-tracker.md`, over editing CLAUDE.md)

In `CLAUDE.md`, in the *Where things live* table, after the `| Specs, plans | …` row, add:
```markdown
| Issues (list: `scripts/issues`) | `issues/` | yes |
```

- [x] **Step 8: Run the whole suite**

Run: `scripts/test`
Expected: 33 passed.

- [x] **Step 9: Commit**

```bash
git add issues CLAUDE.md tests/test_issues.py .claude/project .cc-history
git commit -m "Add issues/ with the first nine issues from sheep-grass Tasks 1-2"
```
Pushing is the student's call; ask before `git push origin main`.
