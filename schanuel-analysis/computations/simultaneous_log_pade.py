"""Exact audit of Hata's simultaneous approximants to log(2) and log(3).

The construction uses

    phi(t) = t (t - 1/2) (t - 1/3)

and the common integrand 6^(3n) phi(t)^(2n) / (t - 1)^(3n).
The displayed example in the paper is internally inconsistent: it identifies
the path 1/3 -> 1/4 with log(3/4), although that path gives log(9/8).
Independently of the intended correction, the same kernel has a natural
root-endpoint variant with paths 0 -> 1/2 and 0 -> 1/3.  They approximate
-log(2) and log(2/3), which already span log(2), log(3), retain the common
residue, and have substantially cheaper denominators.  The root-endpoint
variant and both readings of the printed example are computed below.
"""

from __future__ import annotations

import argparse
import math
from fractions import Fraction

import sympy as sp


P = (2, 9, 13, 6)  # 6 phi(1 + u)

# A guessed order-three recurrence, exactly verified on all generated terms.
# Each inner tuple lists the coefficients of p_j(n) in ascending powers of n
# in sum_{j=0}^3 p_j(n) s_{n+j} = 0.
RECURRENCE = (
    (-7880261760, -46605340704, -112283682000, -146388444240,
     -114202133520, -55001693136, -16056391200, -2607998400, -181008000),
    (-2015651433600, -10029961425600, -21247168239504, -25098451770816,
     -18122710349484, -8205563759976, -2278484534700, -355190378400,
     -23825178000),
    (-62758852119600, -302413747575800, -618573124219304, -704547717524188,
     -490332850503856, -214054942736472, -57356030804400, -8638424385300,
     -560638341000),
    (14837827200, 70926292080, 143617129536, 161541745488, 110712347964,
     47438179497, 12428459775, 1822190175, 114544125),
)


def convolve(left: list[int], right: tuple[int, ...]) -> list[int]:
    result = [0] * (len(left) + len(right) - 1)
    for i, a in enumerate(left):
        for j, b in enumerate(right):
            result[i + j] += a * b
    return result


def rational_part(
    coefficients: list[int], pole_order: int, lower: Fraction, upper: Fraction
) -> Fraction:
    """Return the non-logarithmic part of the termwise integral."""
    result = Fraction(0)
    for degree, coefficient in enumerate(coefficients):
        exponent = degree - pole_order + 1
        if exponent:
            result += Fraction(coefficient, exponent) * (
                upper**exponent - lower**exponent
            )
    return result


def approximants(limit: int):
    """Yield the common coefficient and rational parts before Hata's D_n."""
    p_squared = tuple(convolve(list(P), P))
    power = [1]
    scale = 1
    for n in range(1, limit + 1):
        power = convolve(power, p_squared)
        scale *= 6
        coefficients = [scale * value for value in power]
        pole_order = 3 * n
        a_n = coefficients[pole_order - 1]

        # Integral = a_n log(upper/lower) - b_n.
        b_half = -rational_part(
            coefficients, pole_order, Fraction(-1), Fraction(-1, 2)
        )
        b_third = -rational_part(
            coefficients, pole_order, Fraction(-1), Fraction(-2, 3)
        )
        b_quarter = -rational_part(
            coefficients, pole_order, Fraction(-1), Fraction(-3, 4)
        )
        b_print = -rational_part(
            coefficients, pole_order, Fraction(-2, 3), Fraction(-3, 4)
        )
        yield n, a_n, b_half, b_third, b_quarter, b_print


def critical_values() -> None:
    u = sp.symbols("u")
    polynomial = 6 * u**3 + 13 * u**2 + 9 * u + 2
    phase = 6 * polynomial**2 / u**3
    critical = sp.factor(sp.diff(phase, u) * u**4 / (6 * polynomial))
    roots = sp.nroots(critical, n=40, maxsteps=200)
    positive = next(root for root in roots if abs(sp.im(root)) < sp.Float("1e-30") and sp.re(root) > 0)
    lambda_a = abs(complex(sp.N(phase.subs(u, positive), 30)))

    negative_roots = [
        float(sp.re(root))
        for root in roots
        if abs(sp.im(root)) < sp.Float("1e-30") and -1 < sp.re(root) < Fraction(-2, 3)
    ]
    candidates = [-1.0, -2.0 / 3.0, -3.0 / 4.0] + negative_roots

    def phase_abs(value: float) -> float:
        return abs(float(sp.N(phase.subs(u, value), 30)))

    lambda_half = max(phase_abs(x) for x in candidates if -1 <= x <= -1 / 2)
    lambda_third = max(phase_abs(x) for x in candidates if -1 <= x <= -2 / 3)
    lambda_quarter = max(phase_abs(x) for x in candidates if -1 <= x <= -3 / 4)
    lambda_print = max(
        phase_abs(x) for x in candidates if -3 / 4 <= x <= -2 / 3
    )
    print(f"critical polynomial: {critical}")
    print(f"lambda_A       = {lambda_a:.15g}")
    print(f"lambda_Ehalf   = {lambda_half:.15g}")
    print(f"lambda_Ethird  = {lambda_third:.15g}")
    print(f"lambda_Equarter= {lambda_quarter:.15g}")
    print(f"lambda_Eprint  = {lambda_print:.15g}")
    canonical_error = max(lambda_half, lambda_third)
    print(f"A/E canonical  = {lambda_a / canonical_error:.15g}")
    print(f"log(A/E)       = {math.log(lambda_a / canonical_error):.15g}")


def denominator_table(limit: int, every: int) -> None:
    lcm_half = 1
    lcm_third = 1
    lcm_quarter = 1
    lcm_h2 = 1
    lcm_h3 = 1
    lcm_print = 1
    previous_a = None
    print("n  a[n]/a[n-1]  log_lcm(h2,h3)/n  log_lcm(print)/n")
    for n, a_n, b_half, b_third, b_quarter, b_print in approximants(limit):
        # b_half ~ -a log(2), b_third ~ a(log(2)-log(3)).
        h2 = -b_half
        h3 = -(b_half + b_third)
        lcm_half = math.lcm(lcm_half, b_half.denominator)
        lcm_third = math.lcm(lcm_third, b_third.denominator)
        lcm_quarter = math.lcm(lcm_quarter, b_quarter.denominator)
        lcm_h2 = math.lcm(lcm_h2, h2.denominator)
        lcm_h3 = math.lcm(lcm_h3, h3.denominator)
        lcm_print = math.lcm(lcm_print, b_print.denominator)
        if n == 1 or n == limit or n % every == 0:
            ratio = float(a_n / previous_a) if previous_a else float("nan")
            joint = math.lcm(lcm_h2, lcm_h3)
            print(
                f"{n:3d} {ratio:14.8f} {math.log(joint) / n:18.12f} "
                f"{math.log(lcm_print) / n:18.12f}"
            )
        previous_a = a_n
    print(f"individual types at N={limit}: ")
    print(f"  b_half:    {math.log(lcm_half) / limit:.12f}")
    print(f"  b_third:   {math.log(lcm_third) / limit:.12f}")
    print(f"  b_quarter: {math.log(lcm_quarter) / limit:.12f}")
    print(f"  h_2: {math.log(lcm_h2) / limit:.12f}")
    print(f"  h_3: {math.log(lcm_h3) / limit:.12f}")


def verify_recurrence(limit: int) -> None:
    rows = list(approximants(limit))
    # Common sequences: a_n, b_half,n, b_third,n.
    for column, name in ((1, "a"), (2, "b_half"), (3, "b_third")):
        for offset in range(len(rows) - 3):
            n = offset + 1
            total = 0
            for shift, polynomial in enumerate(RECURRENCE):
                value = sum(coefficient * n**degree for degree, coefficient in enumerate(polynomial))
                total += value * rows[offset + shift][column]
            if total:
                raise AssertionError(f"recurrence failure for {name} at n={n}")
    print(f"common recurrence: exactly verified through n={limit - 3}")
    print("characteristic polynomial: 81*r^3 - 396456*r^2 - 16848*r - 128")


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--limit", type=int, default=80)
    parser.add_argument("--every", type=int, default=10)
    args = parser.parse_args()
    critical_values()
    denominator_table(args.limit, args.every)
    verify_recurrence(args.limit)


if __name__ == "__main__":
    main()
