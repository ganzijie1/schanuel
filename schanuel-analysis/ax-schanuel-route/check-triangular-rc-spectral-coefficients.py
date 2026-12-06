"""Numerically check the half-scale confluent spectral coefficients."""

from math import log


def coefficient(r: int, kappa: float) -> tuple[float, float]:
    n = (r + 1) * (r + 2) // 2
    capacity = r + 1
    multiplicities = []
    remaining = n
    while remaining:
        take = min(capacity, remaining)
        multiplicities.append(take)
        remaining -= take

    xs = [(j + 1) ** -3 for j in range(len(multiplicities))]
    log_vandermonde = 0.0
    for u in range(len(xs)):
        for v in range(u + 1, len(xs)):
            log_vandermonde += (
                multiplicities[u]
                * multiplicities[v]
                * log(abs(xs[u] - xs[v]))
            )

    k = kappa * n
    log_weight = sum(
        multiplicity * k * (-0.5 * log(j + 1))
        for j, multiplicity in enumerate(multiplicities)
    )
    scale = n * n * log(n)
    return -log_vandermonde / scale, -log_weight / scale


values = [coefficient(r, 2.0) for r in (80, 160, 320, 640)]
vandermonde, moving = values[-1]

# Finite-size convergence contains O(1/log n) terms, but the values approach
# the predicted 3/4 and kappa/4=1/2 from the expected sides.
assert 0.40 < vandermonde < 0.70
assert 0.30 < moving < 0.55
assert abs(values[-1][0] - 0.75) < abs(values[0][0] - 0.75)
assert abs(values[-1][1] - 0.50) < abs(values[0][1] - 0.50)
assert all(values[j][0] < values[j + 1][0] for j in range(len(values) - 1))
assert all(values[j][1] < values[j + 1][1] for j in range(len(values) - 1))

print("triangular confluent spectral coefficients approach 3/4 and kappa/4")
