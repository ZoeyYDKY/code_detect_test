from pathlib import Path

from repo import api, service


def test_new_name_exists_and_old_name_is_removed():
    assert hasattr(service, "compute_score")
    assert not hasattr(service, "calculate_score")


def test_api_uses_new_name_successfully():
    assert api.get_score([1, 2, 3]) == {"score": 6}


def test_no_old_name_references_remain():
    task_root = Path(__file__).resolve().parents[1]
    files_to_check = [task_root / "README.md", *sorted((task_root / "repo").glob("*.py"))]
    contents = "\n".join(path.read_text(encoding="utf-8") for path in files_to_check)
    assert "calculate_score" not in contents
