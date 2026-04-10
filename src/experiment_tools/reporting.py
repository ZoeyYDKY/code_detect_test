from __future__ import annotations

import json
from collections import Counter
from pathlib import Path


def load_results(result_dir: Path) -> list[dict]:
    result_dir = Path(result_dir)
    if not result_dir.exists():
        return []

    results: list[dict] = []
    for path in sorted(result_dir.rglob("*.json")):
        with path.open(encoding="utf-8") as handle:
            results.append(json.load(handle))
    return results


def summarize_result_dir(result_dir: Path) -> dict:
    results = load_results(result_dir)
    workflow_counter = Counter(result.get("workflow", "unknown") for result in results)
    passed = sum(1 for result in results if result.get("passed"))

    return {
        "total_runs": len(results),
        "passed_runs": passed,
        "failed_runs": len(results) - passed,
        "pass_rate": round((passed / len(results)) * 100, 2) if results else 0.0,
        "workflow_counts": dict(workflow_counter),
    }


def render_markdown_table(results: list[dict]) -> str:
    header = "| Task | Workflow | Passed | Iterations | Notes |"
    divider = "|------|----------|--------|------------|-------|"
    rows = [header, divider]
    for result in results:
        rows.append(
            "| {task} | {workflow} | {passed} | {iterations} | {notes} |".format(
                task=result.get("task_id", ""),
                workflow=result.get("workflow", ""),
                passed="yes" if result.get("passed") else "no",
                iterations=result.get("iteration_count", ""),
                notes=result.get("failure_reason", "") or result.get("test_summary", ""),
            )
        )
    return "\n".join(rows)
