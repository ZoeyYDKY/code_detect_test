import json

from experiment_tools.reporting import render_markdown_table, summarize_result_dir


def test_summarize_result_dir_counts_runs(tmp_path):
    first = {
        "task_id": "t1-1",
        "workflow": "claude-only",
        "passed": True,
        "iteration_count": 1,
        "test_summary": "3 passed",
    }
    second = {
        "task_id": "t2-1",
        "workflow": "codex-only",
        "passed": False,
        "iteration_count": 2,
        "failure_reason": "API shape mismatch",
    }

    (tmp_path / "a.json").write_text(json.dumps(first), encoding="utf-8")
    (tmp_path / "b.json").write_text(json.dumps(second), encoding="utf-8")

    summary = summarize_result_dir(tmp_path)

    assert summary["total_runs"] == 2
    assert summary["passed_runs"] == 1
    assert summary["failed_runs"] == 1
    assert summary["pass_rate"] == 50.0
    assert summary["workflow_counts"] == {"claude-only": 1, "codex-only": 1}


def test_render_markdown_table_uses_expected_columns():
    table = render_markdown_table(
        [
            {
                "task_id": "t1-1",
                "workflow": "claude-only",
                "passed": True,
                "iteration_count": 1,
                "test_summary": "3 passed",
            }
        ]
    )

    assert "| Task | Workflow | Passed | Iterations | Notes |" in table
    assert "| t1-1 | claude-only | yes | 1 | 3 passed |" in table
