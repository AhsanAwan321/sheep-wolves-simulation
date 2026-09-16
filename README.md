<!--
SPDX-FileCopyrightText: 2026 Stoney Jackson
SPDX-License-Identifier: MIT
-->
# CS391 project

This is your project repository for CS 391 (Fall 2026). Everything about the
project lives here: the code, the specs and plans, and every Claude Code
session you have while working on it. **What is on `main` is what is graded.**
The one thing that goes elsewhere is the Studio Log, a report you write every
two weeks and upload to Kodiak.

Replace this paragraph with what the project is. Keep the rest of this file
until you know why each part is here.

## Open it

The environment is a file in this repository, `.devcontainer/devcontainer.json`.
Open the repository either way and you get the same tools, with Claude Code
already installed.

**In the cloud, nothing to install:** the green **Code** button → **Codespaces**
→ **Create codespace on main**. When you are done, stop it at
<https://github.com/codespaces> — it bills against your own monthly allowance,
and stopping is not deleting.

**On your machine:** with Docker Desktop running and the **Dev Containers**
extension in VS Code, clone the repository, open the folder, and choose
**Reopen in Container**.

Then open the Claude Code panel (the spark icon), **Sign in**, and follow the
browser. Once per machine: your sign-in survives rebuilds. If the browser says
you are signed in but the panel keeps waiting, copy the code the browser shows
and paste it into the panel — common in Codespaces, not a problem with your
account.

Then one more once-per-machine step, in a **terminal** (Ctrl+`): install the
superpowers plugin, which the course's workflows come from, and start a new
Claude session afterwards:

```bash
claude plugin install superpowers@claude-plugins-official
```

Claude will remind you if you forget; it takes about ten seconds.

To check that everything is as it should be:

```bash
bash .devcontainer/verify.sh
```

The first time Claude Code starts here it prints a warning about secrets. Read
it. It is shown once per machine, and it is the one thing in this file that can
cost you something.

## How work is submitted

Push to `main`. That is the whole procedure, for everything but the Studio Log:

| What | Where | When |
|---|---|---|
| The project | anywhere in the repository | continuously; checkpoints every two weeks |
| Specs and plans | `docs/superpowers/specs/`, `docs/superpowers/plans/` | as you go — superpowers writes them there |
| Studio Logs | **Kodiak**, not here — template and guide are in its *Guides and Templates* module | 9:00 AM on the due date |
| Claude Code sessions | `.claude/project/`, `.cc-history/` | automatic — just commit them |
| Tests | wherever your stack keeps them; `scripts/test` runs them | CI runs `scripts/test` on every push to `main` |

Commit often and push often. A repository whose only commits land on
Wednesdays is telling on itself (project guide, *Working in Studio*). Ask
Claude to run the git workflow — commit messages, branches, merging back to
`main` — that is exactly what it is good at, and it will explain what it is
doing if you ask.

**Do not force-push `main`.** Claude is configured not to; you should not
either.

The rubric your checkpoints are scored on is in `docs/course/project-guide.md`,
the Studio Log rubric in `docs/course/studio-log-guide.md`. Claude has read
both.

## Your sessions are in the repository

`.claude/project/` holds every Claude Code session as a raw transcript, and
Claude's memory for this project; `.cc-history/` holds the same sessions as
readable Markdown. Both are committed on purpose: the record of how you worked
is what the course grades, and it is read by the instructor and, late in the
term, by one classmate.

So never paste a password, key, or token into a session, and never point Claude
at a file that holds one. Keep secrets in `.env`, which is git-ignored and which
Claude is denied reading. If a secret gets into a session anyway:
**rotate it first**, then ask Claude what to do about the copy in the history.

## Changing the environment

You will. Your stack needs tools this container does not have. Before you or
Claude touch `.devcontainer/`, read
[`.devcontainer/README.md`](.devcontainer/README.md): what every line does,
which three things must not change, how to add a tool, what Claude can and
cannot do in here, and what it can reach on GitHub with your credentials.
Claude will restate the invariants whenever it edits those files — that is a
hook, and the README explains that too.

## A word about safety

This starting point was put together with reasonable care: Claude runs inside
a container rather than on your machine, as a non-root user, with no access to
your computer's files or to Docker, and it is denied reading the files secrets
usually live in. That is a sensible baseline. It is not a guarantee. Nothing is
100% safe, mistakes are possible, and from the moment you start changing this
repository — which is the point of it — its safety and security are yours. The
course is, among other things, about learning to make those judgments.

## Licenses

The starter is offered as-is, without warranty, under two licences, and every
file says which at the top: the configuration and scripts are **MIT**
(`LICENSES/MIT.txt`); the course documents in `docs/course/` and the Studio Log
template are **CC-BY-4.0** (`LICENSES/CC-BY-4.0.txt`). The layout follows the
[REUSE](https://reuse.software) convention — that is what `LICENSES/` and
`REUSE.toml` are.

Your own work — code, sessions, logs — is yours, and carries no licence until
you choose one. When you want to, ask Claude what the options mean.
