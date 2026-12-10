# Pattern note: budgets belong to stages

## Why one deadline is not enough

A single deadline for a whole workflow answers only one question, which is whether the work finished late. It cannot say where the time went. A task that spent most of its life waiting in validation and a task that moved steadily but needed a careful review can miss the same deadline for completely different reasons, and the fix for each one is different.

Stage budgets turn one late result into a location. When the stalled work keeps appearing in the same stage, the conversation changes from who is slow to what that stage is missing, such as a required field that arrives incomplete or a review queue with no clear owner.

## Why a due soon band matters

A check that reports only stalled work reports it after the budget is already spent. The due soon band exists so a team can act while the task can still finish inside its budget. In the demo the band starts at three quarters of the stage budget. The exact fraction is a product choice, and the right value depends on how quickly someone can realistically pick the work up. What matters is that the warning arrives before the failure, not with it.

## Why intake rejects unknown stages

A task in a stage the workflow does not know has no budget, so any status given to it would be invented. Rejecting it at intake keeps the counts honest and surfaces a real problem, which is that work is being recorded in a stage that does not exist in the workflow definition. The same reasoning applies to a missing identifier and to a duplicate item. A task that cannot be named once cannot be tracked once.

## What the demo models

1. Intake validation for identifier, duplicate, and known stage.
2. One time budget per stage, stated in hours.
3. Three statuses per task, which are on track, due soon, and stalled.
4. Counts for the whole set, plus the names of the stages holding stalled work.

## What the demo does not model

1. Live timestamps. The demo receives hours in stage as a number on each invented task. A real system would compute that number from when the task entered the stage.
2. Ownership and escalation. Naming a stalled stage is the start of the response, not the response itself.
3. Business hours. The demo treats every hour the same. A real operations workflow usually should not count a weekend against a four hour intake budget.
4. History. The demo judges one snapshot. The stronger signal over time is whether the same stage keeps holding the stalled work week after week.

## Grounding

The pattern is drawn from PharmFlows, where pharmacy tasks move through explicit steps with required fields and human review, and where his record reports serving time errors down 86 percent and cycle time down 30 percent. The budgets, tasks, and hours in the demo are invented for illustration. They are not settings, tasks, or measurements from any real system.
