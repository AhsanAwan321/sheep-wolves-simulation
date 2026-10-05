---
status: open
opened: 2026-09-30
closed:
commit:
---
# gh CLI missing in the container; CI checked by hand

The `gh` command isn't installed in the dev container. On 2026-09-30 Claude
read the failed CI run (#1) through GitHub's API with the Codespace's token
instead. Local Docker has no such token, so there CI can't be checked from
inside the container at all.

The CI run for the push of `b56adfa` was never checked.

A likely fix is the `ghcr.io/devcontainers/features/github-cli:1` Feature.
That edits `.devcontainer/devcontainer.json` (invariant 1: it must still build
in Codespaces and local Docker); read `.devcontainer/README.md` first.

**Done when:** `gh run list` works in the container, and the latest CI run on
`main` has been checked and is green.
