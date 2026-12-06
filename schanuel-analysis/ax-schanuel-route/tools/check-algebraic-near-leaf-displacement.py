import math

import sympy as sp


t, u, qy = sp.symbols("t u qy")


def truncated_exp(variable, order):
    return sum(variable**j / math.factorial(j) for j in range(order + 1))


reports = []
for T in range(1, 9):
    M = T
    E_before = truncated_exp(t, T - 1)
    E_match = truncated_exp(t, M)
    H = sp.expand(qy * (u - E_before))

    true_leaf = sp.series(H.subs(u, sp.exp(t)), t, 0, T + 2)
    algebraic_curve = sp.expand(H.subs(u, E_match))
    assert sp.expand(algebraic_curve - qy * t**T / math.factorial(T)) == 0
    assert true_leaf.removeO().coeff(t, T) == qy / math.factorial(T)

    Q0 = sp.symbols("Q0", positive=True, integer=True)
    displaced_value = sp.cancel(algebraic_curve.subs(t, 1 / Q0))
    assert displaced_value == qy / (math.factorial(T) * Q0**T)
    cleared = sp.expand(displaced_value * math.factorial(T) * Q0**T)
    assert cleared == qy

    reports.append({
        "T": T,
        "raw_value": str(displaced_value),
        "cleared_value": str(cleared),
        "torus_denominator_exponent": T,
    })

print({"cases": len(reports), "first": reports[0], "last": reports[-1]})
print("PASS: near-leaf displacement preserves the jet but degree-times-order clearing removes smallness")
