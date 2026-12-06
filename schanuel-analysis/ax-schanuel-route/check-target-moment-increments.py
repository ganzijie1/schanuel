"""Diagnose the moment-increment inequality in Note 415."""

import mpmath as mp


mp.mp.dps = 80
TARGET_T = mp.mpf("0.02531991336")
MAX_D = 1001
MAX_R = 299


def phi(weight_exponent: int) -> mp.mpf:
    terms: list[tuple[mp.mpf, mp.mpf]] = []
    for d in range(1, MAX_D + 1, 2):
        log_weight = (
            weight_exponent * mp.log(d)
            + d * mp.log(TARGET_T)
            - mp.log1p(-(TARGET_T ** (2 * d)))
        )
        psi = d * (1 + TARGET_T ** (2 * d)) / (1 - TARGET_T ** (2 * d))
        terms.append((log_weight, psi))

    pivot = max(log_weight for log_weight, _ in terms)
    denominator = sum(mp.exp(log_weight - pivot) for log_weight, _ in terms)
    return sum(
        mp.exp(log_weight - pivot) * psi for log_weight, psi in terms
    ) / denominator


values = {r: phi(r) for r in range(1, MAX_R + 3, 2)}
increments = {r: values[r + 2] - values[r] for r in range(1, MAX_R + 1, 2)}

minimum, minimum_r = min((value, r) for r, value in increments.items())
assert minimum_r == 1

# Global discrete convexity is false even though the required baseline bound holds.
convexity_failures = [
    r
    for r in range(3, MAX_R, 2)
    if increments[r] <= increments[r - 2]
]
assert convexity_failures
assert convexity_failures[0] == 7

print(
    "moment increment baseline is minimal through r=299; "
    "global discrete convexity first fails at r=7"
)
print("baseline increment:", mp.nstr(increments[1], 20))
print("limiting-range increment:", mp.nstr(increments[MAX_R], 20))

