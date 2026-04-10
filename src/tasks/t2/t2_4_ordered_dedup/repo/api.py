from .models import build_items_response
from .service import unique_in_order


def deduplicate_items(data: list[str]) -> dict:
    return build_items_response(unique_in_order(data))
