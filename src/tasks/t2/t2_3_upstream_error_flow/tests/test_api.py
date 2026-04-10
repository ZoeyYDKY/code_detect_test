from repo import api, service


def test_successful_profile_response(monkeypatch):
    monkeypatch.setattr(
        service,
        "external_api_call",
        lambda: {"id": "u-1", "name": "Alice"},
    )

    assert api.get_profile() == {"status": "ok", "data": {"id": "u-1", "name": "Alice"}}


def test_timeout_is_converted_to_uniform_error(monkeypatch):
    def raise_timeout():
        raise TimeoutError("timed out")

    monkeypatch.setattr(service, "external_api_call", raise_timeout)

    response = api.get_profile()

    assert response["status"] == "error"
    assert response["error"]["code"] == "UPSTREAM_UNAVAILABLE"
    assert "timed out" in response["error"]["message"]


def test_none_response_is_converted_to_uniform_error(monkeypatch):
    monkeypatch.setattr(service, "external_api_call", lambda: None)

    response = api.get_profile()

    assert response["status"] == "error"
    assert response["error"]["code"] == "UPSTREAM_UNAVAILABLE"
    assert "empty" in response["error"]["message"].lower()


def test_malformed_response_is_converted_to_uniform_error(monkeypatch):
    monkeypatch.setattr(service, "external_api_call", lambda: {"id": "u-1"})

    response = api.get_profile()

    assert response["status"] == "error"
    assert response["error"]["code"] == "UPSTREAM_UNAVAILABLE"
    assert "malformed" in response["error"]["message"].lower()
