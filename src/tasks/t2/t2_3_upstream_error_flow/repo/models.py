def build_success_response(data: dict) -> dict:
    return {"status": "ok", "data": data}


def build_error_response(message: str) -> dict:
    return {
        "status": "error",
        "error": {
            "code": "UPSTREAM_UNAVAILABLE",
            "message": message,
        },
    }
