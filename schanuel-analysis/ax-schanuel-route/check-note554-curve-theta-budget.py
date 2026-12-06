"""Exact rational checks for Note 554, Section 4."""

from fractions import Fraction


def threshold(s: Fraction) -> Fraction:
    """Threshold rho for theta=s^2."""
    return (1 - s) / (1 + s)


def construct(rho: Fraction) -> tuple[Fraction, Fraction]:
    """Construct theta=s^2 and A satisfying the strict endpoint ledger."""
    assert 0 < rho < 1
    s = 1 - rho / 2
    margin = rho - threshold(s)
    assert margin > 0
    epsilon = margin * (1 - s * s) / 4
    A = s - epsilon
    theta = s * s
    assert 0 < theta < A < 1
    assert A * A < theta
    assert 2 * (A - theta) + rho * (1 - theta) > 1 - theta
    return theta, A


for rho in map(Fraction, ("1/100", "1/20", "1/5", "1/2", "9/10")):
    theta, A = construct(rho)
    print(f"rho={rho}: theta={theta}, A={A}")

# At rho=0, A^2<theta implies A<sqrt(theta), and hence
# 1+theta-2A > (1-sqrt(theta))^2 > 0. Rational square cases certify the
# strict algebraic identity without floating-point approximation.
for s in map(Fraction, ("1/3", "1/2", "3/4", "9/10", "99/100")):
    theta = s * s
    assert (1 - theta) - 2 * (s - theta) == (1 - s) ** 2 > 0

print("note 554 endpoint budget checks passed")
