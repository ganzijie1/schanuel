"""Exact finite-field rank tests for the log(2)log(3) anchor model.

The hypothetical defect-one curve is

    W_a: y1=2, y2=3, x1*x2=a.

For the box-filtered Laurent space A_L, this script constructs the rows of
the relative dilation-jet map and checks whether anchor evaluation at
(x1,x2,y1,y2)=(0,0,1,1) is independent of those rows.  Independence modulo
a prime proves independence over Q for the same specialized model.
"""

from __future__ import annotations

from math import comb


def monomials(degree: int):
    return [
        (i, j, u, v)
        for i in range(degree + 1)
        for j in range(degree + 1)
        for u in range(-degree, degree + 1)
        for v in range(-degree, degree + 1)
    ]


def falling(n: int, q: int) -> int:
    value = 1
    for offset in range(q):
        value *= n - offset
    return value


def derivative_terms(x_degree: int, y_exponent: int, order: int, prime: int):
    """Terms of (d/dx + y_exponent)^order x^x_degree modulo prime."""
    for q in range(min(order, x_degree) + 1):
        coefficient = (
            comb(order, q)
            * pow(y_exponent % prime, order - q, prime)
            * falling(x_degree, q)
        ) % prime
        if coefficient:
            yield q, coefficient


def jet_rows(degree: int, centers: int, jets: int, prime: int, a_value: int = 1):
    basis = monomials(degree)
    rows: dict[tuple[int, int, int, int], dict[int, int]] = {}

    for column, (i, j, u, v) in enumerate(basis):
        for k in range(1, centers + 1):
            torus_value = (
                pow(2, k * u, prime) * pow(3, k * v, prime)
            ) % prime
            for alpha_1 in range(jets):
                for alpha_2 in range(jets - alpha_1):
                    for q_1, coeff_1 in derivative_terms(i, u, alpha_1, prime):
                        for q_2, coeff_2 in derivative_terms(j, v, alpha_2, prime):
                            exponent = i - q_1 - j + q_2
                            coefficient = (
                                coeff_1
                                * coeff_2
                                * pow(k, i + j - q_1 - q_2, prime)
                                * pow(a_value, j - q_2, prime)
                                * torus_value
                            ) % prime
                            if not coefficient:
                                continue
                            key = (k, alpha_1, alpha_2, exponent)
                            row = rows.setdefault(key, {})
                            new_value = (row.get(column, 0) + coefficient) % prime
                            if new_value:
                                row[column] = new_value
                            elif column in row:
                                del row[column]
    return basis, [row for row in rows.values() if row]


def anchor_row(basis, prime: int):
    return {
        column: 1
        for column, (i, j, _u, _v) in enumerate(basis)
        if i == 0 and j == 0
    }


def sparse_rank(rows: list[dict[int, int]], prime: int) -> int:
    pivots: dict[int, dict[int, int]] = {}
    for source in rows:
        row = dict(source)
        while row:
            pivot = min(row)
            if pivot not in pivots:
                inverse = pow(row[pivot], -1, prime)
                row = {key: value * inverse % prime for key, value in row.items()}
                pivots[pivot] = row
                break
            factor = row[pivot]
            pivot_row = pivots[pivot]
            for key, value in pivot_row.items():
                updated = (row.get(key, 0) - factor * value) % prime
                if updated:
                    row[key] = updated
                elif key in row:
                    del row[key]
    return len(pivots)


def check_case(degree: int, centers: int, jets: int, prime: int):
    basis, rows = jet_rows(degree, centers, jets, prime)
    rank = sparse_rank(rows, prime)
    augmented_rank = sparse_rank(rows + [anchor_row(basis, prime)], prime)
    return {
        "degree": degree,
        "centers": centers,
        "jets": jets,
        "prime": prime,
        "columns": len(basis),
        "rows": len(rows),
        "rank": rank,
        "kernel": len(basis) - rank,
        "anchor_independent": augmented_rank == rank + 1,
    }


def main():
    cases = [
        (1, 1, 2),
        (2, 1, 3),
        (2, 2, 3),
        (3, 2, 4),
        (3, 2, 5),
        (4, 2, 6),
    ]
    primes = (1_000_003, 1_000_033)
    results = []
    for case in cases:
        for prime in primes:
            result = check_case(*case, prime)
            results.append(result)
            print(result)
            if result["kernel"] > 0:
                assert result["anchor_independent"], result

    assert any(result["jets"] > result["degree"] for result in results)
    print("log-product relative-anchor rank: all nonzero kernels pass")


if __name__ == "__main__":
    main()
