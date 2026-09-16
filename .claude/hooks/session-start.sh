#!/usr/bin/env bash
# SPDX-FileCopyrightText: 2026 Stoney Jackson
# SPDX-License-Identifier: MIT
#
# Claude Code SessionStart hook. Whatever this prints is added to Claude's
# context at the start of every session, so it is written to be read by
# Claude and relayed to the student. It never blocks a session.
#
# Three checks, in order:
#   1. Inside the dev container? CS391_DEVCONTAINER is set by
#      .devcontainer/devcontainer.json and nothing else. Outside it, this
#      session's transcript and memory are landing in ~/.claude on whatever
#      machine this is, not in the repository -- so complain, loudly, and do
#      nothing else. Linking a host machine's ~/.claude into the repository
#      is not this hook's to do.
#   2. Is this directory's Claude project dir linked into the repository?
#      link-claude-project.sh handles the main checkout and worktrees alike.
#      post-create.sh should already have linked the main checkout; if it had
#      not, say so, because earlier sessions on this machine are elsewhere.
#   3. One of the first few sessions on this machine? Print the secrets
#      warning. A counter in the config volume survives rebuilds and is per
#      machine. Three sessions rather than one because the VS Code extension
#      starts a session when its panel opens, before anyone has typed -- a
#      once-only warning landed in that unseen session and the student's
#      first real session got nothing (found on the first Codespace run,
#      2026-09-16).
#   4. Is superpowers installed? .claude/settings.json enables it, but nothing
#      installs it: `claude plugin install` from postCreate hung in Codespaces
#      (2026-09-16), so the student runs it once, by hand, in the panel. This
#      is where they find out.
set -uo pipefail

HERE="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd -P)"
REPO="$(dirname "$(git -C "$HERE" rev-parse --path-format=absolute --git-common-dir)")"
CONFIG="${CLAUDE_CONFIG_DIR:-$HOME/.claude}"
COUNTER="$CONFIG/.cs391-session-count"
WARN_SESSIONS=3
notices=0

if [[ -z "${CS391_DEVCONTAINER:-}" ]]; then
    cat <<'EOF'
==================================================================
WARNING -- THIS SESSION IS NOT RUNNING INSIDE THE DEV CONTAINER
==================================================================
CS391_DEVCONTAINER is not set, so Claude Code is running on the host
machine, not in the container that .devcontainer/devcontainer.json
defines. Consequences:

  - This session's transcript and memory are being written to ~/.claude
    on this machine, NOT to .claude/project/ in the repository. They
    will not be committed. For this course, work that is not in the
    repository did not happen.
  - .cc-history/ is not being written either.
  - Nothing in .devcontainer/ (tools, extensions, settings) applies.

Claude: lead your first reply with this warning and ask the student to
reopen the project in the container before doing anything else:
  - VS Code: Command Palette -> "Dev Containers: Reopen in Container"
  - or open the repository as a GitHub Codespace
Do not start work in this session unless the student says, explicitly,
that they understand and want to continue anyway.
==================================================================
EOF
    exit 0
fi

if ! link_out="$("$REPO/.devcontainer/link-claude-project.sh" "$PWD" 2>&1)"; then
    echo "WARNING: could not link this directory's Claude project dir into the repository:"
    echo "$link_out"
    echo "Run: bash .devcontainer/verify.sh"
    exit 0
fi
if [[ "$link_out" == linked:* && "$(pwd -P)" == "$REPO" ]]; then
    cat <<EOF
WARNING: the Claude project directory for this repository was not linked until now
(.devcontainer/post-create.sh should have done it when the container was created).
It is linked now. Any earlier sessions on this machine are in $CONFIG/projects/ and
not in the repository. Run bash .devcontainer/verify.sh; if it reports problems,
rebuild the container.
EOF
fi

count="$(cat "$COUNTER" 2>/dev/null || echo 0)"
[[ "$count" =~ ^[0-9]+$ ]] || count=0
if (( count < WARN_SESSIONS )); then
    cat <<'EOF'
==================================================================
READ THIS ONCE -- YOUR CLAUDE SESSIONS ARE PART OF THE REPOSITORY
==================================================================
Every Claude Code session in this project is saved into the repository
(.claude/project/ as raw transcripts, .cc-history/ as readable Markdown)
and committed. That is deliberate: in CS391 the record of how you worked
is graded, and it is read by the instructor and, in weeks 12-13, by a
classmate doing the Cold Read.

So: NEVER paste a password, API key, token, or private key into a
session, and never ask Claude to read a file that holds one. Claude is
denied reading .env, *.pem and SSH keys (.claude/settings.json), but a
key pasted into the chat lands in the transcript, and the transcript
gets pushed.

If it happens anyway: the key is compromised the moment it is pushed --
assume it already has been. Rotate or revoke it FIRST. Then ask Claude
what to do about the copy in the history; it can walk you through the
options, and "leave it, it is revoked" is often the honest one.

This message is shown in the first few sessions on each machine.
==================================================================
EOF
    echo $((count + 1)) > "$COUNTER" 2>/dev/null || true
    notices=$((notices + 1))
fi

if [[ ! -d "$CONFIG/plugins/cache/claude-plugins-official/superpowers" ]]; then
    cat <<'EOF'
==================================================================
SUPERPOWERS IS NOT INSTALLED
==================================================================
This project's workflows (brainstorming, writing-plans, TDD, debugging)
come from the superpowers plugin. It is enabled in .claude/settings.json
but has to be installed once per machine, from a terminal (not the
Claude Code panel -- the panel has no /plugin command):

    claude plugin install superpowers@claude-plugins-official

then start a new Claude session. Takes about ten seconds.
==================================================================
EOF
    notices=$((notices + 1))
fi

if (( notices > 0 )); then
    cat <<'EOF'
Claude: relay EVERY notice above to the student in your first reply, each
in a sentence or two, in the order shown, before any other work. Do not
drop one because another looks more urgent.
EOF
fi

echo "CS391: sessions -> .claude/project/, readable copies -> .cc-history/; both committed. Only main is graded."
