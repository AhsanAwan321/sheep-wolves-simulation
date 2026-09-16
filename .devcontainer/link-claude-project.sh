#!/usr/bin/env bash
# SPDX-FileCopyrightText: 2026 Stoney Jackson
# SPDX-License-Identifier: MIT
#
# Point Claude Code's per-project directory into this repository.
#
# Claude Code keeps the session transcripts and the memory for a working
# directory at $CLAUDE_CONFIG_DIR/projects/<slug>/, where <slug> is the
# directory's absolute path with every character that is not a letter or a
# digit turned into a dash. It offers no setting to move that directory. This
# script replaces it with a symlink to <repo>/.claude/project/, so sessions
# and memory are files in the repository and get committed with the code.
#
#     link-claude-project.sh            # for the repository root
#     link-claude-project.sh <dir>      # for a worktree of it
#
# Every directory of this repository -- the main checkout and any worktree
# under .claude/worktrees/ -- links to the same .claude/project/ in the MAIN
# checkout. Sessions are named by UUID, so nothing collides, and there is one
# memory. The repository root is found through git's common dir, so this
# works from a worktree's own copy of the script too.
#
# Runs from .devcontainer/post-create.sh on every container build and from
# .claude/hooks/session-start.sh at every session start. Idempotent. If Claude
# Code has already created a real directory at the link path (a fresh volume,
# or a session that ran before this did), its contents are copied into the
# repository copy without overwriting anything, and the directory is moved
# aside rather than deleted, so nothing is lost if the copy was wrong.
#
# Prints `ok:` if the link already existed, `linked:` if it was created, with
# a `merged:` note first when there was something to merge.
set -euo pipefail

HERE="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd -P)"
REPO="$(dirname "$(git -C "$HERE" rev-parse --path-format=absolute --git-common-dir)")"
DIR="$(cd "${1:-$REPO}" && pwd -P)"
CONFIG="${CLAUDE_CONFIG_DIR:-$HOME/.claude}"
TARGET="$REPO/.claude/project"
SLUG="$(printf '%s' "$DIR" | sed 's/[^A-Za-z0-9]/-/g')"
LINK="$CONFIG/projects/$SLUG"

mkdir -p "$TARGET" "$(dirname "$LINK")"

if [[ -L "$LINK" ]]; then
    if [[ "$(readlink -f "$LINK")" == "$(readlink -f "$TARGET")" ]]; then
        echo "ok: $LINK -> $TARGET"
        exit 0
    fi
    rm "$LINK"
elif [[ -d "$LINK" ]]; then
    aside="$LINK.moved-$(date +%F-%H%M%S)"
    cp -an "$LINK/." "$TARGET/"
    mv "$LINK" "$aside"
    echo "merged: the existing project directory was copied into $TARGET;"
    echo "        the original is at $aside -- delete it once you are satisfied"
fi

ln -s "$TARGET" "$LINK"
echo "linked: $LINK -> $TARGET"
