#!/usr/bin/env python3
"""Legacy surrogate bounds for Note 1944's R-endpoint tail.

Correction (Note 1951): this R law belongs to a_n, while the derivative
PF representation uses q_n=a_n/binom(M,n) and therefore an additional
Beta-prime endpoint factor.  The I^+/I^- quantities here are not exact
sectors of the target Andreief determinant.  This script is retained
only to reproduce the earlier surrogate calculation.
"""

import argparse

import mpmath as mp


def tail_upper(scale, exponent, wall_power):
    """Upper bound for E[R^k (R-1)^P; R>1]."""
    a_parameter = 66 * scale + 1
    pareto = 118 * scale
    k = exponent
    p = wall_power
    return (
        pareto
        / mp.gamma(a_parameter)
        * (
            mp.gammainc(a_parameter - k - p, 0, 1)
            / (pareto - k - p)
            + mp.beta(p + 1, pareto - k - p)
            * mp.gammainc(a_parameter - pareto, 1, mp.inf)
        )
    )


def main_lower(scale, exponent, wall_power):
    """Lower bound from T=1/X >=2 and 1<=Y<=T/2."""
    a_parameter = 66 * scale + 1
    pareto = 118 * scale
    k = exponent
    p = wall_power
    return (
        mp.mpf(2) ** (-p)
        / mp.gamma(a_parameter)
        * (
            mp.gammainc(a_parameter - k, 2, mp.inf)
            - mp.mpf(2) ** pareto
            * mp.gammainc(
                a_parameter - k - pareto, 2, mp.inf
            )
        )
    )


def audit(scale):
    worst = (mp.ninf, None)
    for order in range(1, 4 * scale + 1):
        for shift in range(10 * scale - 2 * order + 1):
            wall_power = 59 * scale + 1 - shift - 2 * order
            for exponent in range(shift + 2 * order - 1):
                upper = tail_upper(scale, exponent, wall_power)
                lower = main_lower(scale, exponent, wall_power)
                log_ratio = mp.log10(upper / lower)
                if log_ratio > worst[0]:
                    worst = (
                        log_ratio,
                        (order, shift, exponent, wall_power),
                    )
    # The worst case is the top exponent at order one.
    assert worst[1] == (
        1, 10 * scale - 2, 10 * scale - 2, 49 * scale + 1
    )
    assert worst[0] < -60 * scale
    return {
        "scale": scale,
        "worst_log10_upper_ratio": mp.nstr(worst[0], 18),
        "at_(m,r,k,P)": worst[1],
    }


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--max-scale", type=int, default=4)
    parser.add_argument("--precision", type=int, default=100)
    args = parser.parse_args()
    mp.mp.dps = args.precision
    for scale in range(1, args.max_scale + 1):
        print(audit(scale))
    print("Note 1944 legacy surrogate tail calculation: PASS (not target)")


if __name__ == "__main__":
    main()
