def unique_in_order(data: list[str]) -> list[str]:
    result = []
    for item in data:
        if item not in result:
            result.append(item)
    return result
