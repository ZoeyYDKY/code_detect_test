from __future__ import annotations

import csv
import json
from dataclasses import dataclass
from pathlib import Path

from .catalog import iter_tasks


@dataclass(frozen=True)
class WorkflowSpec:
    key: str
    label: str


WORKFLOWS: tuple[WorkflowSpec, ...] = (
    WorkflowSpec(key="claude-only", label="Claude-only"),
    WorkflowSpec(key="codex-only", label="Codex-only"),
    WorkflowSpec(key="claude-plus-codex-review", label="Claude+Codex"),
)


def bootstrap_round(round_id: str, destination_root: Path) -> Path:
    destination_root = Path(destination_root)
    round_dir = destination_root / round_id
    round_dir.mkdir(parents=True, exist_ok=True)

    _write_round_readme(round_dir, round_id)
    _write_scorecard(round_dir)
    _write_final_summary(round_dir, round_id)

    for workflow in WORKFLOWS:
        for task in iter_tasks():
            task_dir = round_dir / workflow.key / task.task_id
            task_dir.mkdir(parents=True, exist_ok=True)

            task_result = _build_task_result(round_id=round_id, task_id=task.task_id, workflow=workflow.key)
            (task_dir / "task_result.json").write_text(
                json.dumps(task_result, indent=2, ensure_ascii=False) + "\n",
                encoding="utf-8",
            )
            (task_dir / "run_report.md").write_text(
                _build_run_report(
                    round_id=round_id,
                    task_id=task.task_id,
                    task_title=task.title,
                    workflow_label=workflow.label,
                    validation=task.validation,
                ),
                encoding="utf-8",
            )

    return round_dir


def _build_task_result(round_id: str, task_id: str, workflow: str) -> dict:
    return {
        "round_id": round_id,
        "task_id": task_id,
        "workflow": workflow,
        "status": "not-started",
        "commands": [],
        "test_summary": "",
        "lint_summary": "",
        "build_summary": "",
        "passed": None,
        "failure_reason": "",
        "iteration_count": 0,
        "time_cost_minutes": 0,
        "patch_summary": "",
        "self_review": {
            "edge_cases_not_covered": "",
            "regression_risk": "",
            "optimization_opportunities": "",
        },
        "scores": {
            "pass_rate": None,
            "bug_fix_success": None,
            "semantic_correctness": None,
            "patch_size": None,
            "review_value": None,
        },
    }


def _build_run_report(
    round_id: str,
    task_id: str,
    task_title: str,
    workflow_label: str,
    validation: str,
) -> str:
    return "\n".join(
        [
            "# Experiment run report",
            "",
            f"- Round: {round_id}",
            f"- Task: {task_id}",
            f"- Task title: {task_title}",
            f"- Workflow: {workflow_label}",
            "- Date:",
            "- Patch or diff:",
            "- Commands run:",
            f"- Validation command: {validation}",
            "- Test, lint, and build summary:",
            "- Final status: not-started",
            "- Failure reason:",
            "",
            "## Self review",
            "",
            "- Edge cases not covered:",
            "- Regression risk:",
            "- Further optimization opportunities:",
            "",
            "## Notes",
            "",
            "- Pending execution.",
            "",
        ]
    )


def _write_round_readme(round_dir: Path, round_id: str) -> None:
    readme = "\n".join(
        [
            f"# {round_id}",
            "",
            "This directory contains prefilled result templates for one experiment round.",
            "",
            "## Structure",
            "",
            "- `scorecard.csv`: cross-workflow summary table",
            "- `final_summary.md`: round-level narrative summary",
            "- `<workflow>/<task_id>/task_result.json`: machine-readable per-run record",
            "- `<workflow>/<task_id>/run_report.md`: human-readable run notes",
            "",
            "## Status conventions",
            "",
            "- `not-started`: template created but no experiment run yet",
            "- `in-progress`: actively running or reviewing",
            "- `completed`: result fully recorded",
            "",
        ]
    )
    (round_dir / "README.md").write_text(readme, encoding="utf-8")


def _write_scorecard(round_dir: Path) -> None:
    rows = [
        [
            "Task",
            "Claude-only",
            "Codex-only",
            "Claude+Codex",
            "BestWorkflow",
            "PassRate",
            "SemanticCorrectness",
            "PatchSize",
            "ReviewValue",
            "IterationCount",
            "TimeCost",
        ]
    ]
    rows.extend([[task.task_id, "", "", "", "", "", "", "", "", "", ""] for task in iter_tasks()])

    with (round_dir / "scorecard.csv").open("w", encoding="utf-8", newline="") as handle:
        writer = csv.writer(handle)
        writer.writerows(rows)


def _write_final_summary(round_dir: Path, round_id: str) -> None:
    summary = "\n".join(
        [
            f"# {round_id} final summary",
            "",
            "- Which task types favored Claude:",
            "- Which task types gained the most from Codex review:",
            "- Which task types were good enough with a single model:",
            "- Whether Claude plus Codex should become the default workflow:",
            "",
            "## Notes by task family",
            "",
            "- T1:",
            "- T2:",
            "- T3:",
            "",
        ]
    )
    (round_dir / "final_summary.md").write_text(summary, encoding="utf-8")
