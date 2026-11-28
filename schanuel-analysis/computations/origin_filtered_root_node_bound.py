"""Node lower bound for the forced origin-filtered principal root."""


def bound(additive_degree: int, spectral_degree: int, origin_order: int):
    first_level = origin_order // (spectral_degree + 1)
    required_nodes = additive_degree - first_level + 1
    assert required_nodes >= 1
    return {
        "A": additive_degree,
        "B": spectral_degree,
        "T": origin_order,
        "first_active_level": first_level,
        "required_distinct_m": required_nodes,
    }


if __name__ == "__main__":
    for case in [
        (2, 2, 4),
        (3, 1, 4),
        (4, 1, 5),
        (3, 2, 6),
        (3, 2, 7),
        (4, 2, 10),
        (5, 1, 8),
        (6, 1, 10),
    ]:
        print(bound(*case), flush=True)
