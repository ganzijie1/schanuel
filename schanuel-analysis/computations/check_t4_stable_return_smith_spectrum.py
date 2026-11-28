"""Exact small-parameter audit for the stable period-return Smith spectrum.

The proof in the accompanying audit is uniform.  This checker only verifies
its integral identities on bounded matrices; in particular it never infers a
largest Smith factor from the determinant alone.
"""

from fractions import Fraction
from functools import reduce
from math import comb, gcd, lcm

from check_t4_growing_level_top_smith_rankone import (
    origin_matrix,
    read_on_kernel,
    saturated_kernel_rows,
    smith_factors,
    specialization_rows,
)


def truncated_log(T: int) -> list[Fraction]:
    return [Fraction(0)] + [Fraction((-1) ** (r + 1), r) for r in range(1, T)]


def truncated_product(left: list[Fraction], right: list[Fraction], T: int) -> list[Fraction]:
    result = [Fraction(0)] * T
    for i, x in enumerate(left):
        for j, y in enumerate(right):
            if i + j < T:
                result[i + j] += x * y
    return result


def log_powers(A: int, T: int) -> list[list[Fraction]]:
    ell = truncated_log(T)
    power = [Fraction(1)] + [Fraction(0)] * (T - 1)
    result = []
    for _ in range(A + 1):
        result.append(power)
        power = truncated_product(power, ell, T)
    return result


def translate_w_to_x(vector: list[int], A: int, B: int, T: int) -> list[list[int]]:
    """Return p_i(1+X) modulo X^T for P=sum Z^i p_i(W)."""
    result = [[0] * T for _ in range(A + 1)]
    for i in range(A + 1):
        for r in range(T):
            result[i][r] = sum(
                vector[j * (A + 1) + i] * comb(j, r) for j in range(r, B + 1)
            )
    return result


def logarithmic_origin_residue(vector: list[int], A: int, B: int, T: int) -> list[Fraction]:
    translated = translate_w_to_x(vector, A, B, T)
    powers = log_powers(A, T)
    result = [Fraction(0)] * T
    for i in range(A + 1):
        term = truncated_product(powers[i], [Fraction(x) for x in translated[i]], T)
        result = [x + y for x, y in zip(result, term)]
    return result


def evaluate_fraction_polynomial(coefficients: list[Fraction], value: int) -> Fraction:
    return sum(coefficient * value**degree for degree, coefficient in enumerate(coefficients))


def truncated_log_covector(A: int, T: int, c: int) -> tuple[list[int], int, int]:
    """Primitive cleared-log row, its certified modulus, and denominator loss."""
    d = c - 1
    denominator = 1
    for r in range(1, T):
        denominator = lcm(denominator, r)
    multiplier = denominator**A
    powers = log_powers(A, T)
    raw = [int(multiplier * evaluate_fraction_polynomial(power, d)) for power in powers]
    assert all(multiplier * evaluate_fraction_polynomial(power, d) == value for power, value in zip(powers, raw))
    common = reduce(gcd, (abs(value) for value in raw))
    primitive = [value // common for value in raw]
    loss = gcd(abs(d) ** T, common)
    modulus = abs(d) ** T // loss
    return primitive, modulus, loss


def check_logarithmic_kernel_description() -> None:
    # z -> exp(z)-1 has an invertible linear term, and truncated log is its
    # inverse.  Thus the first T origin jets vanish iff this X-residue is zero.
    for A, B, T in ((1, 4, 4), (2, 5, 5), (3, 6, 6)):
        kernel = saturated_kernel_rows(origin_matrix(A, B, T))
        for vector in kernel:
            assert logarithmic_origin_residue(vector, A, B, T) == [0] * T


def check_stable_smith_spectra_and_index() -> None:
    expected = {
        (3, 1, 8): [4, 64],
        (3, 2, 9): [2, 4, 64],
        (3, 3, 10): [2, 2, 2, 128],
        (4, 3, 10): [3, 3, 3, 2187],
        (7, 3, 10): [6, 6, 6, 279936],
    }
    for (c, A, T), target in expected.items():
        for B in (T, T + 1):
            kernel = saturated_kernel_rows(origin_matrix(A, B, T))
            image = read_on_kernel(specialization_rows(A, B, c), kernel)
            factors = smith_factors(image)
            assert factors == target
            assert reduce(lambda x, y: x * y, factors, 1) == abs(c - 1) ** T


def check_cleared_log_conormal_bound() -> None:
    for c, A, T in ((3, 1, 10), (3, 3, 10), (3, 4, 12), (4, 3, 10), (7, 3, 10)):
        B = T
        kernel = saturated_kernel_rows(origin_matrix(A, B, T))
        image = read_on_kernel(specialization_rows(A, B, c), kernel)
        factors = smith_factors(image)
        primitive, modulus, loss = truncated_log_covector(A, T, c)
        values = [
            sum(primitive[i] * image[i][j] for i in range(A + 1))
            for j in range(len(image[0]))
        ]
        content = reduce(gcd, (abs(value) for value in values))
        assert all(value % modulus == 0 for value in values)
        assert content % modulus == 0
        assert factors[-1] >= modulus
        assert abs(c - 1) ** T // factors[-1] <= loss

        denominator = 1
        for r in range(1, T):
            denominator = lcm(denominator, r)
        assert loss <= gcd(abs(c - 1) ** T, denominator**A)

        if c == 3:
            # v_2(lcm(1,...,T-1))=floor(log_2(T-1)).
            exponent = (T - 1).bit_length() - 1
            assert loss <= 2 ** (A * exponent)
            assert factors[-1] >= 2 ** max(0, T - A * exponent)


def check_active_nstable_full_rank_and_conormal() -> None:
    # These samples have B<T but satisfy T<=B(A+1), the active-rank
    # hypothesis.  The logarithmic character remains valid without Smith
    # stabilization.
    for A, B, T, c in ((2, 2, 6, 3), (3, 2, 7, 3), (3, 3, 10, 4)):
        assert B < T <= B * (A + 1)
        kernel = saturated_kernel_rows(origin_matrix(A, B, T))
        image = read_on_kernel(specialization_rows(A, B, c), kernel)
        factors = smith_factors(image)
        assert len(factors) == A + 1
        primitive, modulus, _loss = truncated_log_covector(A, T, c)
        values = [
            sum(primitive[i] * image[i][j] for i in range(A + 1))
            for j in range(len(image[0]))
        ]
        assert all(value % modulus == 0 for value in values)
        assert factors[-1] >= modulus


def check_determinant_is_not_the_top_factor() -> None:
    A, B, T, c = 3, 10, 10, 3
    kernel = saturated_kernel_rows(origin_matrix(A, B, T))
    image = read_on_kernel(specialization_rows(A, B, c), kernel)
    factors = smith_factors(image)
    assert factors == [2, 2, 2, 128]
    assert reduce(lambda x, y: x * y, factors, 1) == 2**10
    assert factors[-1] == 2**7 != 2**10


def main() -> None:
    check_logarithmic_kernel_description()
    check_stable_smith_spectra_and_index()
    check_cleared_log_conormal_bound()
    check_active_nstable_full_rank_and_conormal()
    check_determinant_is_not_the_top_factor()
    print("T4_STABLE_RETURN_SMITH_SPECTRUM=PASS")
    print("B_GE_T_FULL_INDEX_EQUALS_ABS_C_MINUS_ONE_POW_T=PASS")
    print("TRUNCATED_LOG_CONORMAL_DIVISIBILITY=PASS")
    print("TOP_SMITH_LOWER_BOUND_WITH_LCM_LOSS=PASS")
    print("B_LT_T_ACTIVE_RANK_CONORMAL_SAMPLES=PASS")
    print("FULL_INDEX_EQUALS_TOP_SMITH=FALSE")
    print("QUOTIENT_CONORMAL_SUBCRITICALITY=CURRENTLY_OPEN")
    print("SCHANUEL_PROVED=FALSE")


if __name__ == "__main__":
    main()
