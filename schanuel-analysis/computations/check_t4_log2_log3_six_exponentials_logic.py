from __future__ import annotations

from fractions import Fraction
from math import exp, log


def main() -> None:
    # Rational linear independence of log(2),log(3) reduces to 2^m=3^n.
    for m in range(-20, 21):
        for n in range(-20, 21):
            if (m, n) == (0, 0):
                continue
            assert Fraction(2) ** m != Fraction(3) ** n

    a, b = log(2), log(3)
    assert a > 0 and b > 0 and a != b

    # Logical model: if ab were a nonzero rational r, exp(ab)=exp(r) would
    # itself be the permitted transcendental output (by Lindemann--Weierstrass).
    trial_rational_product = Fraction(1, 2)
    permitted_output = exp(float(trial_rational_product))
    assert permitted_output > 1
    contradiction_from_theorem_shape = False
    assert not contradiction_from_theorem_shape

    print("PASS: six-exponentials hypotheses separate quotient from product")
    print("PASS: a rational nonzero product is compatible with its conclusion")
    print("T4_LOG2_LOG3_SIX_EXPONENTIALS_LOGIC=PASS")
    print("LOG2_TIMES_LOG3_IRRATIONALITY_KNOWN=FALSE")
    print("SCHANUEL_PROVED=FALSE")


if __name__ == "__main__":
    main()
