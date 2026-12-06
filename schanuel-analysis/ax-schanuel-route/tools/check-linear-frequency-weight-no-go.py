"""Audit the linear amplitude/frequency-weight no-go of Note 1575."""

from __future__ import annotations

from math import comb, factorial

import sympy as sp

import importlib.util
from pathlib import Path


def load_cap_module():
    path = Path(__file__).with_name("check-associated-graded-centre-cap.py")
    spec = importlib.util.spec_from_file_location("graded_cap", path)
    module = importlib.util.module_from_spec(spec)
    assert spec.loader is not None
    spec.loader.exec_module(module)
    return module


def positive_leading_matrix(degree: int, prefix: int) -> sp.Matrix:
    # Rows K^q, columns (s,k,i)=(D-r,D-r,r).
    return sp.Matrix(
        [
            [
                0
                if q < r
                else factorial(q) // factorial(q - r)
                * (degree - r) ** (q - r)
                for r in range(1, prefix + 1)
            ]
            for q in range(1, prefix + 1)
        ]
    )


def negative_face_matrix(degree: int, order: int) -> sp.Matrix:
    # Rows K^order S^v, columns (s,0,order), 0<=s<=D-order.
    width = degree - order + 1
    return sp.Matrix(
        [
            [factorial(order) * s**v for s in range(width)]
            for v in range(width)
        ]
    )


def positive_cap_count(alpha: int, beta: int, prefix: int) -> int:
    height = (alpha + beta) * prefix
    return sum(
        b + 1
        for a in range(prefix + 1)
        for b in range(height // beta + 1)
        if (alpha + beta) * a + beta * b <= height
    )


def negative_cap_lower_bound(degree: int, prefix: int) -> int:
    return sum(degree - a + 1 for a in range(prefix + 1))


def main() -> None:
    cap = load_cap_module()
    first = None
    print("D R positive_det negative_U1_det")
    for degree in range(5, 31):
        _h, threshold, prefix = cap.cutoff_data(degree)
        if not prefix:
            continue
        positive = positive_leading_matrix(degree, prefix)
        expected = sp.prod(factorial(r) for r in range(1, prefix + 1))
        assert positive.det() == expected

        negative = negative_face_matrix(degree, 1)
        assert negative.det() != 0

        # Any positive integer alpha,beta has a cubic terminal cap once it
        # contains all leading prefix nodes.
        for alpha, beta in ((1, 1), (2, 1), (1, 3), (7, 5)):
            count = positive_cap_count(alpha, beta, prefix)
            assert count >= comb(prefix + 3, 3)

        # For beta<0, even the k=0 face gives a quadratic lower bound.
        assert negative_cap_lower_bound(degree, prefix) >= (
            (prefix + 1) * (degree - prefix + 1)
        )

        if first is None:
            first = (
                degree,
                prefix,
                int(positive.det()),
                int(negative.det()),
            )
        if degree in (5, 10, 20, 30):
            print(degree, prefix, positive.det(), negative.det())

        assert prefix < threshold
        assert degree < threshold

    assert first == (5, 1, 1, 288)
    print("FIRST_LINEAR_NO_GO", first)
    print("PASS: every viable linear frequency weight is killed by low pivots")


if __name__ == "__main__":
    main()
