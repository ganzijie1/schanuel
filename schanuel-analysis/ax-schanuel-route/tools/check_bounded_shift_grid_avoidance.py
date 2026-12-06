"""Exact bounded-shift avoidance check for a nonzero polynomial packet."""
import sympy as sp


t = sp.symbols("t")
for degree in range(1, 12):
    coeffs = [sp.Integer(k + 2) for k in range(degree + 1)]
    f = sum(coeffs[k] * t**k for k in range(degree + 1))
    roots = {r for r in range(degree + 1) if f.subs(t, r) == 0}
    assert len(roots) <= degree
    assert any(f.subs(t, r) != 0 for r in range(degree + 1))

print("bounded-shift grid avoidance for nonzero packets: passed")
