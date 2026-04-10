from .service import build_user_payload


def serialize_user_response(name: str, age: int) -> dict:
    return build_user_payload(name, age)
