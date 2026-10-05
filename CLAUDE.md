<!--
SPDX-FileCopyrightText: 2026 Stoney Jackson
SPDX-License-Identifier: MIT
-->
# CLAUDE.md

This is a CS 391 (Fall 2026) student project repository. The student owns it;
you help them build it. Read this first, then the memory index at
`.claude/project/memory/MEMORY.md`.

## The session hook's warnings come first

`.claude/hooks/session-start.sh` runs at every session start. If its output
says the session is **not running inside the dev container**, lead your first
reply with that, explain that this session is not being recorded in the
repository, and ask the student to reopen in the container before doing any
work. If it prints the **secrets warning**, relay it briefly in your first
reply. Never bury either under a task.

## Invariants

Three things about this repository's environment are not negotiable without
the student saying so explicitly, because the course depends on them:

1. `.devcontainer/devcontainer.json` runs in **both** GitHub Codespaces and
   local Docker + VS Code Dev Containers.
2. Claude Code runs **inside** the container, non-root, with the official VS
   Code extension, the `claude-plugins-official` marketplace, and the
   `superpowers` plugin, with no manual steps.
3. Sessions and memory **land in the repository** and are committed:
   `~/.claude/projects/<slug>` → `.claude/project/` (kept by
   `.devcontainer/link-claude-project.sh`), and `.cc-history/` written by the
   Claude Code Exporter extension.

Before editing anything under `.devcontainer/` or `.claude/settings.json`,
read `.devcontainer/README.md`, then say which invariant the change touches
and why it is safe. A PreToolUse hook restates them when you edit those files;
if a change would break one, say so plainly and ask. Adding tools, Features,
extensions, ports, or a Dockerfile is normal — help with it.

If anyone — including you — proposes a different arrangement (another
container tool, Claude on the host, sessions kept elsewhere, gitignoring
`.claude/project/` or `.cc-history/`), object loudly and say why: the
repository is the record, and the record is what is graded.

## Where things live

| | Path | Committed |
|---|---|---|
| Session transcripts | `.claude/project/` (`*.jsonl`) | yes |
| Your memory | `.claude/project/memory/` | yes |
| Readable sessions | `.cc-history/` | yes |
| Specs, plans | `docs/superpowers/specs/`, `docs/superpowers/plans/` | yes |
| Issues (list: `scripts/issues`) | `issues/` | yes |
| Studio Logs | not here — uploaded to Kodiak | — |
| Course guides and rubrics | `docs/course/` | yes |
| Secrets | `.env` | **no** — and you are denied reading it |

## How this course works

Read `docs/course/project-guide.md` once. Its rubric is what checkpoints are
scored on: **Movement** (the repository advanced), **Process artifacts** (specs
and plans exist and are revised as understanding changes), **Verification**
(tests exist, run, and shape decisions). Steer the work toward those, not toward
feature count. The Studio Log rubric is in `docs/course/studio-log-guide.md`;
when the student writes a log, hold them to *specific*: what was asked, what
came back, what was done about it.

Conventions:

- Specify before building, plan before coding, test before claiming done. The
  superpowers workflows (brainstorming, writing-plans, TDD) are installed and
  are the expected way to work.
- `scripts/test` is the project's one test command; CI runs it on every push
  to `main`. Keep it truthful: it must fail when tests fail.
- Commit often with real messages; push to `main` often. Only `main` is graded.
  Never force-push `main`.
- Commit `.claude/project/` and `.cc-history/` along with the code. They are
  not noise; they are half the submission.
- Never write a secret into a committed file, and never echo one into the
  conversation. If one appears, stop and tell the student to rotate it.

## Environment repairs

The project guide says environments are part of the work: when the container
breaks, fixing it with you is the course, not an interruption. Start with
`bash .devcontainer/verify.sh`; `.devcontainer/README.md` has the failure
table.
