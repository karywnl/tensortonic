def target_encoding(categories: list, targets: list) -> list:
    """
    Returns each category replaced by its mean target.
    """
    # Write code here
    mean_map = {}
    n = len(categories)
    for i in range(n):
        if categories[i] not in mean_map:
            mean_map[categories[i]] = [0.0, 0.0]
        mean_map[categories[i]][0] += targets[i]
        mean_map[categories[i]][1] += 1

    for key, value in mean_map.items():
        mean_map[key] = value[0] / value[1]

    result = [0] * n
    for i in range(n):
        result[i] = mean_map[categories[i]]

    return result
        
        