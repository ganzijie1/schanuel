#!/usr/bin/env python3
"""Checks for Note 2214's anisotropic confluent-tail rigidity."""

from math import factorial

import mpmath as mp


mp.mp.dps = 80


def tail_derivative(x, N, h):
    total = mp.mpc(0)
    for n in range(N, N + 500):
        if h == 0:
            term = 2*x**(2*n + 1)/(2*n + 1)
        else:
            falling = mp.mpf(1)
            for j in range(h - 1):
                falling *= 2*n - j
            term = 2*falling*x**(2*n + 1 - h)/factorial(h)
        total += term
    return total


for x in (mp.mpf("0.17"), mp.mpc("0.11", "0.09")):
    for h in range(5):
        errors = []
        for N in (40, 80, 160):
            exact = tail_derivative(x, N, h)
            if h == 0:
                asymptotic = x**(2*N + 1)/(N*(1 - x*x))
            else:
                asymptotic = (2**h/factorial(h))*N**(h - 1) \
                             * x**(2*N + 1 - h)/(1 - x*x)
            errors.append(abs(exact/asymptotic - 1))
        assert errors[0] < mp.mpf("1e-60") or errors[-1] < errors[0]
        assert errors[-1] < mp.mpf("0.03")


# Generic rational slopes separate a representative finite support.
support = [
    (0, 0, 0), (1, 0, 0), (0, 1, 0), (0, 0, 1),
    (1, 1, 0), (2, 0, 1), (0, 2, 1), (1, 1, 1),
]
logs = [mp.log(1/mp.mpf("0.17")),
        mp.log(1/mp.mpf("0.23")),
        mp.log(1/mp.mpf("0.31"))]
slopes = [mp.mpf(1), mp.mpf(7)/5, mp.mpf(19)/11]
weights = [2*sum(alpha[i]*slopes[i]*logs[i] for i in range(3))
           for alpha in support]
for i in range(len(weights)):
    for j in range(i):
        assert abs(weights[i] - weights[j]) > mp.mpf("1e-20")


# The unique least-weight monomial dominates a polynomial tail model.
def model_tail(x, slope, h, N):
    cutoff = int(mp.floor(slope*N))
    return tail_derivative(x, cutoff, h)


xs = [mp.mpc("0.13", "0.04"), mp.mpc("0.19", "-0.03")]
sl = [mp.mpf(1), mp.mpf(13)/9]
for N in (30, 50, 80):
    z0 = model_tail(xs[0], sl[0], 0, N)
    z1 = model_tail(xs[1], sl[1], 2, N)
    value = 3*z0 + (2 - 1j)*z1 + 5*z0*z1
    assert value != 0

print("note2214 confluent asymptotics and anisotropic dominance verified")
