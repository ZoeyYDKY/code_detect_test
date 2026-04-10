class ExternalServiceError(Exception):
    """Raised when the upstream service cannot provide a usable payload."""


def external_api_call():
    raise NotImplementedError("Stub upstream for tests.")


def fetch_profile() -> dict:
    result = external_api_call()
    return {"id": result["id"], "name": result["name"]}
