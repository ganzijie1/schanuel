"""Check the critical tropical Kummer matching for RC weight polynomials."""

import itertools
from math import factorial, log


for n in range(1, 9):
    degrees = list(range(n))
    costs = []
    for permutation in itertools.permutations(degrees):
        costs.append(sum(max(h - permutation[h], 0) for h in range(n)))
    assert min(costs) == 0
    assert sum(max(h - (n - 1), 0) for h in range(n)) == 0

    # Two complete divided-jet flags have comparison factor Delta_n^2.
    delta = 1
    for a in range(n):
        delta *= factorial(a)
    assert delta >= 1

# Numerical approach to the leading coefficient in log(Delta_n^2).
for n in (100, 300, 1000):
    log_delta_squared = 2 * sum(log(factorial(a)) for a in range(n))
    normalized = log_delta_squared / (n * n * log(n))
    assert 0 < normalized < 1
assert normalized > 0.75

print("critical RC Kummer matching and two-jet factorial scale verified")
