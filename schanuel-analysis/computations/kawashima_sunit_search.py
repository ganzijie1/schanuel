"""Search the rational {2,3}-S-unit reparametrization of Kawashima's criterion.

For u=2^a*3^b in (0,1), put z=1-u.  Then Li_1(z)=-(a log 2+b
log 3).  Two exponent vectors of nonzero determinant would recover log 2 and
log 3.  This script tests the exact Archimedean height budget when the two z's
are put over their least common integer denominator beta.
"""

import argparse
from math import gcd, log


CONSTANT = 8 * log(2) + 3 * log(3) + 18


def candidates(exponent_bound: int):
    rows = []
    for a in range(-exponent_bound, exponent_bound + 1):
        for b in range(-exponent_bound, exponent_bound + 1):
            if a == 0 and b == 0 or a * log(2) + b * log(3) >= 0:
                continue
            numerator = 2 ** max(a, 0) * 3 ** max(b, 0)
            denominator = 2 ** max(-a, 0) * 3 ** max(-b, 0)
            difference = denominator - numerator
            # The exact budget contains thirteen or more copies of a large
            # scaled numerator.  This score retains all plausible candidates.
            score = 17 * log(difference) - log(denominator)
            rows.append((score, a, b, numerator, denominator, difference))
    return sorted(rows)


def integer_scaling_budget(first, second):
    _, a, b, _, denominator_1, difference_1 = first
    _, c, d, _, denominator_2, difference_2 = second
    beta = denominator_1 // gcd(denominator_1, denominator_2) * denominator_2
    alpha_1 = difference_1 * (beta // denominator_1)
    alpha_2 = difference_2 * (beta // denominator_2)
    if alpha_1 == alpha_2 or a * d - b * c == 0:
        return None
    maximum = max(alpha_1, alpha_2)
    value = (
        log(beta)
        - 9 * log(maximum)
        - 4 * log(alpha_1)
        - 4 * log(alpha_2)
        - CONSTANT
    )
    return value, (a, b), (c, d), beta, alpha_1, alpha_2


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--exponent-bound", type=int, default=100)
    parser.add_argument("--retain", type=int, default=1200)
    parser.add_argument("--show", type=int, default=20)
    args = parser.parse_args()

    all_candidates = candidates(args.exponent_bound)
    retained = all_candidates[: args.retain]
    retained.extend(row for row in all_candidates if row[5] <= 4)
    retained = list({(row[1], row[2]): row for row in retained}.values())

    best = []
    for index, first in enumerate(retained):
        for second in retained[index + 1 :]:
            result = integer_scaling_budget(first, second)
            if result is not None:
                best.append(result)
    best.sort(reverse=True, key=lambda row: row[0])

    print(
        f"tested {len(all_candidates)} S-units; "
        f"paired {len(retained)} retained candidates"
    )
    print(f"C(2,2)={CONSTANT:.12f}")
    for value, first, second, beta, alpha_1, alpha_2 in best[: args.show]:
        print(
            f"V={value:.9f} vectors={first},{second} "
            f"beta={beta} alpha=({alpha_1},{alpha_2})"
        )


if __name__ == "__main__":
    main()
