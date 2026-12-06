#!/usr/bin/env python3
"""Check that the extended-Bloch flattening correction is -log2*log3."""

import sympy as sp

a, b, tau = sp.symbols("a b tau")  # log 2, log 3, pi*i

# (log z, log(1-z)) for the real flattening.  At z=-1/2 the principal
# logarithm is -a+tau; subtracting one branch tau gives -a.
real_logs = {
    "1/3": (-b, a-b),
    "2/3": (a-b, -b),
    "-1/2": (-a, b-a),
    "1/2": (-a, -a),
}
principal_logs = dict(real_logs)
principal_logs["-1/2"] = (-a+tau, b-a)
weights = {"1/3": 1, "2/3": -1, "-1/2": 2, "1/2": -2}


def correction(logs):
    return sp.expand(sum(sp.Rational(weights[sheet], 2)*left*right
                         for sheet, (left, right) in logs.items()))


assert correction(real_logs) == -a*b
assert sp.expand(correction(principal_logs)-(-a*b+tau*(b-a))) == 0

print("note2329 real flattening correction equals -log(2)log(3)")
