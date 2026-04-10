from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path


@dataclass(frozen=True)
class TaskSpec:
    task_id: str
    category: str
    title: str
    path: Path
    validation: str


def _repo_root() -> Path:
    return Path(__file__).resolve().parents[2]


ROOT = _repo_root()

TASKS: tuple[TaskSpec, ...] = (
    TaskSpec(
        task_id="t1-1",
        category="t1",
        title="Empty-list max_value bug",
        path=ROOT / "src" / "tasks" / "t1" / "t1_1_max_value",
        validation="pytest",
    ),
    TaskSpec(
        task_id="t1-2",
        category="t1",
        title="Prefix sum range handling",
        path=ROOT / "src" / "tasks" / "t1" / "t1_2_sum_prefix",
        validation="pytest",
    ),
    TaskSpec(
        task_id="t1-3",
        category="t1",
        title="Readable config path errors",
        path=ROOT / "src" / "tasks" / "t1" / "t1_3_read_config",
        validation="pytest",
    ),
    TaskSpec(
        task_id="t1-4",
        category="t1",
        title="Close file handle after logging",
        path=ROOT / "src" / "tasks" / "t1" / "t1_4_save_log",
        validation="pytest",
    ),
    TaskSpec(
        task_id="t2-1",
        category="t2",
        title="Nested user payload migration",
        path=ROOT / "src" / "tasks" / "t2" / "t2_1_nested_user_payload",
        validation="pytest",
    ),
    TaskSpec(
        task_id="t2-2",
        category="t2",
        title="Rename calculate_score to compute_score",
        path=ROOT / "src" / "tasks" / "t2" / "t2_2_compute_score",
        validation="pytest",
    ),
    TaskSpec(
        task_id="t2-3",
        category="t2",
        title="Upstream error handling flow",
        path=ROOT / "src" / "tasks" / "t2" / "t2_3_upstream_error_flow",
        validation="pytest",
    ),
    TaskSpec(
        task_id="t2-4",
        category="t2",
        title="Order-preserving dedup performance",
        path=ROOT / "src" / "tasks" / "t2" / "t2_4_ordered_dedup",
        validation="pytest",
    ),
    TaskSpec(
        task_id="t3-1",
        category="t3",
        title="Divide by zero semantic review",
        path=ROOT / "fixtures" / "t3" / "t3_1_divide_zero",
        validation="manual-review",
    ),
    TaskSpec(
        task_id="t3-2",
        category="t3",
        title="Oversized patch review",
        path=ROOT / "fixtures" / "t3" / "t3_2_patch_too_large",
        validation="manual-review",
    ),
    TaskSpec(
        task_id="t3-3",
        category="t3",
        title="Missing test review",
        path=ROOT / "fixtures" / "t3" / "t3_3_missing_tests",
        validation="manual-review",
    ),
    TaskSpec(
        task_id="t3-4",
        category="t3",
        title="Hidden regression review",
        path=ROOT / "fixtures" / "t3" / "t3_4_hidden_regression",
        validation="manual-review",
    ),
)


def iter_tasks(category: str | None = None) -> tuple[TaskSpec, ...]:
    if category is None:
        return TASKS
    return tuple(task for task in TASKS if task.category == category)


def get_task(task_id: str) -> TaskSpec:
    for task in TASKS:
        if task.task_id == task_id:
            return task
    raise KeyError(f"Unknown task id: {task_id}")
