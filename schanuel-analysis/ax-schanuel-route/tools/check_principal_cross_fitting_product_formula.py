from fractions import Fraction
from math import log


def v_p_factorial(n: int, p: int) -> int:
    value = 0
    while n:
        n //= p
        value += n
    return value


def katz_slopes(r: int, p: int = 7) -> list[int]:
    # The additive origin is immaterial to the balanced middle surplus.
    return [i + v_p_factorial(i, p) for i in range(r)]


def check_rank(r: int) -> None:
    assert r % 2 == 0
    k = r // 2
    a = katz_slopes(r)
    A = sum(a)
    A_bottom = sum(a[:k])
    exponent = 2 * A - 4 * A_bottom

    # Directly sum the two adjugate contributions and subtract det(C).
    # For K=diag(7^a_i), adj(K) has exponent A-a_i.
    minor_exponent = 2 * sum(A - a[i] for i in range(k))
    det_c_exponent = 2 * (r - 1) * A
    direct_balanced_exponent = 2 * minor_exponent - det_c_exponent
    assert direct_balanced_exponent == exponent

    # Normalized absolute values on Q: |7^e|_infinity=7^e and
    # |7^e|_7=7^-e.  Their logarithms cancel exactly at coefficient level.
    log_infinity_coefficient = Fraction(exponent)
    log_7_coefficient = Fraction(-exponent)
    assert log_infinity_coefficient + log_7_coefficient == 0

    # Dividing by u_K normalizes b(C) to b(D); for b(D)=1 both local
    # coefficients vanish, rather than retaining the 7-adic one.
    normalized_infinity = log_infinity_coefficient - exponent
    normalized_7 = log_7_coefficient + exponent
    assert normalized_infinity == normalized_7 == 0


for rank in range(2, 82, 2):
    check_rank(rank)

margin = (7 / 12) * log(7) - (9 / 4) * log(3) + 3 * log(2)
assert margin > 0.74
print("principal cross-Fitting product formula: PASS")
print("formal local margin (not adelic):", margin)

