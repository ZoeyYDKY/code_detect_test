from pathlib import Path

import pytest

from experiment_tools.materialize import materialize_task


def test_materialize_task_copies_template(tmp_path):
    destination = tmp_path / "runs" / "claude-only" / "t1-1"

    created = materialize_task("t1-1", destination)

    assert created == destination
    assert (destination / "task.md").exists()
    assert (destination / "solution.py").exists()
    assert (destination / "tests" / "test_solution.py").exists()


def test_materialize_task_rejects_existing_destination(tmp_path):
    destination = tmp_path / "runs" / "codex-only" / "t1-1"
    destination.mkdir(parents=True)

    with pytest.raises(FileExistsError):
        materialize_task("t1-1", destination)
