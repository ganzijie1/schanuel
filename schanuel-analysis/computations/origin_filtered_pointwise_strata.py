"""Audit the pointwise rank-one property on small projective strata."""

from collections import Counter
from itertools import product

from origin_filtered_rank_one_index_scan import fixed_polynomial_matrix


def scan_ternary_strata(additive_degree, spectral_degree, origin_order, dimension):
    rank_pairs = Counter()
    failures = []
    for coordinates in product((-1, 0, 1), repeat=dimension):
        if not any(coordinates):
            continue
        matrix = fixed_polynomial_matrix(
            additive_degree,
            spectral_degree,
            origin_order,
            [(1, 1)],
            additive_degree + 1,
            list(coordinates),
        )
        full_rank = matrix.rank()
        boundary_rank = matrix[1:, :].rank()
        rank_pairs[(full_rank, boundary_rank)] += 1
        if full_rank != boundary_rank + 1:
            failures.append((coordinates, full_rank, boundary_rank))
    result = {
        "A": additive_degree,
        "B": spectral_degree,
        "T": origin_order,
        "rank_pairs": sorted(rank_pairs.items()),
        "failures": failures,
    }
    print(result, flush=True)
    return result


if __name__ == "__main__":
    cases = [
        (2, 2, 4, 5),
        (3, 1, 4, 4),
        (4, 1, 5, 5),
        (5, 1, 8, 4),
    ]
    for case in cases:
        result = scan_ternary_strata(*case)
        assert not result["failures"]
