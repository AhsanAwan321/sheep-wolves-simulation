<!--
SPDX-FileCopyrightText: 2026 Stoney Jackson
SPDX-License-Identifier: MIT
-->
# The dev container

Read this before changing anything in this directory. It says what the
container is for, which three things must not change, what every line of
`devcontainer.json` does, how to add what your project needs, and what Claude
can reach from in here. It is written for you and for Claude. The design
behind it is `docs/superpowers/specs/2026-09-15-cs391-starter-project-design.md`.

## Goals

1. **The environment is a file in the repository.** Anyone who opens this
   repository — you, on another machine, in November — gets the same tools.
2. **Claude Code runs inside the container**, not on your machine. The
   container is the blast radius: whatever Claude does, it does to a
   disposable Linux box that can see this repository and nothing else of yours.
3. **The repository is the record.** Every Claude session and Claude's memory
   for this project are files in the repository, committed like code. In
   CS391 that record is graded.

## The three invariants

Whatever else you change, the container must still:

| | Invariant | What keeps it |
|---|---|---|
| 1 | Run in **both** GitHub Codespaces and local Docker + VS Code Dev Containers, from this one `devcontainer.json` | no host paths, no bind mounts, no `${localEnv}`; everything comes from the image, Features, and the repository |
| 2 | Run Claude Code **inside** the container, non-root, with the official extension, the official marketplace, and superpowers, with no manual steps | the `claude-code` Feature; `remoteUser`; `customizations.vscode.extensions`; `.claude/settings.json` → `enabledPlugins` |
| 3 | Land sessions and memory **in the repository**, committed | the config volume + `CLAUDE_CONFIG_DIR` pair; `CS391_DEVCONTAINER`; `post-create.sh` → `link-claude-project.sh`; the Exporter extension; `.gitignore` NOT ignoring `.claude/project/` or `.cc-history/` |

Everything else — image, Features, tools, extensions, ports, a Dockerfile — is
yours. `verify.sh` checks the invariants; run it after any change.

## `devcontainer.json`, key by key

| Key | Value | Why |
|---|---|---|
| `image` | `mcr.microsoft.com/devcontainers/base:ubuntu` | A plain Ubuntu with git, curl, jq, sudo, and a `vscode` user. Nothing project-specific; that is yours to add. |
| `features` → `node` | the devcontainers Node Feature | Node and npm, which Claude Code needs. Listed first on purpose: Anthropic's Feature cannot get npm from apt on this image any more. |
| `features` → `claude-code` | Anthropic's dev container Feature | Installs Claude Code into the image at build time. |
| `remoteUser` | `vscode` | You and Claude work as a normal user. `sudo` works, for trying things; see *Adding tools*. |
| `mounts` | a named volume at `/home/vscode/.claude` | Claude Code's sign-in, settings, and plugins live here, and a volume survives rebuilds. Named per container (`${devcontainerId}`), so two projects never share one. |
| `containerEnv.CLAUDE_CONFIG_DIR` | `/home/vscode/.claude` | **Goes with the mount.** Claude Code keeps your token in `~/.claude/` but your *account* in `~/.claude.json`, beside that directory, not in it. Without this variable you are signed out on every rebuild while the volume looks fine. Both lines or neither. |
| `containerEnv.TZ` | `America/New_York` | Otherwise everything in the container — commit times, `date`, Claude's idea of today — is UTC. |
| `containerEnv.CS391_DEVCONTAINER` | `1` | The marker the session hook checks. Set here and nowhere else; that is how Claude knows it is not on your laptop. |
| `postCreateCommand` | `bash .devcontainer/post-create.sh` | Once per container build: own the volume, mark the workspace safe for git, link Claude's project directory into the repository. |
| `customizations.vscode.extensions` | `anthropic.claude-code`, `Myoontyee.claude-code-exporter` | Installed by the file, on every machine, so nobody installs them by hand. The Exporter is **third-party** — not an Anthropic product — and writes `.cc-history/`. |

**The one-time sign-out.** The first rebuild after the volume is created cannot
keep a sign-in that happened before the volume existed. Sign in again, once;
every later rebuild keeps it.

## What the scripts do

- **`post-create.sh`** — see the table. Its `sudo chown` is there because
  Docker creates a fresh volume's mount point root-owned when the image has no
  directory to inherit from; it runs once per volume, and it is the reason
  `sudo` is kept.
- **`link-claude-project.sh [dir]`** — Claude Code stores sessions and memory
  for a directory at `$CLAUDE_CONFIG_DIR/projects/<slug>/`, where the slug is
  the directory's path with every non-alphanumeric character turned into `-`,
  and offers no setting to move it. This replaces that directory with a symlink
  to `.claude/project/` in the repository. Worktrees under `.claude/worktrees/`
  get their own slug linked to the same place. Idempotent; it merges rather than
  deletes anything it finds in the way.
- **`verify.sh`** — one command that checks all of the above. Run it whenever
  something feels off, and after any change here.

## What the hooks do

`.claude/settings.json` registers two hooks: shell scripts Claude Code runs at
lifecycle events. They run on every machine that opens this repository, as
you, inside the container. The instructor wrote them for the template; from
the moment you own the repository they are yours, like everything else in it —
which is also the reason to read a hook before accepting one from anyone.

- **`.claude/hooks/session-start.sh`** (SessionStart) — complains, loudly, if
  the session is not inside the container; links the current directory's
  Claude project dir into the repository (main checkout or worktree); prints
  the secrets warning in the first few sessions on a machine; says so if
  superpowers is not installed yet. Never blocks.
- **`.claude/hooks/devcontainer-guard.sh`** (PreToolUse on Edit, Write and
  MultiEdit) — right after a file under `.devcontainer/` or
  `.claude/settings.json` is edited, hands Claude the three invariants and
  points it here, so the edit is checked before the next one. Never blocks.

`.claude/settings.json` also carries `permissions.deny`: Claude may never read
`.env`, `.env.*`, `*.pem`, or SSH private keys, and may never `git push
--force`. Deny rules hold in every permission mode, including
`--dangerously-skip-permissions`. Extend the list when your project has more
files like these.

## Adding tools

Your stack needs things this image does not have. In order of preference:

1. **A Feature.** Most tools have one — Python, Node, Go, Java, Rust, .NET,
   Docker-outside-of-Docker, database clients. Add a line under `features`
   and rebuild. Browse <https://containers.dev/features>.
2. **A Dockerfile.** For apt packages or anything without a Feature: add
   `.devcontainer/Dockerfile` beginning
   `FROM mcr.microsoft.com/devcontainers/base:ubuntu`, and replace
   `"image": …` with `"build": { "dockerfile": "Dockerfile" }`. Ask Claude; it
   will restate the invariants as it edits.
3. **`sudo apt-get install …` in the terminal.** Works immediately — and is
   gone on the next rebuild. Fine for trying something; not fine as the way
   your project gets its tools. Move it into 1 or 2 once you know you need it.

CI is separate: `.github/workflows/test.yml` runs `scripts/test` on a plain
`ubuntu-latest` runner, not in this container. When your tests need your
stack, add its setup step there, or switch the job to `devcontainers/ci`,
which runs inside this very container.

## Credentials, and what Claude can reach

**GitHub.** In a Codespace, git is authenticated with a token GitHub creates
for that codespace, scoped to this repository. Locally, VS Code forwards your
machine's GitHub credential into the container — so anything running in here,
Claude included, can push to any repository your account can. That is the
normal arrangement on a personal machine; it is worth knowing.

**Claude.** Your sign-in lives in the config volume, per machine, and nowhere
in the repository. A rebuild keeps it; deleting the volume (or the codespace)
is the only thing that does not.

**Your computer.** Nothing. No home directory, no Docker socket, no bind
mounts. Claude sees this repository and the container's own filesystem.

## `--dangerously-skip-permissions`

Claude Code's mode that stops asking before each action. On a laptop that is a
bad idea. In here it is what the container is *for*: the worst Claude can do,
it does to a disposable box, and the deny list above still holds. Use it when
the asking becomes the bottleneck, and know that the seat belt is the
container, not the prompts.

## Options not taken

- **A network firewall.** Anthropic's reference container can restrict outbound
  traffic to an allow-list. Not here: it breaks every package install until the
  registry is allow-listed, and every stack has a different registry. If your
  project handles something sensitive, ask Claude about `init-firewall.sh`.
- **`--security-opt=no-new-privileges`.** Would disable `sudo` entirely. Not
  here: a fresh volume needs one `chown`, and being able to `apt-get install`
  something to try it is worth more to a student than the marginal hardening.
  Root inside the container is still inside the container.
- **A Codespaces secret for the Claude sign-in.** `claude setup-token` yields a
  long-lived token you can store as a Codespaces *user* secret named
  `CLAUDE_CODE_OAUTH_TOKEN`, which signs Claude in without the browser. Useful
  if the sign-in callback never works for you. Never commit it.
- **MCP servers.** A `.mcp.json` would give Claude new tools on every machine
  that opens the repository. Ship none; if you add one, know that.

## When it does not work

| What you see | What it is |
|---|---|
| No **Reopen in Container** | The **Dev Containers** extension is not installed in VS Code |
| "Cannot connect to the Docker daemon" | Docker Desktop is not running |
| Browser signed in, panel still waiting | Copy the code from the browser, paste it in the panel |
| Signed out after a rebuild | Once, the first time: expected. Every time: `CLAUDE_CONFIG_DIR` and the mount disagree — run `verify.sh` |
| Claude says it is not in the container | It is not. Reopen in Container, or open a Codespace |
| `verify.sh`: "is writable" fails | `post-create.sh` did not run; run `bash .devcontainer/post-create.sh` |
| `verify.sh`: the `-> .claude/project` line fails | run `bash .devcontainer/link-claude-project.sh`, then start a new Claude session |
| Claude says superpowers is not installed | Expected once per machine: in a terminal, `claude plugin install superpowers@claude-plugins-official`, then a new session. Not the panel — it has no `/plugin` command — and not at build time, where `claude` hangs without a terminal in Codespaces |
| `.cc-history/` is empty | Open the Claude Code Exporter sidebar and run its export; check the extension is installed |
| Everything is slow and it is Windows | Clone into the WSL2 filesystem, not `/mnt/c` |
