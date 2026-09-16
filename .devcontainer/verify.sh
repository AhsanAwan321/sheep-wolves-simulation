#!/usr/bin/env bash
# SPDX-FileCopyrightText: 2026 Stoney Jackson
# SPDX-License-Identifier: MIT
#
# Is this environment what CS391 expects? Run inside the container:
#
#     bash .devcontainer/verify.sh
#
# Exit 0 = every check passed. Each FAIL line names what is wrong; the fix for
# most of them is in .devcontainer/README.md under "When it does not work".
# Never stops at the first failure: the whole picture is the point.
set -uo pipefail
cd "$(dirname "${BASH_SOURCE[0]}")/.." || exit 1

failures=0
report() {
    if [ "$1" -eq 0 ]; then
        printf '  ok    %s\n' "$2"
    else
        printf '  FAIL  %s\n' "$2"
        failures=$((failures + 1))
    fi
}

CONFIG="${CLAUDE_CONFIG_DIR:-$HOME/.claude}"
SLUG="$(pwd -P | sed 's/[^A-Za-z0-9]/-/g')"

echo "Container:"
[ -n "${CS391_DEVCONTAINER:-}" ]
report $? "running inside the dev container (CS391_DEVCONTAINER is set)"
[ "$(id -u)" -ne 0 ]
report $? "running as a non-root user ($(id -un))"
if [ -S /var/run/docker.sock ]; then
    printf '  note  docker socket is mounted (fine if you added the docker-outside-of-docker Feature on purpose)\n'
else
    printf '  ok    docker socket not mounted\n'
fi
[ "${TZ:-}" = "America/New_York" ]
report $? "TZ is America/New_York"

echo "Claude Code:"
command -v claude >/dev/null 2>&1
report $? "claude on PATH"
command -v jq >/dev/null 2>&1
report $? "jq on PATH (the hooks need it)"
[ -n "${CLAUDE_CONFIG_DIR:-}" ]
report $? "CLAUDE_CONFIG_DIR is set (keeps the sign-in across rebuilds)"
[ -w "$CONFIG" ]
report $? "$CONFIG is writable"
mountpoint -q "$CONFIG" 2>/dev/null
report $? "$CONFIG is the config volume (a mount, not a plain directory)"
[ "$(readlink -f "$CONFIG/projects/$SLUG" 2>/dev/null)" = "$(readlink -f .claude/project)" ]
report $? "$CONFIG/projects/$SLUG -> .claude/project (sessions and memory land in the repo)"
jq -e . .claude/settings.json >/dev/null 2>&1
report $? ".claude/settings.json is valid JSON"
[ -x .claude/hooks/session-start.sh ] && [ -x .claude/hooks/devcontainer-guard.sh ]
report $? "hooks are executable"

echo "Git:"
! git check-ignore -q .claude/project/memory/MEMORY.md
report $? ".claude/project/ is NOT git-ignored"
! git check-ignore -q .cc-history/.gitkeep
report $? ".cc-history/ is NOT git-ignored"
git check-ignore -q .env
report $? ".env IS git-ignored"
git check-ignore -q .claude/worktrees/x
report $? ".claude/worktrees/ IS git-ignored"

echo
if [ "$failures" -eq 0 ]; then
    echo "All checks passed."
else
    echo "$failures check(s) failed. See .devcontainer/README.md, 'When it does not work'."
fi
[ "$failures" -eq 0 ]
