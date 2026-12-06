#!/usr/bin/env python3
"""Exact linearization of the exceptional adjacent Thiele remainder."""
import sympy as s


e, t, q = s.symbols("epsilon t q")
u, v, G = s.symbols("u v G", nonzero=True)
f1t, f1q, f1q1 = s.symbols("f1t f1q f1q1")
g1t, g1q, g1q1 = s.symbols("g1t g1q g1q1")


def ratio(F, f1, g1):
    return (F + e*f1)/(G + e*g1)


F_t = u*t + v
F_q = u*q + v
F_q1 = u*(q + 1) + v
R_t = ratio(F_t, f1t, g1t)
R_q = ratio(F_q, f1q, g1q)
R_q1 = ratio(F_q1, f1q1, g1q1)
remainder = R_t - R_q - (t-q)*(R_q1-R_q)

# The affine zero-order ratio is killed exactly.
assert s.simplify(remainder.subs(e, 0)) == 0

R1_t = (f1t*G-F_t*g1t)/G**2
R1_q = (f1q*G-F_q*g1q)/G**2
R1_q1 = (f1q1*G-F_q1*g1q1)/G**2
expected = R1_t-R1_q-(t-q)*(R1_q1-R1_q)
assert s.simplify(s.diff(remainder, e).subs(e, 0)-expected) == 0

# The first variation remains an adjacent interpolation remainder.
assert s.simplify(expected.subs(t, q).subs({f1t:f1q, g1t:g1q})) == 0
assert s.simplify(expected.subs(t, q+1).subs({f1t:f1q1, g1t:g1q1})) == 0

print("PASS: the exceptional Thiele coefficient is the first projective variation")
print("OPEN: identify its divided remainder with the explicit next affine residual")

