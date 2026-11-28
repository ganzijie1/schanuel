"""Exact checks for the special-congruence Toeplitz common-factor audit."""

from __future__ import annotations

from math import factorial
from pathlib import Path

import sympy as sp


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "T4-SPECIAL-CONGRUENCE-BREAKER-TOEPLITZ-NOGO-AUDIT.md"


def jet_matrix(m: int, blocks: int, t: int) -> sp.Matrix:
    return sp.Matrix(
        [
            [
                0 if h < i else factorial(h) // factorial(h - i) * b ** (h - i)
                for b in range(blocks)
                for i in range(m)
            ]
            for h in range(t)
        ]
    )


def delta_matrix(m: int, blocks: int) -> sp.Matrix:
    result = sp.zeros(m * blocks, m * blocks)
    for b in range(blocks):
        for i in range(m):
            if i:
                result[b * m + i - 1, b * m + i] += i
            result[b * m + i, b * m + i] += b
    return result


def multiplier_matrix(r: int, source_m: int, source_blocks: int) -> sp.Matrix:
    target_m = source_m + r - 1
    target_blocks = source_blocks + 1
    result = sp.zeros(target_m * target_blocks, source_m * source_blocks)
    for b in range(source_blocks):
        for i in range(source_m):
            column = b * source_m + i
            result[(b + 1) * target_m + i, column] += 1
            for j in range(r):
                result[b * target_m + i + j, column] -= sp.Rational(1, factorial(j))
    return result


def breaker_matrix(r: int, target_m: int, target_blocks: int) -> sp.Matrix:
    source_m = target_m - r + 1
    source_blocks = target_blocks - 1
    return multiplier_matrix(r, source_m, source_blocks) * delta_matrix(source_m, source_blocks) ** r


def shifted(vector: sp.Matrix, m: int, local_blocks: int, global_blocks: int, shift: int) -> sp.Matrix:
    result = sp.zeros(m * global_blocks, 1)
    for b in range(local_blocks):
        for i in range(m):
            result[(b + shift) * m + i] = vector[b * m + i]
    return result


def all_shifts(vectors: list[sp.Matrix], m: int, local_blocks: int, global_blocks: int) -> sp.Matrix:
    columns = []
    for shift in range(global_blocks - local_blocks + 1):
        columns.extend(shifted(v, m, local_blocks, global_blocks, shift) for v in vectors)
    return sp.Matrix.hstack(*columns) if columns else sp.zeros(m * global_blocks, 0)


def require_markers() -> None:
    text = REPORT.read_text(encoding="utf-8")
    markers = (
        "SPECIAL_CONGRUENCE_CAN_MAKE_INDIVIDUAL_OUTPUTS_INTEGRAL: POSSIBLE",
        "ONE_BREAKER_OUTPUTS_SHARE_M_R_FACTOR:                PROVED",
        "SPECTRAL_TRANSLATION_REMOVES_COMMON_FACTOR:          FALSE",
        "TRUNCATED_M_R_IDEAL_DIMENSION:                       (m-r+1)B",
        "ONE_BREAKER_TOEPLITZ_RANK_DEFICIT:                   (r-1)B+m-T",
        "ACTIVE_ONE_BREAKER_SPECIAL_PACKET_FULL_RANK:         FALSE",
        "FACTORIAL_CONTENT_REPAIRS_RATIONAL_SPAN:             FALSE",
        "MULTIBREAKER_FINITE_BEZOUT_CERTIFICATE:              SUFFICIENT",
        "REFLECTED_PAIR_QUOTIENT_LENGTH:                      2r-2",
        "ADJACENT_TAYLOR_PAIR_QUOTIENT_LENGTH:                r",
        "ACTIVE_TWO_BREAKER_MULTIPLIER_DIMENSION_SCREEN:       PASSES",
        "ACTIVE_MULTIBREAKER_CERTIFICATE:                     OPEN",
        "SCHANUEL_PROVED:                                     FALSE",
    )
    for marker in markers:
        assert marker in text, marker


def polynomial_from_vector(vector: sp.Matrix, m: int, blocks: int, z: sp.Symbol, x: sp.Symbol) -> sp.Expr:
    return sp.expand(
        sum(vector[b * m + i] * z**i * x**b for b in range(blocks) for i in range(m))
    )


def check_common_factor_and_dimensions() -> None:
    z, x = sp.symbols("z x")
    for r, m, local_blocks, t, global_blocks in ((2, 5, 4, 7, 7), (3, 7, 4, 9, 7)):
        source_m = m - r + 1
        source_blocks = local_blocks - 1
        source_j = jet_matrix(source_m, source_blocks, t)
        target_j = jet_matrix(m, local_blocks, t)
        breaker = breaker_matrix(r, m, local_blocks)
        multiplier = x - sum(z**j / factorial(j) for j in range(r))

        outputs = []
        for source in source_j.nullspace():
            output = breaker * source
            assert target_j * output == sp.zeros(t, 1)
            output_polynomial = polynomial_from_vector(output, m, local_blocks, z, x)
            quotient, remainder = sp.div(output_polynomial, multiplier, z, x)
            assert remainder == 0
            assert sp.expand(quotient * multiplier - output_polynomial) == 0
            outputs.append(output)

        toeplitz = all_shifts(outputs, m, local_blocks, global_blocks)
        global_j = jet_matrix(m, global_blocks, t)
        assert global_j * toeplitz == sp.zeros(t, toeplitz.cols)
        b = global_blocks - 1
        ideal_dimension = (m - r + 1) * b
        global_kernel_dimension = m * global_blocks - t
        asserted_deficit = (r - 1) * b + m - t
        assert global_kernel_dimension - ideal_dimension == asserted_deficit
        assert asserted_deficit > 0
        assert toeplitz.rank() <= ideal_dimension < global_kernel_dimension


def check_finite_certificate_positive_example() -> None:
    # For the ordinary T=1 evaluation kernel, the two local vectors X-1 and
    # X(X-1) in a width-three packet have all finite shifts spanning exactly.
    m, local_blocks, global_blocks, t = 1, 3, 6, 1
    vectors = [sp.Matrix([-1, 1, 0]), sp.Matrix([0, -1, 1])]
    toeplitz = all_shifts(vectors, m, local_blocks, global_blocks)
    jets = jet_matrix(m, global_blocks, t)
    assert jets * toeplitz == sp.zeros(t, toeplitz.cols)
    assert toeplitz.rank() == m * global_blocks - t
    assert max((v.T * v)[0] for v in vectors) == 2


def check_natural_two_multiplier_quotients() -> None:
    z, x = sp.symbols("z x")
    for r in range(2, 8):
        e = sum(z**j / factorial(j) for j in range(r))
        multiplier = x - e
        reflected = 1 - x * e.subs(z, -z)
        eliminant = sp.expand(1 - e * e.subs(z, -z))

        # The reflected pair is (X-E, 1-E E(-Z)), and its quotient length
        # is the degree of the univariate eliminant.
        assert sp.expand(reflected + e.subs(z, -z) * multiplier - eliminant) == 0
        assert sp.Poly(eliminant, z).degree() == 2 * r - 2
        groebner = sp.groebner([multiplier, reflected], x, z, order="lex")
        for generator in (multiplier, reflected):
            assert groebner.reduce(generator)[1] == 0
        assert groebner.reduce(eliminant)[1] == 0

        # Consecutive Taylor multipliers generate (X-E, Z^r).
        e_next = e + z**r / factorial(r)
        next_multiplier = x - e_next
        assert sp.expand(next_multiplier - multiplier + z**r / factorial(r)) == 0
        adjacent = sp.groebner([multiplier, next_multiplier], x, z, order="lex")
        assert adjacent.reduce(z**r)[1] == 0
        assert adjacent.reduce(z ** (r - 1))[1] != 0


def check_active_exponents() -> None:
    r = sp.Rational(23, 20)
    b = sp.Rational(3, 5)
    m = sp.Rational(6, 5)
    t = sp.Rational(27, 20)
    deficit = r + b
    assert deficit == sp.Rational(7, 4)
    assert deficit > t > m


def main() -> None:
    require_markers()
    check_common_factor_and_dimensions()
    check_finite_certificate_positive_example()
    check_natural_two_multiplier_quotients()
    check_active_exponents()
    print("PASS: special congruence cannot remove the finite Toeplitz common-factor deficit")


if __name__ == "__main__":
    main()
