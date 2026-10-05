# Issue tracker in the repository

**Date:** 2026-10-05
**Status:** approved 2026-10-05

## Goal

A way to record problems, questions and parked ideas as they come up, and to
see at a glance which are still open. Two people work on this project (the
student and Claude), so it needs no assignees, permissions or conflict
handling. It lives in the repository, in plain files, so it is committed and
graded along with everything else.

Success looks like:

1. `scripts/issues` lists the open issues, from the terminal, in one command.
2. Every issue's status (`open`, `done`, `parked`) is written in its own file,
   and every `done` issue names the commit that fixed it.
3. A mistake in an issue file turns `scripts/test` (and so CI) red.

## Out of scope

Kept out until there is a need for them:

- A `scripts/issues new "title"` command. New issues are written by hand.
- Labels, priorities, assignees.
- A generated index page.
- Links between issues and plan tasks, beyond mentions in the text.

## Layout

```
issues/
  README.md                       how to open, close and park an issue
  0001-mesa-needs-networkx.md     one file per issue
  ...
scripts/issues                    the list command (Python, executable)
tests/test_issues.py              its tests
```

Issue files are named `NNNN-short-slug.md`. `NNNN` is the issue number,
four digits, one higher than the highest existing number. Numbers are never
reused.

## Issue file format

```markdown
---
status: open
opened: 2026-09-30
closed:
commit:
---
# Pin exact dependency versions

Free text: what is wrong, how it showed up, links to commits or files.

**Done when:** requirements.txt pins exact versions and scripts/test passes.
```

- The header sits between two `---` lines and holds exactly four keys, one
  `key: value` per line: `status`, `opened`, `closed`, `commit`. Plain lines,
  not YAML, so the script needs no new dependency.
- `status` is `open`, `done` or `parked`.
- `opened` and `closed` are dates, `YYYY-MM-DD`. `opened` is the date the
  problem first came up, not necessarily the date the file was written.
- `closed` and `commit` are empty unless `status` is `done`. When it is `done`,
  both are required; `commit` is the short hash of the fix.
- The first line after the header that starts with `# ` is the title.
- The body should say **Done when:** so that closing is a yes-or-no call.

## The command

`scripts/issues` reads every `NNNN-*.md` in `issues/` (ignoring `README.md`)
and prints a table, sorted by number.

```
$ scripts/issues
#     opened      title
0003  2026-09-30  Pin exact dependency versions
0004  2026-09-30  gh CLI missing in the container; CI checked by hand
...
6 open · 2 done · 1 parked  (scripts/issues --all to list them)
```

- **No arguments:** open issues only, then a counts line.
- **`--all`:** every issue, with a `status` column added, then the counts line.
- **`--dir PATH`:** read issues from `PATH` instead of `issues/`. Used by the
  tests; works from any working directory.
- With no open issues, it prints the header row, no issue rows, and the counts
  line.

### Errors

The command exits non-zero, printing the reason, if the issues folder does
not exist. It also exits non-zero, printing the file name and the reason, if
any issue file:

- has no header, or a header missing one of the four keys or with an extra key;
- has a `status` other than `open`, `done`, `parked`;
- has an `opened` or `closed` that is not a `YYYY-MM-DD` date;
- is `done` with an empty `closed` or `commit`, or is not `done` and has either
  filled in;
- has no `# ` title line;
- shares its number with another file.

It reports every broken file, not just the first, and prints no table when any
file is broken.

## Workflow

- **Opening:** create the next-numbered file with `status: open` and commit it.
- **Closing:** a commit cannot contain its own hash, so closing follows the
  plan's ✅ convention. Commit the fix first; then, in the next commit, set
  `status: done`, `closed:` to the date and `commit:` to the fix's short hash,
  with the message `Issue N: close`.
- **Parking:** set `status: parked` and say in the body why, and when to
  revisit.
- **Reopening:** set `status: open` and clear `closed` and `commit`; say in the
  body why it came back.

`issues/README.md` says this in a few lines, with the file template.

## Tests

`tests/test_issues.py` runs `scripts/issues` as a subprocess against small
issue folders built in `tmp_path`, and checks:

1. The default lists open issues and not `done` or `parked` ones.
2. `--all` lists every issue with its status.
3. The counts line is right.
4. Issues are sorted by number.
5. A file with a broken header makes it exit non-zero and names the file.
6. A `done` issue with no `commit` makes it exit non-zero.
7. An open issue with a `commit` makes it exit non-zero.
8. Two files with the same number make it exit non-zero.
9. The real `issues/` folder is valid: `scripts/issues --all` exits zero.

Test 9 is what keeps the tracker honest: a hand-edited file with a mistake
fails `scripts/test` and CI.

## The first nine issues

Gathered from plan Tasks 1–2 of
`docs/superpowers/plans/2026-09-23-sheep-grass-model.md` and the session
records.

| # | Status | Opened | Title | Notes |
|---|---|---|---|---|
| 0001 | done | 2026-09-30 | Mesa 3.5.1 imports networkx but doesn't require it | CI failed on `3e7ed91`; closed 2026-09-30 by `00a6e46` |
| 0002 | done | 2026-09-23 | Mesa 3.5 deprecates `seed=`; use `rng=` | Closed 2026-09-30 by `27acdfa`, which updated the spec |
| 0003 | open | 2026-09-30 | Pin exact dependency versions | `mesa>=3.5,<4` lets the next 3.x break us the way #1 did |
| 0004 | open | 2026-09-30 | gh CLI missing in the container; CI checked by hand | CI was read through the Codespace token, which local Docker lacks. A fix touches `.devcontainer/` (invariant 1). Also: CI after `b56adfa` was never checked |
| 0005 | open | 2026-09-30 | Move the `grass_on` test helper into conftest | Plan Task 3 copies it into `tests/test_sheep.py`; do this first |
| 0006 | open | 2026-10-05 | `regrowth_time=0` still takes one step to regrow | `get_eaten()` sets countdown 0 but grass only regrows in `step()`. Decide the intended behaviour, then test it |
| 0007 | open | 2026-09-30 | Pin down when eaten grass is edible again in the model | Grass eaten in step 10 is edible at step 40 only if sheep step before grass; plan Task 5 sets that order without a test |
| 0008 | open | 2026-09-30 | `test_python_is_3_12` rejects newer Pythons | Mesa needs >= 3.12; decide whether the exact pin is wanted |
| 0009 | parked | 2026-09-30 | Grass withering | Uneaten grass dies after a lifespan. Not in the sheep-grass spec; revisit after plan Task 6 |
