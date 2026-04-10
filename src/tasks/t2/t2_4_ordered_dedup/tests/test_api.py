from pathlib import Path

from repo.api import deduplicate_items


def test_deduplicate_items_preserves_input_order():
    assert deduplicate_items(["b", "a", "b", "c", "a"]) == {"items": ["b", "a", "c"]}


def test_service_uses_seen_tracking_instead_of_list_membership():
    service_path = Path(__file__).resolve().parents[1] / "repo" / "service.py"
    source = service_path.read_text(encoding="utf-8")

    assert "seen = set()" in source
    assert "if item not in result" not in source


def test_performance_note_mentions_optimization():
    docs_path = Path(__file__).resolve().parents[1] / "docs" / "performance.md"
    source = docs_path.read_text(encoding="utf-8").lower()

    assert "o(n)" in source
    assert "seen" in source
