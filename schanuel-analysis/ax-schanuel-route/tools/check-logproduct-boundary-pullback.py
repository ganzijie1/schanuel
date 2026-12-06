"""Verify the boundary-pullback normal form for log-product radial jets."""

from __future__ import annotations

import importlib.util
from math import comb, factorial
from pathlib import Path


_RADIAL_PATH = Path(__file__).with_name("check-logproduct-radial-anchor.py")
_SPEC = importlib.util.spec_from_file_location("logproduct_radial_anchor", _RADIAL_PATH)
assert _SPEC is not None and _SPEC.loader is not None
_RADIAL = importlib.util.module_from_spec(_SPEC)
_SPEC.loader.exec_module(_RADIAL)

anchor_row = _RADIAL.anchor_row
dense_rank = _RADIAL.dense_rank
monomials = _RADIAL.monomials
radial_rows = _RADIAL.radial_rows


def w_jet_rows(
    degree: int,
    centers: int,
    jets: int,
    prime: int,
    a_value: int = 1,
):
    """Rows obtained after the triangular change w=exp(tau)-1."""
    basis = monomials(degree)
    rows: dict[tuple[int, int, int], dict[int, int]] = {}

    for column, (i, j, u, v) in enumerate(basis):
        additive_degree = i + j
        for k in range(1, centers + 1):
            torus_value = pow(2, k * u, prime) * pow(3, k * v, prime) % prime
            for order in range(jets):
                for p in range(order + 1):
                    for r in range(order - p + 1):
                        added_degree = p + r
                        polynomial_order = order - added_degree
                        if polynomial_order > additive_degree:
                            continue
                        exponent = i - j + p - r
                        value = (
                            comb(additive_degree, polynomial_order)
                            * pow(factorial(p) * factorial(r), -1, prime)
                            * pow(u, p, prime)
                            * pow(v, r, prime)
                            * pow(k, additive_degree + added_degree, prime)
                            * pow(a_value, j + r, prime)
                            * torus_value
                        ) % prime
                        if not value:
                            continue
                        row = rows.setdefault((k, order, exponent), {})
                        row[column] = (row.get(column, 0) + value) % prime

    return basis, [row for row in rows.values() if row]


def check_case(degree: int, centers: int, jets: int, prime: int = 1_000_003):
    radial_basis, radial = radial_rows(degree, centers, jets, prime)
    w_basis, w_rows = w_jet_rows(degree, centers, jets, prime)
    assert radial_basis == w_basis

    columns = len(radial_basis)
    radial_rank = dense_rank(radial, columns, prime)
    w_rank = dense_rank(w_rows, columns, prime)
    combined_rank = dense_rank(radial + w_rows, columns, prime)
    w_anchor_rank = dense_rank(w_rows + [anchor_row(w_basis)], columns, prime)

    result = {
        "degree": degree,
        "centers": centers,
        "jets": jets,
        "radial_rank": radial_rank,
        "w_rank": w_rank,
        "combined_rank": combined_rank,
        "kernel": columns - w_rank,
        "anchor_independent": w_anchor_rank == w_rank + 1,
    }
    assert radial_rank == w_rank == combined_rank, result
    return result


def main():
    for case in ((1, 1, 4), (1, 4, 2), (2, 2, 7), (2, 4, 6)):
        result = check_case(*case)
        print(result, flush=True)
        assert result["kernel"] > 0, result
        assert result["anchor_independent"], result
    print("boundary-pullback normal form passed")


if __name__ == "__main__":
    main()
