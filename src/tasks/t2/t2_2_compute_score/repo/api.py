from .service import calculate_score


def get_score(values: list[int]) -> dict:
    return {"score": calculate_score(values)}
