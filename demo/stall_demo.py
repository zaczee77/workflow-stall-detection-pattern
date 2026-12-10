"""Workflow stall detection reference demo.

Plain Python, no external packages, no network calls.
Every task, stage budget, and hour count below is invented
for illustration. This is not PharmFlows and it holds no
real task or real record.
"""

STAGE_BUDGETS_HOURS = {
    "intake": 4,
    "validation": 8,
    "drafting": 12,
    "review": 24,
}

DUE_SOON_FRACTION = 0.75

SAMPLE_TASKS = [
    {"id": "task 1", "stage": "intake", "hours_in_stage": 2},
    {"id": "task 2", "stage": "intake", "hours_in_stage": 3},
    {"id": "task 3", "stage": "validation", "hours_in_stage": 10},
    {"id": "task 4", "stage": "drafting", "hours_in_stage": 6},
    {"id": "task 5", "stage": "review", "hours_in_stage": 20},
    {"id": "task 6", "stage": "review", "hours_in_stage": 30},
    {"id": "task 7", "stage": "validation", "hours_in_stage": 4},
    {"id": "task 7", "stage": "drafting", "hours_in_stage": 1},
    {"id": "", "stage": "intake", "hours_in_stage": 1},
    {"id": "task 8", "stage": "billing", "hours_in_stage": 2},
]


def check_tasks(tasks):
    accepted = []
    rejections = []
    seen_ids = set()

    for task in tasks:
        task_id = task.get("id", "")
        if not task_id:
            rejections.append("missing identifier")
            continue
        if task_id in seen_ids:
            rejections.append("duplicate item")
            continue
        if task.get("stage") not in STAGE_BUDGETS_HOURS:
            rejections.append("unknown stage")
            continue
        seen_ids.add(task_id)
        accepted.append(task)

    statuses = {}
    for task in accepted:
        budget = STAGE_BUDGETS_HOURS[task["stage"]]
        hours = task["hours_in_stage"]
        if hours > budget:
            status = "stalled"
        elif hours >= budget * DUE_SOON_FRACTION:
            status = "due soon"
        else:
            status = "on track"
        statuses[task["id"]] = status

    counts = {"on track": 0, "due soon": 0, "stalled": 0}
    for status in statuses.values():
        counts[status] += 1

    stalled_stages = sorted(
        {task["stage"] for task in accepted if statuses[task["id"]] == "stalled"}
    )

    return {
        "received": len(tasks),
        "accepted": len(accepted),
        "rejections": sorted(rejections),
        "statuses": statuses,
        "counts": counts,
        "stalled_stages": stalled_stages,
    }


def main():
    result = check_tasks(SAMPLE_TASKS)

    print("Workflow stall detection reference demo")
    print("All sample tasks and budgets are invented.")
    print(f"Tasks received: {result['received']}")
    print(f"Tasks accepted: {result['accepted']}")
    print(f"Rejection reasons: {', '.join(result['rejections'])}")
    for task_id in sorted(result["statuses"]):
        print(f"{task_id}: {result['statuses'][task_id]}")
    print(f"On track: {result['counts']['on track']}")
    print(f"Due soon: {result['counts']['due soon']}")
    print(f"Stalled: {result['counts']['stalled']}")
    print(f"Stages holding stalled work: {', '.join(result['stalled_stages'])}")

    assert result["received"] == 10
    assert result["accepted"] == 7
    assert result["rejections"] == [
        "duplicate item",
        "missing identifier",
        "unknown stage",
    ]
    assert result["counts"] == {"on track": 3, "due soon": 2, "stalled": 2}
    assert result["stalled_stages"] == ["review", "validation"]
    assert result["statuses"]["task 2"] == "due soon"
    assert result["statuses"]["task 6"] == "stalled"

    print("All checks passed.")


if __name__ == "__main__":
    main()
