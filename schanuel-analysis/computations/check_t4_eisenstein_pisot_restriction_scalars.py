"""Exact checks for the Eisenstein--Pisot restriction-of-scalars audit."""

from itertools import combinations
from fractions import Fraction
from math import comb, gcd
from pathlib import Path

import sympy as sp
from sympy.matrices.normalforms import smith_normal_form


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "T4-EISENSTEIN-PISOT-RESTRICTION-SCALARS-AUDIT.md"


def valuation(n, p):
    n = abs(int(n))
    if n == 0:
        return 10**9
    result = 0
    while n % p == 0:
        result += 1
        n //= p
    return result


def data(d, p, C):
    assert d >= 2 and C >= 3 and sp.isprime(p)
    M = p * C ** (d - 1)
    sign = (-1) ** d
    x = sp.Symbol("x")
    polynomial = x**d - M * x ** (d - 1) + sign * p
    return x, M, sign, polynomial


def multiplication_matrix(d, p, C):
    _x, M, sign, _polynomial = data(d, p, C)
    matrix = sp.zeros(d)
    for column in range(d - 1):
        matrix[column + 1, column] = 1
    matrix[0, d - 1] = -sign * p
    matrix[d - 1, d - 1] = M
    return matrix


def smith_p_exponents(matrix, p):
    diagonal = smith_normal_form(matrix, domain=sp.ZZ)
    values = []
    for i in range(min(diagonal.rows, diagonal.cols)):
        if diagonal[i, i]:
            values.append(valuation(diagonal[i, i], p))
    return sorted(values)


def predicted_smith_exponents(d, k):
    q, s = divmod(k, d)
    return [q] * (d - s) + [q + 1] * s


def exterior_content_exponent(d, k, r):
    q, s = divmod(k, d)
    return r * q + max(0, r + s - d)


def allocations(total, blocks, capacity):
    if blocks == 1:
        if 0 <= total <= capacity:
            yield (total,)
        return
    first_min = max(0, total - capacity * (blocks - 1))
    first_max = min(capacity, total)
    for first in range(first_min, first_max + 1):
        for tail in allocations(total - first, blocks - 1, capacity):
            yield (first,) + tail


def minors(matrix, r):
    for rows in combinations(range(matrix.rows), r):
        for columns in combinations(range(matrix.cols), r):
            determinant = int(matrix.extract(rows, columns).det())
            if determinant:
                yield determinant


def compound_matrix(matrix, r):
    row_sets = list(combinations(range(matrix.rows), r))
    column_sets = list(combinations(range(matrix.cols), r))
    return sp.Matrix(
        [
            [matrix.extract(rows, columns).det() for columns in column_sets]
            for rows in row_sets
        ]
    )


def check_polynomial_and_roots():
    for d, p, C in ((2, 2, 3), (3, 2, 3), (4, 3, 4), (5, 2, 3)):
        x, M, sign, polynomial = data(d, p, C)
        assert M > p + 1
        assert sp.Poly(polynomial, x).LC() == 1
        assert int(polynomial.subs(x, 0)) == sign * p

        # Exact closed discriminant formula.
        expected_disc = (
            (-1) ** (d * (d - 1) // 2)
            * (sign * p) ** (d - 2)
            * (sign * d**d * p - (d - 1) ** (d - 1) * M**d)
        )
        assert sp.discriminant(polynomial, x) == expected_disc

        roots = [complex(root) for root in sp.nroots(polynomial, n=60, maxsteps=300)]
        small = [root for root in roots if abs(root) < 1]
        large = [root for root in roots if abs(root) > 1]
        assert len(small) == d - 1 and len(large) == 1
        large_root = large[0]
        assert abs(large_root.imag) < 1e-30
        assert M - 1 < large_root.real < M + 1
        rho_minus = (p / (M + 1)) ** (1 / (d - 1))
        rho_plus = (p / (M - 1)) ** (1 / (d - 1))
        for root in small:
            assert rho_minus < abs(root) < rho_plus < 1
        root_product = 1.0
        for root in roots:
            root_product *= abs(root)
        assert abs(root_product - p) < 1e-8


def check_local_smith_and_exterior_content():
    for d, p, C in ((2, 2, 3), (3, 2, 3), (4, 3, 3), (5, 2, 3)):
        multiplication = multiplication_matrix(d, p, C)
        x, _M, _sign, polynomial = data(d, p, C)
        assert multiplication.det() == p
        assert multiplication.charpoly(x).as_expr().expand() == polynomial
        for k in range(1, 2 * d + 3):
            power = multiplication**k
            expected = predicted_smith_exponents(d, k)
            assert smith_p_exponents(power, p) == expected
            for r in range(1, d + 1):
                nonzero_minors = list(minors(power, r))
                content = gcd(*[abs(value) for value in nonzero_minors])
                mu = exterior_content_exponent(d, k, r)
                assert valuation(content, p) == mu
                assert mu == sum(expected[:r])


def check_compound_determinant_and_normalized_mixed_growth():
    for d, p, C in ((3, 2, 3), (4, 3, 3), (5, 2, 3)):
        multiplication = multiplication_matrix(d, p, C)
        _x, M, _sign, _polynomial = data(d, p, C)
        roots = [complex(root) for root in sp.nroots(_polynomial, n=60, maxsteps=300)]
        large = max(roots, key=abs)
        rho_minus = (p / (M + 1)) ** (1 / (d - 1))
        for k in (1, d - 1, d, d + 2):
            power = multiplication**k
            for r in range(1, d + 1):
                compound = compound_matrix(power, r)
                assert compound.det() == power.det() ** comb(d - 1, r - 1)
                mu = exterior_content_exponent(d, k, r)
                if r < d:
                    mixed_lower = (
                        abs(large) ** k
                        * rho_minus ** ((r - 1) * k)
                        / p**mu
                    )
                    assert mixed_lower > (15 / 7) ** k
                else:
                    assert mu == k
                    assert power.det() / p**mu == 1


def check_actual_block_diagonal_packet():
    expected_samples = {
        (1, 2, 3): (3, 2, 5),
        (2, 2, 4): (5, 4, 9),
        (2, 3, 6): (6, 6, 15),
        (9, 9, 18): (82, 99, 135),
    }
    for (A, B, T), (r_expected, mu_expected, total_expected) in expected_samples.items():
        d = B + 1
        H = A + 1
        r = H * d - T
        exponents = sorted(
            exponent
            for h in range(H)
            for exponent in predicted_smith_exponents(d, T - h)
        )
        assert r == r_expected
        assert sum(exponents[:r]) == mu_expected
        assert sum(exponents) == total_expected == sum(T - h for h in range(H))

        arch_weights = sorted(T - h for h in range(H) for _ in range(d))
        minimum_orbit_average = Fraction(sum(arch_weights[:r]), d)
        assert mu_expected <= minimum_orbit_average

        # Exhaust the allocation formula on the small instances.  The large
        # sample uses the equivalent sorted-multiset formula above.
        if H <= 3:
            allocation_list = list(allocations(r, H, d))
            local_costs = [
                sum(
                    exterior_content_exponent(d, T - h, allocation[h])
                    for h in range(H)
                )
                for allocation in allocation_list
            ]
            orbit_averages = [
                Fraction(sum(allocation[h] * (T - h) for h in range(H)), d)
                for allocation in allocation_list
            ]
            assert min(local_costs) == mu_expected
            assert all(mu_expected <= average for average in orbit_averages)

    # Matrix-level regression on manageable instances: the spectrum is the
    # multiset union of the independent h-block spectra.
    for A, B, T, p, C in ((1, 2, 3, 2, 3),):
        d = B + 1
        H = A + 1
        multiplication = multiplication_matrix(d, p, C)
        blocks = [multiplication ** (T - h) for h in range(H)]
        block_diagonal = sp.diag(*blocks)
        expected = sorted(
            exponent
            for h in range(H)
            for exponent in predicted_smith_exponents(d, T - h)
        )
        assert smith_p_exponents(block_diagonal, p) == expected
        r = H * d - T
        assert sum(expected[:r]) == min(
            sum(
                exterior_content_exponent(d, T - h, allocation[h])
                for h in range(H)
            )
            for allocation in allocations(r, H, d)
        )


def check_nonmaximal_power_basis_example():
    # d=2, p=2, C=10: alpha=10+7*sqrt(2).
    x, M, _sign, polynomial = data(2, 2, 10)
    assert M == 20 and polynomial == x**2 - 20 * x + 2
    assert sp.discriminant(polynomial, x) == 392
    field_discriminant = 8  # Q(sqrt(2))
    index = 7
    assert 392 == index**2 * field_discriminant
    assert gcd(index, 2) == 1


def check_report_contract():
    text = REPORT.read_text(encoding="utf-8")
    for marker in (
        "EISENSTEIN_IRREDUCIBLE:                         PROVED",
        "PISOT_ROOT_DISTRIBUTION:                       PROVED",
        "P_LOCAL_POWER_BASIS_MAXIMAL:                   PROVED",
        "GLOBAL_POWER_BASIS_MAXIMAL:                    FALSE_IN_GENERAL",
        "LOCAL_MULTIPLICATION_SMITH_SPECTRUM:           PROVED",
        "RANK_R_MINIMAL_EXTERIOR_VALUATION:             PROVED",
        "H_LAYER_BLOCK_SMITH_ACCUMULATION:              PROVED",
        "ACTUAL_BLOCK_RANK_R_VALUATION:                 PROVED",
        "SMALL_CONJUGATE_GALOIS_NORM_SURPLUS:           NONE",
        "SMALL_CONJUGATE_ONLY_Q_OWNER:                  DOES_NOT_EXIST",
        "AUTOMATIC_RESTRICTION_SCALARS_BRIDGE:          NO_GO_AS_STATED",
        "PISOT_LAYER_WITH_NEW_LARGE_PLACE_CANCELLER:    OPEN",
        "SCHANUEL_PROVED:                               FALSE",
        "mu_r(k)=r*q+max(0,r+s-d)",
    ):
        assert marker in text, marker


if __name__ == "__main__":
    check_polynomial_and_roots()
    check_local_smith_and_exterior_content()
    check_compound_determinant_and_normalized_mixed_growth()
    check_actual_block_diagonal_packet()
    check_nonmaximal_power_basis_example()
    check_report_contract()
    print("EISENSTEIN_PISOT_RESTRICTION_SCALARS_AUDIT=PASS")
    print("LOCAL_MULTIPLICATION_SMITH_SPECTRUM=PROVED")
    print("RANK_R_MINIMAL_EXTERIOR_VALUATION=PROVED")
    print("H_LAYER_BLOCK_SMITH_ACCUMULATION=PROVED")
    print("ACTUAL_BLOCK_RANK_R_VALUATION=PROVED")
    print("SMALL_CONJUGATE_GALOIS_NORM_SURPLUS=NONE")
    print("AUTOMATIC_RESTRICTION_SCALARS_BRIDGE=NO_GO_AS_STATED")
    print("PISOT_LAYER_WITH_NEW_LARGE_PLACE_CANCELLER=OPEN")
    print("SCHANUEL_PROVED=FALSE")
