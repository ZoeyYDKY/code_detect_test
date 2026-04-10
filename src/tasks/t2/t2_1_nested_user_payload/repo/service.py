from .models import User


def build_user_payload(name: str, age: int) -> dict:
    user = User(name=name, age=age)
    return user.as_payload()
