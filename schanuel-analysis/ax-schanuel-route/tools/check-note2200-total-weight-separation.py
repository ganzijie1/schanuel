#!/usr/bin/env python3
"""Finite complete weight separation for Note 2200."""

import itertools
import math


indices = [alpha for alpha in itertools.product(range(5), repeat=4)
           if 0 < sum(alpha) <= 4]
radii = (0.23, 0.37, 0.51, 0.68)
lambdas = (1.0, math.sqrt(2), math.sqrt(3), math.sqrt(5))
weights = {
    alpha: sum(2*alpha[i]*lambdas[i]*math.log(1/radii[i]) for i in range(4))
    for alpha in indices
}
ordered = sorted(indices, key=weights.get)
assert len(ordered) == len(indices)
assert min(weights[ordered[i + 1]] - weights[ordered[i]]
           for i in range(len(ordered) - 1)) > 1e-10

print("note2200 total weight separation checks passed")
