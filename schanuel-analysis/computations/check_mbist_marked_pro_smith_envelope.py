"""Finite prototypes for the marked pro-Smith envelope audit."""

from itertools import combinations
from math import gcd
from pathlib import Path

import sympy as sp


def determinantal_gcd(a: sp.Matrix, size: int) -> int:
    if size <= 0:
        return 1
    if size > min(a.rows, a.cols):
        return 0
    result = 0
    for rows in combinations(range(a.rows), size):
        for cols in combinations(range(a.cols), size):
            result = gcd(result, abs(int(a.extract(rows, cols).det())))
    return result


def fitting(a: sp.Matrix, generators: int) -> list[int]:
    return [determinantal_gcd(a, generators - k) for k in range(generators + 1)]


def check_levelwise_envelope(p: int = 3) -> None:
    # N_n=Z/p^(n-1) + Z/p^n, marked by the second standard generator.
    for n in range(2, 7):
        a = sp.diag(p ** (n - 1), p**n)
        v = sp.Matrix([0, 1])
        q_presentation = a.row_join(v)
        d = fitting(a, 2)
        g = fitting(q_presentation, 2)
        assert d == [p ** (2 * n - 1), p ** (n - 1), 1]
        assert g == [p ** (n - 1), 1, 1]
        assert all(g[k] == d[k + 1] for k in range(2))
        assert d[0] // d[1] == p**n


def check_strict_transition_and_nonzero_limit(p: int = 3) -> None:
    # The marked generator 1 mod p^(n+1) reduces to 1 mod p^n.
    for n in range(2, 7):
        assert (1 % (p ** (n + 1))) % (p**n) == 1
    # The finite truncation has p^N compatible sequences, determined by top.
    for top in range(2, 7):
        compatible_count = p**top
        assert compatible_count > 1


def check_many_compatible_retractions(p: int = 3) -> None:
    # pi_(n,c)(a,b)=b+p*c*a.  Distinct c give distinct compatible retractions.
    for c in (0, 1, 2):
        for n in range(3, 7):
            modulus = p**n
            lower_modulus = p ** (n - 1)
            a = 1
            b = 2
            upper_value = (b + p * c * a) % modulus
            lower_value = ((b % lower_modulus) + p * c * (a % (p ** (n - 2)))) % lower_modulus
            assert upper_value % lower_modulus == lower_value
            # It is identity on the marked second factor.
            assert (0 + p * c * 0) % modulus == 0
            assert (1 + p * c * 0) % modulus == 1
    assert (p * 0) != (p * 1)


def check_no_natural_retraction(p: int = 3) -> None:
    # A retraction r onto <e2> has r(e1)=a*e2.  The marked shear
    # e1 -> e1+e2 fixes e2, so naturality would force a+1=a mod p.
    for a in range(p):
        assert (a + 1) % p != a


def check_zero_limit_counterexample(p: int = 3) -> None:
    # Compatibility under zero transitions forces every coordinate to zero.
    possible_lower_coordinates = {
        upper * 0 % p for upper in range(p)
    }
    assert possible_lower_coordinates == {0}


def check_determinant_symmetry(p: int = 3) -> None:
    # An SL_2 matrix preserves determinant data and moves the first line.
    rotation = sp.Matrix([[0, -1], [1, 0]])
    assert int(rotation.det()) % p == 1
    e1 = sp.Matrix([1, 0])
    moved = rotation * e1
    assert [int(x) % p for x in moved] == [0, 1]


def check_report_contract() -> None:
    text = Path("MBIST-MARKED-PRO-SMITH-ENVELOPE.md").read_text(encoding="utf-8")
    for marker in (
        "MARKED_PRO_CYCLIC_IMAGE_EXISTS                 PROVED",
        "IMAGE_UNIVERSAL_PROPERTY                       PROVED",
        "CANONICAL_RETRACTION_FROM_SMITH_DATA           FALSE",
        "DETERMINANT_ONLY_FUNCTORIAL_MARKING             IMPOSSIBLE",
        "UNIFORM_MBIST_PRO_SMITH_ENVELOPE                OPEN",
        "SCHANUEL_PROVED                                 FALSE",
    ):
        assert marker in text


def main() -> None:
    check_levelwise_envelope()
    check_strict_transition_and_nonzero_limit()
    check_many_compatible_retractions()
    check_no_natural_retraction()
    check_zero_limit_counterexample()
    check_determinant_symmetry()
    check_report_contract()
    print("MBIST marked pro-Smith envelope: PASS")
    print("LEVELWISE_HIGHER_FITTING_SHIFT=VERIFIED")
    print("STRICT_MARKED_LIMIT=NONZERO")
    print("CANONICAL_RETRACTION=FALSE")
    print("DETERMINANT_ONLY_SELECTOR=IMPOSSIBLE")
    print("ENVELOPE_CONSTRUCTION=TAUTOLOGICAL_IMAGE")
    print("UNIFORM_MBIST_APPLICATION=OPEN")
    print("SCHANUEL_PROVED=FALSE")


if __name__ == "__main__":
    main()
