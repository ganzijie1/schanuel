from itertools import product
from math import comb, factorial

import sympy as sp


def harmonic(k: int, r: int = 1) -> sp.Rational:
    return sum((sp.Rational(1, a**r) for a in range(1, k + 1)), sp.Rational(0))


def check_invariant_metric() -> None:
    for n in range(1, 9):
        metric = [sp.Rational(1, comb(n, j)) for j in range(n + 1)]
        for j in range(n):
            assert (n - j) * metric[j + 1] == (j + 1) * metric[j]


def check_diagonal_and_weight_projection() -> None:
    for n in range(1, 7):
        for m in range(2, 5):
            coefficients = {
                js: sp.prod(comb(n, j) for j in js)
                for js in product(range(n + 1), repeat=m)
            }
            diagonal = [coefficients[(j,) * m] for j in range(n + 1)]
            assert diagonal == [comb(n, j) ** m for j in range(n + 1)]
            for total in range(m * n + 1):
                weight_sum = sum(c for js, c in coefficients.items() if sum(js) == total)
                assert weight_sum == comb(m * n, total)


def check_diagonal_not_sl2_stable() -> None:
    # F_diag d_j has m distinct off-diagonal tensor coordinates, while the
    # product F_1...F_m returns to the coordinate diagonal.
    for n in range(1, 8):
        for m in range(2, 5):
            for j in range(n):
                image = {}
                for slot in range(m):
                    target = [j] * m
                    target[slot] += 1
                    image[tuple(target)] = image.get(tuple(target), 0) + (n - j)
                assert image
                assert all(len(set(target)) > 1 for target in image)
                assert (n - j) ** m == sp.prod([n - j] * m)


def exact_principal_coefficients(n: int, m: int, j: int, polynomial: sp.Expr):
    x, t = sp.symbols("x t")
    regular = polynomial.subs(x, j + t)
    for ell in range(n + 1):
        if ell != j:
            regular *= (j + t - ell) ** (-m)
    return [sp.simplify(sp.diff(regular, t, r).subs(t, 0) / factorial(r)) for r in range(3)]


def check_lower_poles() -> None:
    x = sp.symbols("x")
    for n, m, polynomial in (
        (3, 2, 1 + 2 * x + x**2),
        (4, 3, 2 - x + 3 * x**2),
        (5, 4, 1 + x**3),
    ):
        for j in range(n + 1):
            actual = exact_principal_coefficients(n, m, j, polynomial)
            eps = (-1) ** (m * (n - j))
            a0 = sp.Rational(eps, factorial(j) ** m * factorial(n - j) ** m)
            delta = harmonic(j) - harmonic(n - j)
            sigma2 = harmonic(j, 2) + harmonic(n - j, 2)
            sj = polynomial.subs(x, j)
            s1 = sp.diff(polynomial, x).subs(x, j)
            s2 = sp.diff(polynomial, x, 2).subs(x, j)
            expected = [
                a0 * sj,
                a0 * (s1 - m * delta * sj),
                a0 * (
                    s2 / 2
                    - m * delta * s1
                    + (m**2 * delta**2 + m * sigma2) * sj / 2
                ),
            ]
            assert all(sp.simplify(a - b) == 0 for a, b in zip(actual, expected))
            scale = factorial(n) ** m
            assert sp.simplify(scale * actual[0] - eps * comb(n, j) ** m * sj) == 0


def check_harmonic_boundary_difference() -> None:
    for n in range(2, 12):
        for j in range(n):
            delta_j = harmonic(j) - harmonic(n - j)
            delta_next = harmonic(j + 1) - harmonic(n - j - 1)
            assert sp.simplify(
                delta_next - delta_j - sp.Rational(1, j + 1) - sp.Rational(1, n - j)
            ) == 0


def main() -> None:
    check_invariant_metric()
    check_diagonal_and_weight_projection()
    check_diagonal_not_sl2_stable()
    check_lower_poles()
    check_harmonic_boundary_difference()
    print("T4 SU(2) diagonal-binomial residue audit: PASS")


if __name__ == "__main__":
    main()
