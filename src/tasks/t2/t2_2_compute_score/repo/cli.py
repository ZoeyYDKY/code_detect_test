from .service import calculate_score


def render_score(values: list[int]) -> str:
    return f"score={calculate_score(values)}"
