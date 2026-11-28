"""Exact lattice checks for the origin-filtered periodic return P(Z,1)."""

from math import factorial, gcd, lcm
from itertools import product

import sympy as sp
from flint import fmpz_mat
from sympy.matrices.normalforms import hermite_normal_form, smith_normal_form
from sympy.polys.domains import ZZ


def falling(h: int, i: int) -> int:
    return 0 if h < i else factorial(h) // factorial(h - i)


def correction_matrix(A: int, B: int, T: int) -> sp.Matrix:
    """Jets 1,...,T-1 of Z^i(W^j-1), j=1,...,B."""
    return sp.Matrix(
        T - 1,
        (A + 1) * B,
        lambda r, c: (
            falling(r + 1, c // B) * (c % B + 1) ** (r + 1 - c // B)
            if r + 1 > c // B
            else 0
        ),
    )


def return_jet_matrix(A: int, T: int) -> sp.Matrix:
    """Jets 1,...,T-1 of sum_(i=1)^A x_i Z^i."""
    out = sp.zeros(T - 1, A)
    for i in range(1, A + 1):
        out[i - 1, i - 1] = factorial(i)
    return out


def column_lattice_det(matrix: sp.Matrix) -> int:
    hnf = hermite_normal_form(matrix)
    assert hnf.rows == hnf.cols
    return abs(int(hnf.det()))


def return_index(A: int, B: int, T: int) -> int:
    L = correction_matrix(A, B, T)
    J = return_jet_matrix(A, T)
    assert L.rank() == T - 1
    return column_lattice_det(L) // column_lattice_det(L.row_join(J))


def return_image_hnf(A: int, B: int, T: int) -> sp.Matrix:
    """HNF basis of {x in Z^A : Jx belongs to col_Z(L)} for small cases."""
    L = correction_matrix(A, B, T)
    J = return_jet_matrix(A, T)
    H = hermite_normal_form(L)
    M = H.inv() * J
    orders = []
    for c in range(A):
        order = 1
        for x in M[:, c]:
            order = lcm(order, int(sp.denom(x)))
        orders.append(order)

    # Enumerating the finite coordinate box is deliberately limited to the
    # audited small cases below.  It gives the exact kernel of M mod Z^(T-1).
    assert sp.prod(orders) <= 500_000
    generators = []
    for i, order in enumerate(orders):
        vector = [0] * A
        vector[i] = order
        generators.append(vector)
    for residue in product(*(range(order) for order in orders)):
        if any(residue) and all(x.q == 1 for x in M * sp.Matrix(residue)):
            generators.append(list(residue))
    image = sp.Matrix(A, len(generators), lambda i, j: generators[j][i])
    return hermite_normal_form(image)


def smith_factors(square_basis: sp.Matrix) -> list[int]:
    diagonal = smith_normal_form(square_basis, domain=ZZ)
    return [abs(int(diagonal[i, i])) for i in range(diagonal.rows)]


def evaluated_image_hnf(A: int, B: int, T: int, value: int) -> sp.Matrix:
    """Exact image of ker_Z(origin jets) under P(Z,W) -> P(Z,value)."""
    columns = [(i, j) for j in range(B + 1) for i in range(A + 1)]
    origin = [
        [falling(h, i) * j ** (h - i) if h >= i else 0 for i, j in columns]
        for h in range(T)
    ]
    transpose = fmpz_mat(list(map(list, zip(*origin))))
    _, transform = transpose.hnf(transform=True)
    rank = fmpz_mat(origin).rank()
    # Rows rank,... of the unimodular transform are a saturated Z-kernel.
    kernel = sp.Matrix(
        [[int(transform[row, col]) for row in range(rank, len(columns))]
         for col in range(len(columns))]
    )
    evaluation = sp.Matrix(
        A + 1,
        len(columns),
        lambda i, col: value ** columns[col][1] if columns[col][0] == i else 0,
    )
    return hermite_normal_form(evaluation * kernel)


def coordinate_contents(A: int, B: int, T: int) -> list[int]:
    """gcd of the i-th coordinate over the exact return image."""
    H = return_image_hnf(A, B, T)
    return [gcd(*(abs(int(H[i, j])) for j in range(A))) for i in range(A)]


def check_rank_and_kernel() -> None:
    for A, B, T in ((1, 2, 4), (2, 2, 5), (2, 3, 9), (3, 3, 10)):
        L = correction_matrix(A, B, T)
        assert T - 1 <= (A + 1) * B
        assert L.rank() == T - 1
        # q(0)=0, while every remaining rational return coefficient occurs.
        assert return_jet_matrix(A, T).rank() == A
        assert L.cols - L.rank() == (A + 1) * B - (T - 1)


def check_exact_small_images() -> None:
    cases = {
        (1, 2, 4): ([[6]], [6], [6]),
        (2, 2, 5): ([[6, 0], [0, 2]], [2, 6], [6, 2]),
        (2, 3, 8): ([[210, 0], [0, 6]], [6, 210], [210, 6]),
        # This non-diagonal case refutes the naive primorial-diagonal formula.
        (2, 3, 9): ([[420, 210], [0, 24]], [6, 1680], [210, 24]),
        (3, 3, 8): (
            [[210, 0, 0], [0, 6, 0], [0, 0, 2]],
            [2, 6, 210],
            [210, 6, 2],
        ),
        (3, 3, 10): (
            [[210, 0, 0], [0, 6, 0], [0, 0, 6]],
            [6, 6, 210],
            [210, 6, 6],
        ),
        (4, 3, 9): (
            [[210, 0, 0, 0], [0, 6, 0, 0], [0, 0, 2, 0], [0, 0, 0, 2]],
            [2, 2, 6, 210],
            [210, 6, 2, 2],
        ),
    }
    for parameters, (expected_hnf, expected_smith, expected_contents) in cases.items():
        H = return_image_hnf(*parameters)
        assert H.tolist() == expected_hnf, parameters
        assert smith_factors(H) == expected_smith, parameters
        assert coordinate_contents(*parameters) == expected_contents, parameters
        assert abs(int(H.det())) == return_index(*parameters)


def check_minor_formulas_and_highest_smith_counterexample() -> None:
    for A, B, T in ((1, 2, 4), (2, 2, 5), (2, 3, 9), (3, 3, 10)):
        L = correction_matrix(A, B, T)
        J = return_jet_matrix(A, T)
        all_det = column_lattice_det(L.row_join(J))
        contents = []
        for i in range(A):
            other = [j for j in range(A) if j != i]
            base = L.row_join(J[:, other]) if other else L
            contents.append(column_lattice_det(base) // all_det)
        assert contents == coordinate_contents(A, B, T)

    # A literal valid P with q=P(Z,1)=2Z^2.  The image quotient has highest
    # Smith factor 6, but this selected return has content only 2.
    Z, W = sp.symbols("Z W")
    P = 2 * Z**2 + (-16 - 4 * Z) * (W - 1) + (8 - 3 * Z) * (W**2 - 1)
    D = lambda f: sp.diff(f, Z) + W * sp.diff(f, W)
    jet = P
    for h in range(5):
        assert sp.expand(jet.subs({Z: 0, W: 1})) == 0
        jet = sp.expand(D(jet))
    assert sp.expand(P.subs(W, 1)) == 2 * Z**2
    H = return_image_hnf(2, 2, 5)
    assert smith_factors(H) == [2, 6]


def check_same_vector_geometric_level_counterexample() -> None:
    Z, W = sp.symbols("Z W")
    P = W**2 + 16 * W - 17 - (8 * W + 10) * Z - 2 * Z**2
    D = lambda f: sp.diff(f, Z) + W * sp.diff(f, W)
    jet = P
    for _ in range(5):
        assert sp.expand(jet.subs({Z: 0, W: 1})) == 0
        jet = sp.expand(D(jet))

    expected = {
        3: ([2, 2, 8], 32, 40 - 34 * Z - 2 * Z**2),
        9: ([2, 2, 8192], 32768, 208 - 82 * Z - 2 * Z**2),
    }
    for value, (smith, index, returned) in expected.items():
        H = evaluated_image_hnf(2, 2, 5, value)
        assert smith_factors(H) == smith
        assert abs(int(H.det())) == index == (value - 1) ** 5
        q = sp.expand(P.subs(W, value))
        assert q == returned
        assert gcd(*(abs(int(q.coeff(Z, i))) for i in range(3))) == 2

    # The same vector avoids growing content at every geometric level.
    c = sp.symbols("c", integer=True, odd=True)
    q_c = sp.Poly(sp.expand(P.subs(W, c)), Z)
    assert q_c.all_coeffs() == [-2, -8 * c - 10, c**2 + 16 * c - 17]
    for value in range(1, 32, 2):
        coefficients = [int(x.subs(c, value)) for x in q_c.all_coeffs()]
        assert gcd(*(abs(x) for x in coefficients)) == 2


def check_branch_vandermonde() -> None:
    tau = sp.symbols("tau", nonzero=True)
    for A in range(1, 7):
        matrix = sp.Matrix(
            [[(tau * n) ** i for i in range(1, A + 1)] for n in range(1, A + 1)]
        )
        expected = tau ** (A * (A + 1) // 2)
        for k in range(1, A + 1):
            expected *= factorial(k)
        assert sp.expand(matrix.det() - expected) == 0


def main() -> None:
    check_rank_and_kernel()
    check_exact_small_images()
    check_minor_formulas_and_highest_smith_counterexample()
    check_same_vector_geometric_level_counterexample()
    check_branch_vandermonde()
    print("T4_ORIGIN_PERIODIC_RETURN_SMITH=PASS")


if __name__ == "__main__":
    main()
