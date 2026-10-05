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
