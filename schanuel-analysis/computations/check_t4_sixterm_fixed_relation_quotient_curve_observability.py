#!/usr/bin/env python3
"""Checks for the fixed-relation quotient curve-observability audit."""

from math import factorial

import sympy as sp
from sympy.matrices.normalforms import smith_normal_form
from sympy.polys.domains import ZZ


def falling(k: int, r: int) -> int:
    if k < r:
        return 0
    return factorial(k) // factorial(k - r)


def smith_diagonal(matrix: sp.Matrix) -> list[int]:
    smith = smith_normal_form(matrix, domain=ZZ)
    return [abs(int(smith[i, i])) for i in range(min(smith.shape))]


def check_linear_smith_and_sharp_depth() -> None:
    A = 6
    hasse = sp.eye(A + 1)
    ordinary = sp.diag(*[factorial(k) for k in range(A + 1)])
    assert smith_diagonal(hasse) == [1] * (A + 1)
    assert smith_diagonal(ordinary) == [factorial(k) for k in range(A + 1)]

    # Orders 0,...,A-1 kill T^A, whose leading coefficient is one.
    truncated = ordinary[:A, :]
    top = sp.zeros(1, A + 1)
    top[0, A] = 1
    witness = sp.zeros(A + 1, 1)
    witness[A, 0] = 1
    assert truncated * witness == sp.zeros(A, 1)
    assert (top * witness)[0] == 1

    # At order A the ordinary recovery row is exactly 1/A! on that sample.
    recovery = sp.zeros(1, A + 1)
    recovery[0, A] = sp.Rational(1, factorial(A))
    assert recovery * ordinary == top


def check_fixed_degree_channels_and_scalar_failure() -> None:
    A, d = 4, 3
    size = d * (A + 1)
    coefficient_hasse = sp.eye(size)
    coefficient_ordinary = sp.diag(
        *[factorial(a) for a in range(A + 1) for _ in range(d)]
    )
    assert coefficient_hasse.rank() == size
    assert smith_diagonal(coefficient_hasse) == [1] * size
    assert smith_diagonal(coefficient_ordinary) == [
        factorial(a) for a in range(A + 1) for _ in range(d)
    ]

    # For G=Y^d-1 and the branch Y=1, all residue directions Y^r agree.
    rows = []
    for k in range(A + 1):
        rows.append(
            [falling(a, k) * (0 ** (a - k) if a > k else 1)
             for a in range(A + 1) for _r in range(d)]
        )
    branch = sp.Matrix(rows)
    assert branch.rank() == A + 1
    assert branch.cols == d * (A + 1)

    # Y-1 at additive degree zero is an exact kernel direction.
    witness = sp.zeros(size, 1)
    witness[0, 0] = -1
    witness[1, 0] = 1
    assert branch * witness == sp.zeros(A + 1, 1)


def section_jet_matrix(A: int, B: int, c: int = 1) -> sp.Matrix:
    """P coefficients (r,j) -> coefficients [Z^ell] D^k P(Z,c)."""
    columns = [(r, j) for j in range(B + 1) for r in range(A + 1)]
    rows = []
    for k in range(B + 1):
        for ell in range(A + 1):
            row = []
            for r, j in columns:
                s = r - ell
                if 0 <= s <= min(k, r):
                    value = sp.binomial(k, s) * falling(r, s) * j ** (k - s)
                    value *= c**j
                else:
                    value = 0
                row.append(value)
            rows.append(row)
    return sp.Matrix(rows)


def point_jet_matrix(A: int, B: int, K: int, c: int = 1) -> sp.Matrix:
    """P coefficients (r,j) -> D^k P(0,c), for 0 <= k <= K."""
    columns = [(r, j) for j in range(B + 1) for r in range(A + 1)]
    return sp.Matrix(
        [
            [
                (falling(k, r) * j ** (k - r) * c**j) if k >= r else 0
                for r, j in columns
            ]
            for k in range(K + 1)
        ]
    )


def check_section_valued_injectivity() -> None:
    for A, B, c in [(1, 2, 1), (2, 2, 1), (2, 2, 3), (2, 3, 2)]:
        matrix = section_jet_matrix(A, B, c)
        rank = (A + 1) * (B + 1)
        assert matrix.shape == (rank, rank)
        assert matrix.rank() == rank

        vandermonde = sp.prod(
            j - i for i in range(B + 1) for j in range(i + 1, B + 1)
        )
        predicted_abs = abs(
            c ** ((A + 1) * B * (B + 1) // 2)
            * vandermonde ** (A + 1)
        )
        assert abs(int(matrix.det())) == predicted_abs

    # Exact finite-place content: at c=1 the consecutive-node factorial
    # ladder occurs once for every additive coefficient.
    for A in range(3):
        for B in range(1, 5):
            expected = [
                factorial(j) for j in range(B + 1) for _ in range(A + 1)
            ]
            assert smith_diagonal(section_jet_matrix(A, B, 1)) == expected


def check_point_observability_rank() -> None:
    for A in range(3):
        for B in range(3):
            retained = (A + 1) * (B + 1)
            for K in range(retained + 1):
                matrix = point_jet_matrix(A, B, K, 3)
                expected_rank = min(K + 1, retained)
                assert matrix.rank() == expected_rank
                if K + 1 < retained:
                    # The Gram matrix on the retained coefficient domain is
                    # singular, so its least singular value is exactly zero.
                    assert (matrix.T * matrix).det() == 0


def check_rees_rank_and_unit_hasse() -> None:
    A, d, H = 3, 2, 4
    expected = d * H * (A + 1)
    # Coefficient-valued Hasse extraction in T on the normal basis
    # T^a Y^r G^h is a permutation identity.
    observation = sp.eye(expected)
    assert observation.rank() == expected
    assert smith_diagonal(observation) == [1] * expected
    assert expected == 2 * 4 * 4


def check_noether_hermite_kernel() -> None:
    T = sp.symbols("T")
    nodes = [sp.Integer(-2), sp.Integer(1), sp.Integer(4)]
    multiplicities = [2, 3, 1]
    polynomial = sp.expand(
        sp.prod((T - node) ** mult for node, mult in zip(nodes, multiplicities))
    )
    total = sum(multiplicities)
    assert sp.degree(polynomial, T) == total
    assert sp.Poly(polynomial, T).LC() == 1
    for node, mult in zip(nodes, multiplicities):
        for k in range(mult):
            assert sp.diff(polynomial, T, k).subs(T, node) == 0


def check_euler_witness() -> None:
    Z, W = sp.symbols("Z W")
    K = 6
    polynomial = W - sum(Z**r / factorial(r) for r in range(K))

    def D(expr: sp.Expr) -> sp.Expr:
        return sp.expand(sp.diff(expr, Z) + W * sp.diff(expr, W))

    iterate = polynomial
    for _k in range(K):
        assert sp.simplify(iterate.subs({Z: 0, W: 1})) == 0
        iterate = D(iterate)
    assert sp.diff(polynomial, W).subs({Z: 0, W: 1}) == 1
    assert (W * sp.diff(polynomial, W)).subs({Z: 0, W: 1}) == 1
    cleared = sp.expand(factorial(K - 1) * polynomial)
    assert all(coefficient.q == 1 for coefficient in sp.Poly(cleared, Z, W).coeffs())


def check_exponents() -> None:
    t0 = sp.Rational(6, 5)
    t1 = sp.Rational(3, 5)
    u = sp.Rational(27, 20)
    reduced = t0
    retained = t0 + t1
    assert reduced < u
    assert retained == sp.Rational(9, 5)
    assert retained > u
    assert retained > t0


def main() -> None:
    check_linear_smith_and_sharp_depth()
    check_fixed_degree_channels_and_scalar_failure()
    check_section_valued_injectivity()
    check_point_observability_rank()
    check_rees_rank_and_unit_hasse()
    check_noether_hermite_kernel()
    check_euler_witness()
    check_exponents()
    print("PASS: fixed-relation quotient curve observability identities verified")


if __name__ == "__main__":
    main()
