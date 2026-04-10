from .models import build_success_response
from .service import fetch_profile


def get_profile() -> dict:
    profile = fetch_profile()
    return build_success_response(profile)
