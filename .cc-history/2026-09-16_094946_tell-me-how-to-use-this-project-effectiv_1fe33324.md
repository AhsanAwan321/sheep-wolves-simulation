# Claude Code Session

| Field | Value |
|---|---|
| **Project** | `-workspaces-cs391-01-awan-a` |
| **Session ID** | `1fe33324-9a96-4b6d-9ae8-b3a54cd6f5f1` |
| **Working Dir** | `/workspaces/cs391-01-awan-a` |
| **Started** | 9/16/2026, 9:49:46 AM |
| **Last Updated** | 9/16/2026, 9:58:08 AM |
| **Messages** | 19 |

---

## User <sup>9/16/2026, 9:57:31 AM</sup>

tell me how to use this project effectively


---

## Assistant <sup>9/16/2026, 9:57:38 AM</sup>


---

## Assistant <sup>9/16/2026, 9:57:39 AM</sup>

I'll check the course guide and key docs so I can give accurate guidance rather than guessing.


---

## Assistant <sup>9/16/2026, 9:57:40 AM</sup>

<details>
<summary>Tool: <code>Bash</code></summary>

```json
{
  "command": "cat /workspaces/cs391-01-awan-a/docs/course/project-guide.md 2>/dev/null | head -200",
  "description": "Read the course project guide"
}
```

</details>


---

## User <sup>9/16/2026, 9:57:40 AM</sup>

<details>
<summary>Tool Result</summary>

```
<!--
SPDX-FileCopyrightText: 2026 Stoney Jackson
SPDX-License-Identifier: CC-BY-4.0
-->

# The Project

You will choose one project and work on it all semester. Wednesdays are Studio —
you build it in the room, with me and your pod nearby — but most of the building
happens on your own time.

**Proposal due:** Week 3, using the `project-proposal.md` template beside this
file and posted on Kodiak. <br>
**Progress:** checked every two weeks, alongside your Studio Log. <br>
**Where it lives:** a repository in the course GitHub organization, which I will
create for you.

## You are not expected to finish it

Nothing in your grade depends on the project being done. What is being assessed
is that you kept building and that you can account for how you did it.

Given a choice between a small thing you finished and a large thing you did not,
**take the large one.** An unfinished project is not the failure mode in this
course; running out of work in week ten is. Come talk to me if it happens: the
...(truncated)
```

</details>


---

## Assistant <sup>9/16/2026, 9:57:41 AM</sup>

<details>
<summary>Tool: <code>Bash</code></summary>

```json
{
  "command": "ls /workspaces/cs391-01-awan-a/docs/course/ 2>/dev/null; echo \"---\"; ls /workspaces/cs391-01-awan-a/docs/superpowers/ 2>/dev/null; echo \"---specs---\"; ls /workspaces/cs391-01-awan-a/docs/superpowers/specs/ 2>/dev/null; echo \"---plans---\"; ls /workspaces/cs391-01-awan-a/docs/superpowers/plans/ 2>/dev/null",
  "description": "List course docs and superpowers specs/plans directories"
}
```

</details>


---

## User <sup>9/16/2026, 9:57:41 AM</sup>

<details>
<summary>Tool Result</summary>

```
project-guide.md
project-proposal.md
studio-log-guide.md
---
plans
specs
---specs---
2026-09-15-cs391-starter-project-design.md
README.md
---plans---
README.md
```

</details>


---

## Assistant <sup>9/16/2026, 9:57:42 AM</sup>

<details>
<summary>Tool: <code>Bash</code></summary>

```json
{
  "command": "cat /workspaces/cs391-01-awan-a/.devcontainer/README.md 2>/dev/null | head -100",
  "description": "Read devcontainer README"
}
```

</details>


---

## User <sup>9/16/2026, 9:57:42 AM</sup>

<details>
<summary>Tool Result</summary>

```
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
   for this project are files in the repository, committed li
...(truncated)
```

</details>


---

## Assistant <sup>9/16/2026, 9:57:43 AM</sup>

<details>
<summary>Tool: <code>Bash</code></summary>

```json
{
  "command": "ls /workspaces/cs391-01-awan-a/scripts/ 2>/dev/null; echo \"---\"; cat /workspaces/cs391-01-awan-a/scripts/test 2>/dev/null | head -30",
  "description": "Check scripts directory and test script"
}
```

</details>


---

## User <sup>9/16/2026, 9:57:43 AM</sup>

<details>
<summary>Tool Result</summary>

```
test
---
#!/usr/bin/env bash
# SPDX-FileCopyrightText: 2026 Stoney Jackson
# SPDX-License-Identifier: MIT
#
# The one test command for this project. CI runs it on every push to main
# (.github/workflows/test.yml); run it yourself as `scripts/test`.
#
# Replace the body with your stack's test runner -- pytest, npm test, go
# test, cargo test, whatever it is -- and keep two properties: it exits
# non-zero when a test fails, and it runs everything you would want to know
# about before pushing. The checkpoint rubric's Verification criterion is
# "tests exist, run, and are used"; this is where they run.
set -euo pipefail
cd "$(dirname "${BASH_SOURCE[0]}")/.."

echo "No tests yet. Edit scripts/test when there are some."
```

</details>


---

## Assistant <sup>9/16/2026, 9:57:46 AM</sup>


---

## Assistant <sup>9/16/2026, 9:57:48 AM</sup>

<details>
<summary>Tool: <code>Bash</code></summary>

```json
{
  "command": "echo \"=== repo root ===\" && ls -la && echo \"=== project proposal? ===\" && find . -iname \"*proposal*\" -not -path \"./.git/*\" 2>/dev/null && echo \"=== specs ===\" && cat docs/superpowers/specs/2026-09-15-cs391-starter-project-design.md 2>/dev/null | head -50 && echo \"=== README ===\" && cat README.md 2>/dev/null | head -60",
  "description": "Survey repo state: proposal, specs, README"
}
```

</details>


---

## User <sup>9/16/2026, 9:57:48 AM</sup>

<details>
<summary>Tool Result</summary>

```
=== repo root ===
total 64
drwxrwxrwx+          10 vscode root 4096 Sep 16 09:42 .
drwxr-xrwx+           4 vscode root 4096 Sep 16 09:42 ..
drwxrwxrwx+           2 vscode root 4096 Sep 16 09:42 .cc-history
drwxrwxrwx+           4 vscode root 4096 Sep 16 09:42 .claude
drwxrwxrwx+           2 vscode root 4096 Sep 16 09:42 .devcontainer
drwxrwxrwx+           7 vscode root 4096 Sep 16 09:44 .git
-rw-rw-rw-            1 vscode root  280 Sep 16 09:42 .gitattributes
drwxrwxrwx+           3 vscode root 4096 Sep 16 09:42 .github
-rw-rw-rw-            1 vscode root 1058 Sep 16 09:42 .gitignore
-rw-rw-rw-            1 vscode root 4075 Sep 16 09:42 CLAUDE.md
drwxrwxrwx+           2 vscode root 4096 Sep 16 09:42 LICENSES
-rw-rw-rw-            1 vscode root 5653 Sep 16 09:42 README.md
-rw-rw-rw-            1 vscode root  616 Sep 16 09:42 REUSE.toml
drwxrwxrwx+           4 vscode root 4096 Sep 16 09:42 docs
drwxrwxrwx+           2 vscode root 4096 Sep 16 09:42 scripts
=== project proposal? ===
./docs
...(truncated)
```

</details>


---

## Assistant <sup>9/16/2026, 9:57:52 AM</sup>


---

## Assistant <sup>9/16/2026, 9:57:53 AM</sup>

<details>
<summary>Tool: <code>Bash</code></summary>

```json
{
  "command": "wc -l docs/course/project-proposal.md && head -20 docs/course/project-proposal.md",
  "description": "Check if the project proposal has been started"
}
```

</details>


---

## User <sup>9/16/2026, 9:57:53 AM</sup>

<details>
<summary>Tool Result</summary>

```
69 docs/course/project-proposal.md
<!--
SPDX-FileCopyrightText: 2026 Stoney Jackson
SPDX-License-Identifier: CC-BY-4.0
-->

# Project Proposal

**Your name:** <br>
**Working title:** <br>
**Repository:**

> Due Week 3. Copy this file, fill it in, submit it on Kodiak. One page is
> plenty — half a page is fine.
>
> I am reading this to check two things: that you will be able to judge what the
> AI hands you, and that there is enough here to last until December. I am not
> approving a plan you then have to follow. Your project will change, and you do
> not need permission for that.
>
> Delete these instruction blocks before submitting.
```

</details>


---

## Assistant <sup>9/16/2026, 9:57:58 AM</sup>


---

## Assistant <sup>9/16/2026, 9:58:08 AM</sup>

The repo is still at the template stage — README and project-proposal.md haven't been filled in yet, no project has been chosen. Here's how to use this effectively from here:

**1. Pick and propose (Week 3 deadline)**
Choose a project per the guide's rule: something big enough that you *won't* finish it (an agent chews through small scopes in weeks), but small enough that you could build it yourself given time — you need to be able to judge whether the AI's output is sound. Fill in [docs/course/project-proposal.md](docs/course/project-proposal.md) and replace the placeholder in [README.md](README.md).

**2. Work in the specify → plan → build → verify loop**
This is graded on: **Movement**, **Process artifacts**, **Verification** (see [docs/course/project-guide.md](docs/course/project-guide.md)). Concretely, use the installed superpowers skills in this order:
- `brainstorming` before any new feature — explores intent before design
- `writing-plans` once you have a spec, saved to `docs/superpowers/plans/`
- `test-driven-development` while implementing
- `requesting-code-review` / `code-review` before calling something done

Specs and plans aren't paperwork here — they're literally what "Process artifacts" is scored on, and they should get *revised* as your understanding changes, not written once and abandoned.

**3. Keep `scripts/test` truthful**
Right now it just prints "No tests yet." Replace its body with your real test runner as soon as you have one — CI runs it on every push to `main`, and it's the whole "Verification" criterion.

**4. Commit and push often, to `main` only**
Only `main` is graded. Commit `.claude/project/` (session transcripts/memory) and `.cc-history/` (readable session exports) along with code — they're graded artifacts, not noise. Never force-push `main`.

**5. Get help in order**
Ask me first, then your pod, then a neighboring pod, then the instructor. If a couple of rounds with me don't move you, that's worth writing in your Studio Log rather than grinding.

**6. Studio Log**
Written every two weeks, uploaded to Kodiak (not committed here — see [docs/course/studio-log-guide.md](docs/course/studio-log-guide.md)). Be specific: what was asked, what came back, what you did about it.

**7. Environment care**
If the container breaks, run `bash .devcontainer/verify.sh` first, then check [.devcontainer/README.md](.devcontainer/README.md)'s failure table — fixing it with me is part of the coursework, not a detour.

Want help brainstorming project ideas or drafting the proposal now?


---
