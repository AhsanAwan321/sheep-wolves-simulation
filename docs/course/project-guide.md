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
situation is recoverable, and between us we can usually find a way to extend what
you have or pick something else to build. But recovering costs you weeks you
would rather have spent building. It is much cheaper to think about it now: pick
something you will still be interested in during week twelve, and size it so that
it outlasts you.

That is not licence for a semester of half-built things. The workflow you will
learn moves in increments: you specify a piece, plan it, build it, verify it, and
only then take on the next one. So while you will almost certainly not finish
everything you set out to do, you should be finishing *parts* all along — and
from the early weeks onward you should be able to show me something that runs.
What you can demonstrate in November ought to be considerably more interesting
than what you could demonstrate in September. That progression is what a good
semester looks like here, not a completed feature list.

## Choosing one

**Choose something you could build yourself.** Not something you could build
*this semester* by hand at high quality — with tests, documentation, and real
review, that bar is higher than fourteen weeks — but something you look at and
think *I could do that, given the time*. This constraint is the most important
one in the course. It is what keeps you able to judge what the AI hands you. A
project built in a stack you cannot read is a project you are not supervising,
and supervising is the skill.

That does not mean you must already know every piece of it. You should not — a
project that teaches you nothing new is not worth four months. Bring in a library
you have never used, a protocol you have only read about, a database you have
been meaning to try. What you need is the **core**: the language you are writing
in, and enough of a feel for how a system like this fits together that you can
tell a sound suggestion from a plausible one. Learn the rest as you go, with the
AI's help — that is a large part of what you are here to practise. The line is
not *do I know all of this?* but *can I tell when this is going wrong?*

**Make it big enough to survive an agent.** Your instinct may be to scope down to
something safely finishable in a semester — and with an agent helping you,
something like that gets chewed through in three weeks, leaving you eleven with
nothing to work on. Pick something substantial: a system with several parts, that
needs real decisions about structure, and that you would expect to take you
considerably longer than a semester to build by hand at a quality you would
defend. You will not finish it, and that is the intended outcome.

## The proposal

You will submit a short project proposal in Week 3 — what you are building, in
what stack, why you can judge its output, and what the first few milestones are.
I am reading it to check that you can judge the output and that there is enough
there to last, not to approve a plan you then have to follow.

**If your project stops moving**, come to me — not because you are behind, but
because a project you have lost interest in produces nothing worth writing about.
We can redirect it or pivot to something else. Neither is a grading problem.
Going quiet for a month is.

## Working in Studio

Studio is a working session. You build your project. I circulate.

**Studio is not where your project gets built.** Eighty minutes a week is nowhere
near enough to build anything over a semester, and it is not meant to be. Studio
is where you work *with help* — where being stuck costs you ten minutes instead
of an evening, where you can watch how someone else is doing it, and where I can
see how you are working and say something about it. The building itself mostly
happens on your own time. If the only commits in your repository land on
Wednesdays, something has gone wrong.

From time to time I will open Studio with a short demonstration or some shop talk
— skills and plugins, modes, models and effort, subagents, context management,
workflow structure. These are not scheduled: what I show, and when, depends on
what I am seeing in your repositories and in the room. They are shown on real
code rather than lectured.

The first three or four Studios are different: I teach you how I actually work.
You will set up your accounts and tooling, build a development environment for
your project with AI assistance, and learn to drive a robust software development
lifecycle — specification, planning, implementation, verification, review — with
an agent. I have spent the past year building software this way, and I am going
to show you exactly what I do rather than a tidied-up version of it.

**Getting help.** There are twenty-six of you and one of me, which is about two
minutes each if we do this badly. So the order is: **ask your AI, then ask your
pod, then ask the pod next to you, then ask me.**

None of those steps is a brush-off. Asking the AI first is not triage, it is the
course — finding out what it can resolve on its own, and recognising the moment
it has stopped knowing and started guessing, is most of what you are here to
learn. But do not grind: if two or three rounds have not moved you, that is
itself a result worth writing down in your Studio Log, and it is time for a
human. Your pod comes next because most of what goes wrong here goes wrong for
several people at once, and the classmate who fixed it twenty minutes ago will
explain it better than I will.

**Environments are part of the work.** Your project is yours, so its dependencies
and its development environment are yours to build. When your environment breaks
— and it will — repairing it with AI assistance is not an interruption of the
course, it is the course.

## Rubric

Progress is checked every two weeks, on three criteria scored 0–3.

| Criterion | 0 | 1 | 2 | 3 |
|---|---|---|---|---|
| **Movement** — the repository advanced over the period. | No activity. | Minimal. | Steady. | Substantial and sustained. |
| **Process artifacts** — specifications and plans exist and are revised as understanding changes. | Absent. | Written once, never revisited. | Present and occasionally revised. | Living documents that track the work. |
| **Verification** — tests exist, run, and are used. | None. | Present but not run or maintained. | Present and running. | Present, running, and demonstrably shaping decisions. |

Code quality is not scored — but that does not make it free. Code you have let
rot is code you cannot keep building on, and building on it for a semester is the
whole exercise. The standard is not elegance, it is work you are willing to come
back to in November.

I use tooling to survey all twenty-six repositories, because I cannot read
twenty-six repositories by hand every two weeks. **That tooling flags
repositories for my attention. It does not assign grades.** Every judgment about
your work is mine, made by looking at your repository.
