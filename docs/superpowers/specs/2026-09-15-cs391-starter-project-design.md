<!--
SPDX-FileCopyrightText: 2026 Stoney Jackson
SPDX-License-Identifier: CC-BY-4.0
-->

# CS391 Starter Project — Design

Date: 2026-09-15
Status: Approved in conversation 2026-09-15; amended at planning (see *Amendments*); not yet implemented

## Purpose

One repository template from which the 28 CS391 project repositories are
created. It gives every student the same starting point: a dev container that
runs identically in GitHub Codespaces and in local Docker + VS Code, with Claude
Code inside it, and with **every Claude session and memory committed to the
repository** so that the repository alone is the record of the project — code,
process artifacts, sessions, and Studio Logs — and all grading happens in a
clone of `main`.

Students own the repository from day one. They will change the container for
their stack. The template's job is to make the few things that must not change
hard to change by accident, and to make everything else theirs.

## Decisions (2026-09-15, Stoney)

- Sessions **and** memory in the repo, not gitignored, via the symlink pattern
  this repository already uses (`.devcontainer/link-claude-project.sh`).
- The **Claude Code Exporter** stays, writing readable Markdown to `.cc-history/`
  at the repo root, committed. Two records of the same sessions: JSONL is
  complete, Markdown is readable.
- **Studio Logs live in the repository**, not on Kodiak. One mechanism: a student
  who does not push has not submitted anything, log or project. The five Kodiak
  Studio Log assignments become *No submission*, like the checkpoints.
- **Only work pushed to `main` is submitted.** Said in the README.
- **Warn, do not block.** Claude complains loudly when it is not in the
  container or when the invariants are threatened; it never refuses to work.
- **MIT** for the starter's code and configuration; **CC-BY-4.0** for the
  included course documents. REUSE-compliant, so the two licenses are visible per
  file and students see that a repository can carry more than one.
- Disclaimer in the README: a reasonable, best-effort safe base; nothing is 100%;
  once they own it, safety and security are theirs.
- No network firewall by default. `--dangerously-skip-permissions` is allowed
  and explained: the container is the blast radius.

## Invariants

The three things the container must always do, whatever else a student changes:

1. **Runs in both places** — GitHub Codespaces, and local Docker + VS Code + Dev
   Containers — from the same `.devcontainer/devcontainer.json`.
2. **Claude Code runs inside the container**, as a non-root user, with the
   official VS Code extension, the official marketplace, and superpowers
   installed without manual steps.
3. **Sessions and memory land in the repository.** `~/.claude/projects/<slug>/`
   is a symlink to `<repo>/.claude/project/`, and `.cc-history/` is written at the
   repo root. Neither is gitignored.

Everything else — base image, features, extensions, tools, ports — is the
student's.

## Repository layout

```
README.md                      student-facing: what this is, open it two ways,
                               submit by pushing to main, stop your codespace,
                               disclaimer, licenses
CLAUDE.md                      agent-facing: invariants, where sessions live,
                               course conventions, how to complain
LICENSES/MIT.txt
LICENSES/CC-BY-4.0.txt
REUSE.toml                     license info for files that cannot carry a header
.gitattributes                 *.jsonl -diff linguist-generated
.gitignore                     .env, .env.*, .claude/worktrees/, OS noise;
                               NOT .claude/project, NOT .cc-history
.devcontainer/
  devcontainer.json            the reference JSON from the 9/9 handout, grown up
  README.md                    goals, invariants, implementation, how to add a
                               tool, what the hooks do, credentials, the
                               trust boundary, options (firewall, OAuth token)
  post-create.sh               chown the fresh volume, safe.directory, then link
  link-claude-project.sh       symlink ~/.claude/projects/<slug> -> .claude/project
  verify.sh                    one command: is my environment right?
.claude/
  settings.json                enabledPlugins, permissions.deny, hooks
  hooks/
    session-start.sh           the checks and the warnings (below)
    devcontainer-guard.sh      PreToolUse on .devcontainer/** — restate invariants
  project/                     Claude Code's project dir (sessions, memory/)
    memory/MEMORY.md           seeded with the invariants
.cc-history/                   Exporter output; .gitkeep so the dir exists
.github/workflows/test.yml     runs `scripts/test`; green/red per repo
scripts/test                   the one declared test command; student edits it
docs/
  course/
    project-guide.md           copy, CC-BY-4.0
    studio-log-guide.md        copy, CC-BY-4.0, edited for in-repo submission
  studio-logs/
    README.md                  naming: YYYY-MM-DD.md; the template beside it
    studio-log.md              the template
  superpowers/
    specs/README.md            "specs go here" — the path the survey reads
    specs/2026-09-15-cs391-starter-project-design.md   this document
    plans/README.md
```

This design ships in the template, at the path superpowers writes specs to by
default, so the student's first spec sits beside the one that produced their
environment — and a future Claude asked to change the container finds the
reasoning where it looks for reasoning. It is a copy, CC-BY-4.0; this
repository's version stays the source.

## The dev container

`devcontainer.json`, from the handout's reference with these additions:

| Key | Value | Why |
|---|---|---|
| `image` | `mcr.microsoft.com/devcontainers/base:ubuntu` | what students saw 9/9; no Dockerfile until they need one |
| `features` | `ghcr.io/anthropics/devcontainer-features/claude-code:1.0` | Claude Code, Anthropic's own feature |
| `remoteUser` | `vscode` | non-root |
| `mounts` | `claude-code-config-${devcontainerId}` → `/home/vscode/.claude` | login and plugins survive rebuilds |
| `containerEnv` | `CLAUDE_CONFIG_DIR=/home/vscode/.claude`, `TZ=America/New_York`, `CS391_DEVCONTAINER=1` | the pair that keeps the login; Eastern clock; the marker the hook checks first |
| `postCreateCommand` | `bash .devcontainer/post-create.sh` | chown the fresh volume, `safe.directory`, then the symlink |
| `customizations.vscode.extensions` | `anthropic.claude-code`, `Myoontyee.claude-code-exporter` | the two extensions, never installed by hand again |

No `.mcp.json`, no `enableAllProjectMcpServers`, no docker socket, no host bind
mounts.

**Base image vs. Dockerfile.** `sudo` works at runtime (see *Amendments*), so
`sudo apt-get install` is the quick way to try a tool and a Feature or a
`Dockerfile` is the way to keep it. `.devcontainer/README.md` shows all three in
that order of preference — a Feature is the answer for almost everything a
student will want (Python, Node, Go, Java, Docker-outside-of-Docker are all
Features).

## Claude Code configuration (`.claude/settings.json`)

- `enabledPlugins: { "superpowers@claude-plugins-official": true }`. The
  official marketplace self-registers on first start; this installs superpowers
  into the volume on the first session and keeps it. If the first-session
  install turns out to need the marketplace declared, add
  `extraKnownMarketplaces`; if it needs a CLI step, `postCreateCommand` gains
  `claude plugin install superpowers@claude-plugins-official`. Decide at build,
  not now.
- `permissions.deny`: `Read(./.env)`, `Read(./.env.*)`, `Read(**/*.pem)`,
  `Read(**/id_rsa*)`, `Read(**/id_ed25519*)`, `Bash(git push --force*)`,
  `Bash(git push -f *)`. Enforced in every permission mode.
- `hooks`: `SessionStart` → `session-start.sh`; `PreToolUse` matcher
  `Edit|Write|MultiEdit` → `devcontainer-guard.sh`.

## Hooks

**`session-start.sh`** runs at every session start and injects context. In order:

1. **Not in the container.** `CS391_DEVCONTAINER` unset → a block that says, in
   capitals, that this session is running outside the dev container, that its
   transcript and memory are landing in `~/.claude` on this machine and not in
   the repository, that nothing done here is part of the project record, and
   how to fix it (Reopen in Container / open a Codespace). `CLAUDE.md` tells
   Claude to lead its first reply with this and ask before doing anything else.
2. **Symlink missing or wrong.** For the current cwd — main checkout or a
   worktree under `.claude/worktrees/` — compute the slug, and if
   `~/.claude/projects/<slug>` is not a symlink to the repo's `.claude/project/`,
   create it (worktrees) or warn (main checkout, where `postCreateCommand`
   should have done it). Worktree sessions share the main project directory:
   sessions are UUID-named so nothing collides, and memory is one set.
3. **First start on this machine.** Marker file in the volume absent → the
   secrets warning, once: sessions are committed; the instructor reads them and,
   in weeks 12–13, a classmate does; never paste a key or let Claude read one;
   if it happens, the key is compromised the moment it is pushed — rotate it
   first, then ask Claude what to do about the history. Also printed in the
   README.

**`devcontainer-guard.sh`** fires before any edit to `.devcontainer/**` or
`.claude/settings.json` and returns the three invariants as additional context,
so a change that would break one is argued against in the moment, with the
reasoning from `.devcontainer/README.md` — not by a Claude that has forgotten
why the mount is there. It never blocks.

**Trust boundary.** These hooks are shell scripts that run on every machine that
opens the repository, as the student, inside the container. They are the
instructor's at template creation and the student's afterwards. Said in
`.devcontainer/README.md`.

## Where things land, and who reads them

| Thing | Path | Committed | Read by |
|---|---|---|---|
| Session transcripts | `.claude/project/*.jsonl` | yes | survey tooling; instructor when needed |
| Memory | `.claude/project/memory/` | yes | Claude, every session |
| Readable sessions | `.cc-history/*.md` | yes | instructor, Cold Read partner |
| Studio Logs | `docs/studio-logs/YYYY-MM-DD.md` | yes | instructor, on the Kodiak due date, from `main` |
| Specs and plans | `docs/superpowers/{specs,plans}/` | yes | survey tooling (Process artifacts) |
| Tests | wherever the student puts them; `scripts/test` runs them | yes | CI (Verification) |
| Login, plugins | volume | no | — |

`.gitattributes` marks `*.jsonl` `-diff linguist-generated` so PR diffs and the
language bar are not swamped. Size expectation from this repository: ~85 MB for
two weeks of heavy use, 6 MB for the largest file — a student semester stays
well under GitHub's limits.

## Grading alignment

The checkpoint rubric — Movement, Process artifacts, Verification — becomes
legible per repository:

- **Movement**: commits on `main`, timestamps from GitHub's activity API, which
  records push time (commit dates are forgeable, push events are not).
- **Process artifacts**: `docs/superpowers/specs/` and `plans/` exist from day
  one, so "present and revised" is a `git log` on a fixed path.
- **Verification**: `.github/workflows/test.yml` runs `scripts/test` on every
  push to `main`. The template's `scripts/test` exits 0 with a message saying no
  tests exist yet — a green check that is honest about being empty. The survey
  reads the check status.

The workflow also covers the course description's promise of "integration of AI
into version control and continuous integration workflows", which
`docs/backlog.md` lists as uncovered.

**Studio Logs.** `docs/course/studio-log-guide.md` is the live guide with two
edits: *Template* points at `docs/studio-logs/studio-log.md`; *Due* keeps the
date and adds "on `main`, in `docs/studio-logs/`, named by the due date." The
72-hour grace period is read from push time, same as Movement.

## Documentation

Three documents, three readers:

- **`README.md`** (student). What this is; open it in Codespaces or locally
  (the handout's Part 2/3 in ten lines, plus its failure table); sign-in happens
  once per machine; **only `main` is submitted** — use Claude to run the git
  workflow; the Studio Log path; stop your codespace; the secrets warning; the
  disclaimer; the licenses; a link to `.devcontainer/README.md` for how the
  container works and what it does about credentials.
- **`.devcontainer/README.md`** (student and agent, when changing the container).
  Goals; the three invariants and why each exists; what every key in
  `devcontainer.json` does, including the mount + `CLAUDE_CONFIG_DIR` pair and the
  once-only post-rebuild sign-out; how to add a tool (Feature, then Dockerfile);
  what the hooks do; GitHub credentials in each place and what Claude can
  therefore push to; the trust boundary; `--dangerously-skip-permissions` and
  why it is fine here; options not taken (network firewall, `CLAUDE_CODE_OAUTH_TOKEN`
  as a Codespaces secret) and when to take them.
- **`CLAUDE.md`** (agent). The invariants; where sessions and memory live and
  that they are committed; the course conventions (specs before code, plans,
  tests, commit often, push to `main`); lead with the hook's warning if there is
  one; before changing `.devcontainer/` read its README and say which invariant
  the change touches.

## Licensing

REUSE: `LICENSES/MIT.txt`, `LICENSES/CC-BY-4.0.txt`, an SPDX header
(`SPDX-FileCopyrightText: 2026 Stoney Jackson`, `SPDX-License-Identifier: …`) on
every file the template ships that can carry a comment; `REUSE.toml` for those
that cannot (`.gitkeep`, `LICENSES/`, `.cc-history/**` and `.claude/project/**`
declared as not the template's). MIT for code and configuration; CC-BY-4.0 for
`docs/course/*` and `docs/studio-logs/studio-log.md`. `reuse lint` passes at
template creation and is not run in CI — student content is theirs and unlicensed
until they choose. The README says so in two sentences, and that Claude can
explain the choices.

## Creating the 28 repositories

The starter's source is `courses/cs391/starter/` in this repository, the way
`courses/cs391/corpus/` is the source of the live corpus. The 28 repositories
are created directly from that directory by CS351's scripts, which are already
generic: `make-roster.py` derives `cs391-01-<last>-<initial>` from the
`section` column and stamps it into `private/students.csv`'s empty `repo_name`
column; `create-student-repos.sh --org wne-cs391-f26 --infra
courses/cs391/starter` creates each private repository, pushes the directory
as `main`, and invites the student with push access — re-runnable, with
report-and-skip. Run through `scripts/gh-as wne-cs391-f26`. No GitHub template
repository: the source of truth is here, and a second copy would drift.
Instructor access to all 28 comes from org ownership; Cold Read access in
weeks 12–13 is a later grant.

## Rollout

1. Push `courses/cs391/starter/` to a scratch repository on Stoney's account;
   open it in a fresh Codespace and in local Docker; run `verify.sh` in both;
   confirm the symlink, the Exporter, superpowers, and the hooks fire — the 9/9
   plan's rule: run it, do not reread it.
2. Fix what that finds, in `courses/cs391/starter/`.
3. Create the 28 repositories; announce the repository name in class (9/16 or
   the next meeting) — no announcement needed if the room hears it.
4. Kodiak: the five Studio Log assignments → *No submission*; re-post the
   Studio Log guide. Session plan for the Studio where students first open it:
   clone or Codespace, sign in once, `verify.sh`, first commit.

## Out of scope

Survey tooling (reads push times, check status, spec paths — a later spec); the
Cold Read access grant; the 9/16 demo session plan, which shows this repository
but is its own file.

## Amendments (planning, 2026-09-15)

- **`sudo` stays; no `no-new-privileges`.** Anthropic's `claude-code` Feature
  does not create `~/.claude`, so with `image:` and no Dockerfile the config
  volume's mount point is created root-owned and Claude Code cannot write to
  it. Without `sudo` the only fix is a Dockerfile, which the spec avoids.
  `post-create.sh` runs one `sudo chown` on a fresh volume. The side effect is
  the right default for students anyway: `sudo apt-get install` works for
  trying a tool. Root inside the container is still inside the container — no
  docker socket, no host mounts.
- **`post-create.sh`** replaces the inline `postCreateCommand`, so the three
  create-time steps carry comments and a license header.
- **No GitHub template repository.** Repositories are created from
  `courses/cs391/starter/` by CS351's existing scripts (above).
- **The starter's tests live in this repository**, at
  `courses/cs391/scripts/tests/test-starter.sh`, not in the template — a
  student's repository should not carry the instructor's test harness for the
  instructor's scripts.

## Open questions

None blocking. Two to settle at build time, both noted above: whether
`enabledPlugins` alone installs superpowers on first start, and whether the
Exporter's watcher follows the symlink in a fresh container as it does here.
