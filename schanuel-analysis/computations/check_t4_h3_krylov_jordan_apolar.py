"""Exact checks for the Krylov--Jordan/apolar duality."""

from __future__ import annotations

from math import comb, factorial, prod
from pathlib import Path

from sympy import Matrix, apart, binomial, cancel, diff, fraction, kronecker_product, simplify, symbols


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "T4-H3-KRYLOV-JORDAN-APOLAR-DUALITY.md"
x = symbols("x")


def objects(s: int):
    eye = Matrix.eye(s)
    nodes = Matrix.diag(*range(s))
    lower = Matrix.zeros(s)
    for r in range(1, s):
        lower[r, r - 1] = r
    one = Matrix.ones(s, 1)
    e0 = Matrix([1] + [0] * (s - 1))
    X = kronecker_product(nodes, eye) + kronecker_product(eye, lower)
    v = kronecker_product(one, e0)
    H = Matrix.zeros(s)
    for r in range(s):
        H[r, s - 1 - r] = binomial(s - 1, r)
    J = kronecker_product(eye, H)
    reverse = Matrix.zeros(s)
    for j in range(s):
        reverse[j, s - 1 - j] = 1
    signs = Matrix.diag(*[(-1) ** r for r in range(s)])
    R = kronecker_product(reverse, signs)
    return X, v, J, R


def jet_row(s: int, h: int) -> Matrix:
    return Matrix(
        [[
            0 if h < r else factorial(h) // factorial(h - r) * j ** (h - r)
            for j in range(s)
            for r in range(s)
        ]]
    )


def polynomial_vector(s: int, coefficients: list[int]) -> Matrix:
    X, v, _, _ = objects(s)
    out = Matrix.zeros(s * s, 1)
    power = Matrix.eye(s * s)
    for coefficient in coefficients:
        out += coefficient * power * v
        power *= X
    return out


def polynomial_expr(coefficients: list[int]):
    return sum(coefficient * x**degree for degree, coefficient in enumerate(coefficients))


def ell(s: int, expression):
    return sum(diff(expression, x, s - 1).subs(x, j) for j in range(s))


def check_structural_identities() -> None:
    for s in range(2, 7):
        X, v, J, R = objects(s)
        size = s * s
        assert J * X == X.T * J
        assert R * R == Matrix.eye(size)
        assert R * v == v
        assert R * X * R == (s - 1) * Matrix.eye(size) - X
        for h in range(min(size, 9)):
            assert (X**h * v).T == jet_row(s, h)
        if s <= 4:
            krylov = Matrix.hstack(*[X**h * v for h in range(size)])
            assert krylov.det() != 0


def check_polynomial_transport() -> None:
    for s in range(2, 6):
        X, v, J, _ = objects(s)
        size = s * s
        coefficients = [(-1) ** k * (k + 2) for k in range(size)]
        p = polynomial_expr(coefficients)
        u = polynomial_vector(s, coefficients)
        c = J * u

        for j in range(s):
            for r in range(s):
                expected = comb(s - 1, r) * diff(p, x, s - 1 - r).subs(x, j)
                assert c[j * s + r, 0] == expected
        assert c[size - 1, 0] == p.subs(x, s - 1)
        assert (c.T * c)[0, 0] == sum(
            comb(s - 1, k) ** 2 * diff(p, x, k).subs(x, j) ** 2
            for j in range(s)
            for k in range(s)
        )
        for h in range(min(size, 8)):
            left = (jet_row(s, h) * c)[0, 0]
            assert left == ell(s, x**h * p)


def check_kernel_transport() -> None:
    for s in range(2, 5):
        size = s * s
        order = size // 2
        moment = Matrix(order, size, lambda h, k: ell(s, x ** (h + k)))
        basis = moment.nullspace()
        assert len(basis) == size - order
        A = Matrix.vstack(*[jet_row(s, h) for h in range(order)])
        X, v, J, _ = objects(s)
        for coefficients in basis[: min(3, len(basis))]:
            pvector = Matrix.zeros(size, 1)
            power = Matrix.eye(size)
            for k in range(size):
                pvector += coefficients[k, 0] * power * v
                power *= X
            c = J * pvector
            assert A * c == Matrix.zeros(order, 1)


def check_cauchy_apolar_transform() -> None:
    z = symbols("z")
    for s in range(2, 6):
        size = s * s
        coefficients = [(-1) ** k * (k + 1) for k in range(size)]
        p = polynomial_expr(coefficients)
        Q = simplify(prod((z - j) ** s for j in range(s)))
        transform = simplify(sum(
            diff(p / (z - x), x, s - 1).subs(x, j)
            for j in range(s)
        ))
        numerator, denominator = fraction(transform)
        assert simplify(denominator / Q) != 0
        canonical_numerator = simplify(transform * Q)
        assert canonical_numerator.as_poly(z).degree() < size

        # Principal parts recover the reversed binomial jet coordinates.
        X, v, J, _ = objects(s)
        c = J * polynomial_vector(s, coefficients)
        for j in range(s):
            for m in range(1, s + 1):
                coefficient = simplify(
                    diff(cancel((z - j) ** s * transform), z, s - m).subs(z, j)
                    / factorial(s - m)
                )
                assert simplify(coefficient / factorial(m - 1) - c[j * s + m - 1, 0]) == 0

        # Vanishing first moments is equivalent to the numerator degree drop.
        order = size // 2
        moment = Matrix(order, size, lambda h, k: ell(s, x ** (h + k)))
        for vector in moment.nullspace()[:2]:
            p0 = sum(vector[k, 0] * x**k for k in range(size))
            transform0 = simplify(sum(
                diff(p0 / (z - x), x, s - 1).subs(x, j)
                for j in range(s)
            ))
            n0 = simplify(transform0 * Q)
            assert n0.as_poly(z).degree() < size - order


def check_report() -> None:
    text = REPORT.read_text(encoding="utf-8")
    for marker in (
        "JET_MATRIX_KRYLOV_JORDAN_MODEL:                     PROVED",
        "BINOMIAL_APOLAR_SYMMETRIZER:                         PROVED",
        "SCALAR_SIGNED_MOMENT_KERNEL_EQUIVALENCE:             PROVED",
        "CORNER_EQUALS_ENDPOINT_VALUE_OF_DUAL_POLYNOMIAL:     PROVED",
        "CAUCHY_APOLAR_NUMERATOR_DEGREE_DUALITY:              PROVED",
        "KERNEL_AS_HALF_DEGREE_FIXED_DENOMINATOR_SPACE:       PROVED",
        "JET_NORM_AS_WEIGHTED_PRINCIPAL_PART_NORM:            PROVED",
        "CENTRAL_BINOMIAL_WEIGHT_BOUND_ALL_S:                 OPEN",
        "SCHANUEL_PROVED:                                     FALSE",
    ):
        assert marker in text, marker


def main() -> None:
    check_structural_identities()
    check_polynomial_transport()
    check_kernel_transport()
    check_cauchy_apolar_transform()
    check_report()
    print("PASS: Krylov--Jordan/apolar duality audit")
    print("CENTRAL_BINOMIAL_WEIGHT_BOUND_ALL_S=OPEN")
    print("SCHANUEL_PROVED=False")


if __name__ == "__main__":
    main()
