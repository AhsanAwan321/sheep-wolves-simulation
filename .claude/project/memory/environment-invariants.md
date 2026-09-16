---
name: environment-invariants
description: The three things this repository's dev container must always do, and where the reasoning is
metadata:
  type: project
---
<!--
SPDX-FileCopyrightText: 2026 Stoney Jackson
SPDX-License-Identifier: MIT
-->

This is a CS391 (Fall 2026) project repository. Its dev container must always
(1) run in both GitHub Codespaces and local Docker + VS Code Dev Containers
from the one `.devcontainer/devcontainer.json`; (2) run Claude Code inside the
container, non-root, with the official extension, marketplace, and superpowers
installed with no manual steps; (3) land sessions and memory in the repository
— `~/.claude/projects/<slug>` is a symlink to `.claude/project/`, the Exporter
writes `.cc-history/`, and neither is gitignored.

**Why:** the repository is the record of how the project was built, and the
record is what the course grades. A session that lands anywhere else did not
happen.

**How to apply:** before editing `.devcontainer/` or `.claude/settings.json`,
read `.devcontainer/README.md` and say which invariant the change touches.
Object loudly to any proposal that moves sessions elsewhere, runs Claude on
the host, or gitignores `.claude/project/` or `.cc-history/`. Adding tools,
Features, extensions, ports, or a Dockerfile is normal — help with it.
