import json

from experiment_tools.rounds import bootstrap_round


def test_bootstrap_round_creates_expected_files(tmp_path):
    round_dir = bootstrap_round("round1", tmp_path)

    assert (round_dir / "README.md").exists()
    assert (round_dir / "scorecard.csv").exists()
    assert (round_dir / "final_summary.md").exists()

    result_path = round_dir / "claude-only" / "t1-1" / "task_result.json"
    report_path = round_dir / "claude-plus-codex-review" / "t3-4" / "run_report.md"

    data = json.loads(result_path.read_text(encoding="utf-8"))

    assert data["round_id"] == "round1"
    assert data["task_id"] == "t1-1"
    assert data["workflow"] == "claude-only"
    assert data["status"] == "not-started"
    assert data["passed"] is None
    assert "Workflow: Claude+Codex" in report_path.read_text(encoding="utf-8")
