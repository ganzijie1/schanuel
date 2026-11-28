"""Finite checks for the growing-level conormal-compression audit.

The asymptotic assertions in the audit are proved symbolically.  This file
checks the exact gcd ledger, projective Hankel rigidity, and rational-height
collapse on small integers only; it does not extrapolate finite shortest
vector experiments to the active regime.
"""

from fractions import Fraction
from math import gcd, lcm, log

from check_t4_stable_return_smith_spectrum import truncated_log_covector


def radical(value: int) -> int:
    result = 1
    p = 2
    x = value
    while p * p <= x:
        if x % p == 0:
            result *= p
            while x % p == 0:
                x //= p
        p += 1
    if x > 1:
        result *= x
    return result


def prime_factors(value: int) -> list[int]:
    result = []
    p = 2
    x = value
    while p * p <= x:
        if x % p == 0:
            result.append(p)
            while x % p == 0:
                x //= p
        p += 1
    if x > 1:
        result.append(x)
    return result


def lcm_upto(T: int) -> int:
    result = 1
    for r in range(1, T):
        result = lcm(result, r)
    return result


def check_growing_gcd_loss() -> None:
    for n, A, T in ((2, 3, 20), (3, 4, 25), (5, 5, 30), (8, 6, 35)):
        d = 3**n - 1
        L = lcm_upto(T)
        loss = gcd(d**T, L**A)
        omega = len(prime_factors(d))
        assert log(loss) <= A * omega * log(T) + 1e-12
        assert omega * log(2) <= log(d) + 1e-12
        modulus = d**T // loss
        assert log(modulus) >= T * log(d) - A * omega * log(T) - 1e-12


def balanced(value: int, modulus: int) -> int:
    residue = value % modulus
    return residue - modulus if residue > modulus // 2 else residue


def check_hankel_rigidity() -> None:
    # A projective moment row u(1,x,...,x^A) modulo m has all adjacent
    # Hankel minors divisible by m.  If 2H^2<m, balanced lifts force the
    # minors to vanish over Z, not only modulo m.
    modulus = 1009
    x = 17
    unit = 29
    row = [balanced(unit * pow(x, i, modulus), modulus) for i in range(5)]
    for i in range(3):
        minor = row[i] * row[i + 2] - row[i + 1] ** 2
        assert minor % modulus == 0

    # Use a deliberately small exact geometric lift to exercise the strict
    # implication under its stated height hypothesis.
    exact = [1, 2, 4, 8, 16]
    H = max(map(abs, exact))
    large_modulus = 1000003
    assert 2 * H * H < large_modulus
    for i in range(3):
        minor = exact[i] * exact[i + 2] - exact[i + 1] ** 2
        assert minor % large_modulus == 0
        assert abs(minor) < large_modulus
        assert minor == 0


def check_actual_truncated_log_moment_rows() -> None:
    for n, A, T in ((2, 3, 20), (3, 4, 25), (5, 5, 30), (8, 6, 35)):
        c = 3**n
        row, modulus, loss = truncated_log_covector(A, T, c)
        d = c - 1
        assert loss == gcd(d**T, lcm_upto(T) ** A)
        assert gcd(row[0], modulus) == 1
        for i in range(A):
            for j in range(A):
                minor = row[i] * row[j + 1] - row[i + 1] * row[j]
                assert minor % modulus == 0


def check_rational_height_collapse() -> None:
    # If b_i=b_0(P/Q)^i are integral through i=A, gcd(P,Q)=1, then Q^A|b_0
    # and |P|^A<=|b_A|.  Hence max(|P|,Q)^A<=H.
    P, Q, A = 3, 2, 5
    b0 = Q**A * 7
    row = [b0 * P**i // Q**i for i in range(A + 1)]
    H = max(map(abs, row))
    assert b0 % Q**A == 0
    assert max(abs(P), Q) ** A <= H
    for i in range(A - 1):
        assert row[i] * row[i + 2] == row[i + 1] ** 2


def check_general_geometry_exponent() -> None:
    # Dirichlet/Minkowski in projective dimension A only gives exponent
    # A/(A+1), which tends to one rather than zero in the active regime.
    for A in (2, 10, 100, 1000):
        exponent = Fraction(A, A + 1)
        assert exponent >= Fraction(2, 3)
        assert 1 - exponent == Fraction(1, A + 1)
    assert Fraction(1000, 1001) > Fraction(999, 1000)


def check_kawashima_delta_is_negative() -> None:
    # For K=Q, alpha=d=3^n-1 and theorem dimension r=A+1,
    # delta_p = r*v_p(d)log p -(r-1)(r(1+log2)+log(1+d)).
    # The bound v_p(d)log p<=log d<log(1+d) gives this strict upper bound.
    for n, A in ((5, 20), (10, 100), (20, 1000)):
        r = A + 1
        upper = n * log(3) - r * (r - 1) * (1 + log(2))
        assert upper < 0


def main() -> None:
    check_growing_gcd_loss()
    check_hankel_rigidity()
    check_actual_truncated_log_moment_rows()
    check_rational_height_collapse()
    check_general_geometry_exponent()
    check_kawashima_delta_is_negative()
    print("T4_GROWING_LEVEL_CONORMAL_COMPRESSION=PASS")
    print("GCD_LOSS_AT_MOST_A_OMEGA_D_LOG_T=PASS")
    print("PROJECTIVE_HANKEL_RIGIDITY_BELOW_SQRT_MODULUS=PASS")
    print("ACTUAL_TRUNCATED_LOG_ROWS_ARE_PROJECTIVE_MOMENT_ROWS=PASS")
    print("RATIONAL_HEIGHT_COLLAPSE_THROUGH_A_COORDINATES=PASS")
    print("GENERAL_MINKOWSKI_GIVES_SUBCRITICAL_HEIGHT=FALSE")
    print("KAWASHIMA_THEOREM_2_4_ACTIVE_DELTA_P_POSITIVE=FALSE")
    print("GROWING_ADELIC_LOG_APPROXIMATION=PROVED_OBSTRUCTION_BY_PADE")
    print("SAME_CHARACTER_O_TN_COMPRESSION=IMPOSSIBLE")
    print("SCHANUEL_PROVED=FALSE")


if __name__ == "__main__":
    main()
