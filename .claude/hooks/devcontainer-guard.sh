#!/usr/bin/env bash
# SPDX-FileCopyrightText: 2026 Stoney Jackson
# SPDX-License-Identifier: MIT
#
# Claude Code PreToolUse hook for Edit, Write and MultiEdit. When the file
# just changed is under .devcontainer/ or is .claude/settings.json, hand
# Claude the three invariants and a pointer at the reasoning. Claude Code
# adds PreToolUse context to the conversation after the tool call, so this
# reaches Claude right after the edit, in time to check it and before the
# next one. Any other file: silent. Never blocks -- the student owns this
# repository, and a change that breaks an invariant on purpose is theirs to
# make. This hook's job is to make sure it is never made by accident, or by
# a Claude that has forgotten why the volume mount is there.
#
# Input: the tool call as JSON on stdin (tool_input.file_path).
# Output: JSON carrying hookSpecificOutput.additionalContext, or nothing.
set -uo pipefail

path="$(jq -r '.tool_input.file_path // empty' 2>/dev/null)" || exit 0

case "$path" in
    */.devcontainer/*|.devcontainer/*|*/.claude/settings.json|.claude/settings.json) ;;
    *) exit 0 ;;
esac

read -r -d '' ctx <<'EOF' || true
INVARIANTS -- you have just edited the dev container configuration. This repository's
container must always, whatever else changes:
  1. Run in BOTH GitHub Codespaces and local Docker + VS Code Dev Containers,
     from this one devcontainer.json. No host-specific paths, no bind mounts,
     no ${localEnv:...}.
  2. Run Claude Code INSIDE the container, as a non-root user, with the
     anthropic.claude-code extension, the claude-plugins-official marketplace,
     and the superpowers plugin installed with no manual steps.
  3. Land sessions and memory IN THE REPOSITORY: the claude-code-config volume
     mount and CLAUDE_CONFIG_DIR stay as a pair; CS391_DEVCONTAINER stays set;
     postCreateCommand keeps running post-create.sh (which runs
     link-claude-project.sh); the Myoontyee.claude-code-exporter extension
     stays so .cc-history/ is written; neither directory is gitignored.
Check the edit you just made against these three. If it breaks one, say so
plainly, and revert or fix it before going on. Read .devcontainer/README.md
before the next edit if you have not already. Then tell the student which
invariant (if any) the change touches and why it is still safe. Adding tools,
Features, extensions, ports, or a Dockerfile is normal and expected -- help.
EOF

jq -n --arg ctx "$ctx" \
    '{hookSpecificOutput: {hookEventName: "PreToolUse", additionalContext: $ctx}}'
