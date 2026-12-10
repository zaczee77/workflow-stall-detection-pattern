# Demo: workflow stall detection

A small reference demo in plain Python. It needs no external packages, makes no network calls, and reads no file from disk. Every task, stage budget, and hour count in it is invented for illustration.

## How to run it

Run this command from the demo folder:

    python3 stall_demo.py

## What it does

1. It receives 10 invented tasks, each with an identifier, a stage, and the hours spent in that stage.
2. Intake rejects a duplicate item, a missing identifier, and an unknown stage, which leaves 7 accepted tasks.
3. Each accepted task is judged against the budget of its own stage. Intake gets 4 hours, validation gets 8, drafting gets 12, and review gets 24.
4. A task past its budget is stalled, a task at or past three quarters of its budget is due soon, and everything else is on track.
5. It prints the status of every accepted task, the counts for the set, and the stages holding stalled work.

## Expected result

Seven tasks are accepted. Three are on track, 2 are due soon, and 2 are stalled. The stages holding stalled work are review and validation. The script ends by printing that all checks passed, and it raises an error instead if any built in check fails.

## What it is not

This is a reference demo of a pattern, not PharmFlows and not any real operations system. The budgets are illustrative values chosen for the sample. It holds no real task, no real record, and no measurement from any workplace.
