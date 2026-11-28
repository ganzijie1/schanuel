"""Finite checks for the sublinear-bandwidth dual-potential witness."""

from math import floor, log, sqrt

from scipy.integrate import quad
from scipy.optimize import brentq


def witness(s: int, width: int):
    nrows = s * s // 2
    capacities = [min(s, s + width - j) for j in range(s)]
    roots = [0] * s
    for j in range(width + 1, s):
        roots[j] = capacities[j]
    remaining = nrows - 1 - sum(roots)
    assert 0 <= remaining <= sum(capacities[: width + 1])
    for j in range(width, -1, -1):
        take = min(capacities[j], remaining)
        roots[j] = take
        remaining -= take
    assert remaining == 0
    assert sum(roots) == nrows - 1
    sample_nodes = [j for j in range(s) if roots[j] < capacities[j]]
    assert sample_nodes and max(sample_nodes) <= width

    log_endpoint = sum(
        roots[i] * log(s - i) for i in range(s) if roots[i]
    )
    leading_ratios = []
    for j in sample_nodes:
        log_cofactor = sum(
            roots[i] * log(abs(j - i))
            for i in range(s)
            if i != j and roots[i]
        )
        leading_ratios.append(log_endpoint - log_cofactor)
    return min(leading_ratios) / (s * s), len(sample_nodes)


print("s width min_leading_log_ratio/s^2 sample_nodes")
last = 0.0
for s in (40, 80, 160, 320, 640):
    width = floor(sqrt(s))
    ratio, count = witness(s, width)
    print(s, width, f"{ratio:.9f}", count)
    assert ratio > last
    last = ratio
assert last > 0.33

for s in range(8, 100):
    for width in (0, 1, floor(log(s)), floor(sqrt(s))):
        if width < s // 2:
            witness(s, width)

print("SUBLINEAR_BANDWIDTH_POTENTIAL_CHECK: PASS")
print("LIMITING_RATE: 1/2")


def prefix_rate(alpha: float) -> float:
    deficit = alpha - alpha * alpha / 2
    first = quad(lambda x: log((1 - x) / x), deficit, alpha)[0]
    second = quad(
        lambda x: (1 + alpha - x) * log((1 - x) / x), alpha, 1
    )[0]
    return first + second


alpha0 = brentq(prefix_rate, 0.18, 0.19, xtol=1e-14)
assert abs(alpha0 - 0.1816750187867858) < 1e-12
assert prefix_rate(0.18) > 0 > prefix_rate(0.19)
print(f"PREFIX_LINEAR_BAND_CRITICAL_ALPHA: {alpha0:.15f}")
