from collections import Counter

from experiment_tools.catalog import iter_tasks


def test_catalog_contains_all_planned_tasks():
    tasks = iter_tasks()

    assert len(tasks) == 12
    assert {task.task_id for task in tasks} == {
        "t1-1",
        "t1-2",
        "t1-3",
        "t1-4",
        "t2-1",
        "t2-2",
        "t2-3",
        "t2-4",
        "t3-1",
        "t3-2",
        "t3-3",
        "t3-4",
    }


def test_catalog_paths_exist_by_category():
    counts = Counter()

    for task in iter_tasks():
        counts[task.category] += 1
        assert task.path.exists()
        assert task.validation in {"pytest", "manual-review"}

    assert counts == {"t1": 4, "t2": 4, "t3": 4}
