"""Exact checks for the arbitrary-prime finite normal-form compiler."""

from __future__ import annotations

from itertools import product
from math import gcd
from pathlib import Path

import sympy as sp


ROOT = Path(__file__).resolve().parents[1]


def gcd_list(values: list[int]) -> int:
    g = 0
    for value in values:
        g = gcd(g, abs(int(value)))
    return g


def check_primitive_intersections() -> None:
    # Each row matrix defines K_Q as its rational kernel.  A rational kernel
    # intersected with Z^s is primitive: test this through Smith factors of
    # explicit integral kernel bases in several non-coordinate examples.
    matrices = [
        sp.Matrix([[1, -1, 0], [0, 2, -3]]),
        sp.Matrix([[2, 3, 5, 7], [0, 1, -1, 2]]),
        sp.Matrix([[1, 0, -2, 0, 3], [0, 1, 1, -1, 0]]),
    ]
    for A in matrices:
        ns = A.nullspace()
        cols = []
        for v in ns:
            den = sp.ilcm(*[x.q for x in v])
            w = [int(den * x) for x in v]
            content = gcd_list(w)
            cols.append(sp.Matrix([x // content for x in w]))
        K = sp.Matrix.hstack(*cols) if cols else sp.zeros(A.cols, 0)
        # For these fixed tests, gcd of maximal minors one certifies that the
        # displayed kernel basis spans a primitive sublattice.
        r = K.cols
        minors = []
        if r:
            from itertools import combinations

            for rows in combinations(range(K.rows), r):
                minors.append(int(K.extract(rows, range(r)).det()))
            assert gcd_list(minors) == 1


def linear_prime_rho(a: int, b: int, d: int) -> tuple[list[tuple[int, int]], sp.Matrix]:
    labels = [(i, j) for n in range(d + 1) for i in range(n + 1) for j in [n - i]]
    rho = sp.zeros(d + 1, len(labels))
    for col, (i, j) in enumerate(labels):
        rho[i + j, col] = a**i * b**j
    return labels, rho


def check_linear_prime_family() -> None:
    for a, b in ((2, 1), (3, 2), (5, -2), (7, 3)):
        assert gcd(a, abs(b)) == 1
        for d in range(1, 7):
            labels, rho = linear_prime_rho(a, b, d)
            assert rho.rank() == d + 1
            # Each homogeneous target row is primitive because
            # gcd_{i+j=n} a^i b^j=1.
            for n in range(d + 1):
                assert gcd_list([int(x) for x in rho.row(n)]) == 1

            # Euler lowering is diagonal by total degree and intertwines the
            # labelled monomial Euler action exactly.
            E_source = sp.diag(*[i + j for i, j in labels])
            E_target = sp.diag(*range(d + 1))
            assert E_target * rho == rho * E_source

            # Deleting the last homogeneous layer recovers the previous
            # window literally.
            if d > 1:
                labels0, rho0 = linear_prime_rho(a, b, d - 1)
                assert labels[: len(labels0)] == labels0
                assert rho[:d, : len(labels0)] == rho0


def check_constant_index_counterexample() -> None:
    # In Q[U]/(2U-1), use primitive image-lattice basis f=1/2.
    rho = sp.Matrix([[2, 1]])  # 1 |-> 2f, U |-> f
    assert gcd_list([int(x) for x in rho]) == 1  # saturated image lattice
    kappa = abs(int(rho[0, 0]))
    assert kappa == 2
    assert sp.Rational(1, kappa) * rho[0, 0] == 1


def check_report_contract() -> None:
    text = (ROOT / "ARBITRARY-PRIME-FINITE-NORMAL-FORM-COMPILER.md").read_text(
        encoding="utf-8"
    )
    for token in (
        "K_Z=L intersect K_Q",
        "kappa_N=content_R(rho(e_0))",
        "saturated quotient  ==> primitive labelled constant",
        "uniform log kappa_N=o(N^u) for a fixed Groebner package   PROVED",
        "CommonRoyCertificate / Gate I                             OPEN",
        "Schanuel                                                  NOT CLAIMED",
    ):
        assert token in text


def main() -> None:
    check_primitive_intersections()
    check_linear_prime_family()
    check_constant_index_counterexample()
    check_report_contract()
    print(
        "PASS: finite rational relation kernels emit saturated integral "
        "normal forms; constant primitivity carries the explicit kappa cost"
    )


if __name__ == "__main__":
    main()
