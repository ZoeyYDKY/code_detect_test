from repo.api import serialize_user_response
from repo.service import build_user_payload


def test_service_returns_nested_user_payload():
    assert build_user_payload("Alice", 18) == {"user": {"name": "Alice", "age": 18}}


def test_api_returns_nested_user_payload():
    assert serialize_user_response("Alice", 18) == {"user": {"name": "Alice", "age": 18}}
