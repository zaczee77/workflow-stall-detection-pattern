# Workflow stall detection pattern

A pattern note and a small runnable reference demo for spotting work that has sat too long in one stage of a workflow. The pattern is drawn from PharmFlows, the pharmacy operations workflow work of Nirmeet Rao, where a task moves through explicit steps with required fields at each step and a human review point before anything is treated as final. His record for PharmFlows reports serving time errors down 86 percent and cycle time down 30 percent. This repository does not recompute those figures. It shows one small mechanism that supports that kind of workflow, which is knowing where tasks stall while there is still time to act.

## The problem

A workflow can look busy while individual tasks quietly stop moving. One task waits in validation because a field is missing. Another waits in review because nobody can see how long it has been there. By the time someone asks about either task, the delay has already become rework, and the team learns about the stall from the person waiting on the result.

The fix is to give every stage its own time budget and to judge each task against the budget of the stage it is actually in. Intake should move in hours. Review may fairly take longer. One shared deadline for the whole workflow hides that difference and flags the wrong work.

## What the pattern requires

1. Every task carries an identifier, the stage it is in, and how long it has spent in that stage.
2. Intake rejects a task with no identifier as a missing identifier, a repeated identifier as a duplicate item, and a stage the workflow does not know as an unknown stage, so a task is never judged against a budget that does not exist.
3. Each stage has its own budget in hours. In the demo intake gets 4, validation gets 8, drafting gets 12, and review gets 24.
4. A task past its stage budget is stalled. A task at or past three quarters of its budget is due soon. Everything else is on track.
5. Results are reported as counts, and the stages holding stalled work are named, so a team can see whether the problem is one task or one stage.

## What the demo in this repository does

The demo folder contains a small reference demo in plain Python with no external packages and no network calls. It feeds 10 invented tasks into the check. Seven tasks are accepted, 3 are on track, 2 are due soon, and 2 are stalled, with the stalled work sitting in review and validation. All of its built in checks pass.

The docs folder holds the pattern note: why budgets belong to stages, why a due soon band matters, and what the demo does and does not model.

## What this is not

This demo is not PharmFlows and it reports no product outcome beyond the figures already stated on his record above. It works on invented tasks in memory only, holds no real task and no real record, and reads no file from disk. The stage budgets in the demo are illustrative values chosen for the sample, not settings from any real system. A real workflow would add the steps this demo does not model, such as reading live timestamps from an approved system, assigning an owner to each stalled task, and recording what unblocked it. None of those are modeled here.

## Links

1. PharmFlows case study: https://github.com/zaczee77/pharmflows
2. Portfolio: https://nirmeetrao.com
3. GitHub: https://github.com/Zaczee77
4. LinkedIn: https://www.linkedin.com/in/nirmeet-rao
