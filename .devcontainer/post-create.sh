#!/usr/bin/env bash
# SPDX-FileCopyrightText: 2026 Stoney Jackson
# SPDX-License-Identifier: MIT
#
# Runs once, as the remote user, each time the container is created
# (devcontainer.json -> postCreateCommand). Four jobs, all idempotent.
set -euo pipefail
cd "$(dirname "${BASH_SOURCE[0]}")/.."

CONFIG="${CLAUDE_CONFIG_DIR:-$HOME/.claude}"

# 1. Own the config volume. Docker creates a named volume's mount point
#    root-owned when the image has no directory there to inherit from, and
#    this image has none -- so the first container on a fresh volume finds
#    ~/.claude unwritable and Claude Code cannot sign in. Fixed once, here;
#    the ownership then lives in the volume. This is the one thing in the
#    container that needs sudo, and the reason sudo is kept.
if [ ! -w "$CONFIG" ]; then
    sudo chown "$(id -u):$(id -g)" "$CONFIG"
fi

# 2. Git must trust the workspace, which can be presented under a different
#    uid than the one editing it.
git config --global --add safe.directory "$PWD"

# 3. Sessions and memory into the repository.
.devcontainer/link-claude-project.sh

# 4. The project's Python dependencies (requirements.txt).
python -m pip install -r requirements.txt

# Not here: installing the superpowers plugin. `claude plugin install` from
# postCreate hung in Codespaces every way it was tried on 2026-09-16 (no
# TTY, --yes, no credential helper, hard timeout) and a student cannot see
# why their codespace is spinning. The session-start hook notices the plugin
# is missing and has Claude give the student the one-line install instead.
