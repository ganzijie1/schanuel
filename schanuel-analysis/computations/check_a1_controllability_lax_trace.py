"""Exact low-memory checks for the A=1 Lax-trace reduction.

Finite checks are evidence for the all-B trace target, not a proof of it.
"""

import argparse
import sympy as sp


def toeplitz_and_t_derivative(B, q):
    n = B + 1
    D = sp.zeros(n)
    Ddot = sp.zeros(n)
    for i in range(n):
        for j in range(n):
            if i == j:
                continue
            k = i - j
            z = q**k
            D[i, j] = sp.cancel(sp.Integer(k) / (z - 1))
            Ddot[i, j] = sp.cancel(-sp.Integer(k) ** 2 * z / (z - 1) ** 2)
    for i in range(n):
        for j in range(n):
            if i == j:
                continue
            assert sp.cancel(Ddot[i, j] + D[i, j] * D[j, i]) == 0
    return D, Ddot


def predicted_trace(B, q):
    E = sp.Rational(B * (B**2 - 1), 3)
    value = E * q / (q - 1)
    for k in range(2, B + 1):
        a = 2 * (B - k + 1) * (B - 2 * k + 1)
        value += a * (sp.Rational(k) * q**k / (q**k - 1) - q / (q - 1))
    return sp.factor(value)


def solve_lax_feedback(B, q):
    n = B + 1
    D, Ddot = toeplitz_and_t_derivative(B, q)
    xs = sp.symbols(f"x:{n*n}")
    fs = sp.symbols(f"f:{n}")
    X = sp.Matrix(n, n, xs)
    f = sp.Matrix(1, n, fs)
    one = sp.ones(n, 1)
    equations = list(Ddot - (X * D - D * X) - one * f) + list(X * one)
    solution_set = sp.linsolve(equations, (*xs, *fs))
    solution = next(iter(solution_set))
    assert not set().union(*(entry.free_symbols for entry in solution))
    substitution = dict(zip((*xs, *fs), solution))
    X_exact = X.subs(substitution)
    f_exact = f.subs(substitution)
    assert Ddot == X_exact * D - D * X_exact + one * f_exact
    assert X_exact * one == sp.zeros(n, 1)
    return D, Ddot, X_exact


def solve_adjoint_trace_certificate(D):
    n = D.rows
    zs = sp.symbols(f"z:{n*n}")
    gs = sp.symbols(f"g:{n}")
    Z = sp.Matrix(n, n, zs)
    g = sp.Matrix(1, n, gs)
    one = sp.ones(n, 1)
    equations = list(D * Z - Z * D + one * g - sp.eye(n)) + list(Z * one)
    solution_set = sp.linsolve(equations, (*zs, *gs))
    solution = next(iter(solution_set))
    assert not set().union(*(entry.free_symbols for entry in solution))
    substitution = dict(zip((*zs, *gs), solution))
    Z_exact = Z.subs(substitution)
    g_exact = g.subs(substitution)
    assert D * Z_exact - Z_exact * D + one * g_exact == sp.eye(n)
    assert Z_exact * one == sp.zeros(n, 1)
    return Z_exact, g_exact


def displacement_pairing_checks(D, Z, g, q):
    n = D.rows
    one = sp.ones(n, 1)
    J = sp.diag(*range(n))
    Q = sp.diag(*(q**i for i in range(n)))
    u = J * one
    c = Q * one
    d = J * c
    assert Q * D - D * Q == u * c.T - one * d.T
    assert sp.cancel((c.T * Z * u)[0] - (sp.trace(Q) - (g * c)[0])) == 0
    for m in range(1, 4):
        left = sp.trace(Z * (Q**m * D - D * Q**m))
        right = sp.trace(Q**m) - (g * Q**m * one)[0]
        assert sp.cancel(left - right) == 0


def shift_resolvent_checks(D, Z, g, r):
    n = D.rows
    one = sp.ones(n, 1)
    S = sp.zeros(n)
    for i in range(1, n):
        S[i, i - 1] = 1
    L = (sp.eye(n) - r * S).inv()
    e0 = sp.eye(n)[:, 0]
    elast = sp.eye(n)[:, n - 1]
    alpha = sp.zeros(n, 1)
    beta = sp.zeros(n, 1)
    for j in range(n - 1):
        alpha[j] = D[0, j + 1]
    for i in range(1, n):
        beta[i] = D[i - 1, n - 1]
    boundary = e0 * alpha.T - beta * elast.T
    assert D * S - S * D == boundary
    commutator = D * L - L * D
    assert commutator == r * L * boundary * L
    assert commutator.rank() <= 2
    left = sp.trace(Z * commutator)
    right = -sp.trace(L) + (g * L * one)[0]
    assert sp.cancel(left - right) == 0

    R = sp.Matrix(n, n, lambda i, j: r ** abs(i - j))
    K = R.inv()
    expected_K = sp.zeros(n)
    for i in range(n):
        expected_K[i, i] = 1 if i in (0, n - 1) else 1 + r**2
        if i + 1 < n:
            expected_K[i, i + 1] = -r
            expected_K[i + 1, i] = -r
    expected_K /= 1 - r**2
    assert K == expected_K
    inverse_commutator = K * D - D * K
    assert inverse_commutator.rank() <= 8
    inverse_left = sp.trace(Z * inverse_commutator)
    inverse_right = sp.trace(K) - (g * K * one)[0]
    assert sp.cancel(inverse_left - inverse_right) == 0


def control_determinant(D):
    n = D.rows
    one = sp.ones(n, 1)
    columns = []
    vector = one
    for _ in range(n):
        columns.append(vector)
        vector = D * vector
    return sp.factor(sp.Matrix.hstack(*columns).det(method="domain-ge"))


def exact_checks(max_B, q_values, determinant_cross_check_B):
    records = []
    for q_value in q_values:
        q = sp.Rational(q_value)
        for B in range(1, max_B + 1):
            D, Ddot, X = solve_lax_feedback(B, q)
            actual_trace = sp.factor(sp.trace(X))
            expected_trace = predicted_trace(B, q)
            assert actual_trace == expected_trace
            Z, g = solve_adjoint_trace_certificate(D)
            adjoint_trace = sp.factor(sp.trace(Z * Ddot))
            assert adjoint_trace == actual_trace
            displacement_pairing_checks(D, Z, g, q)
            shift_resolvent_checks(D, Z, g, sp.Rational(1, q_value))

            if B <= determinant_cross_check_B:
                q_symbol = sp.symbols("q", positive=True)
                D_symbol, _ = toeplitz_and_t_derivative(B, q_symbol)
                delta = control_determinant(D_symbol)
                direct = sp.factor(q_symbol * sp.diff(delta, q_symbol) / delta)
                assert sp.cancel(direct - predicted_trace(B, q_symbol)) == 0
            records.append((B, q_value, actual_trace))
    return records


def predicted_trace_increment(B, q):
    value = sp.Rational(B * (B - 1)) * q / (q - 1)
    for k in range(2, B):
        coefficient = 4 * B - 6 * k + 2
        value += coefficient * (
            sp.Rational(k) * q**k / (q**k - 1) - q / (q - 1)
        )
    if B >= 2:
        value -= 2 * (B - 1) * (
            sp.Rational(B) * q**B / (q**B - 1) - q / (q - 1)
        )
    return sp.factor(value)


def scalar_size_recurrence_checks(max_B, q_values):
    for q_value in q_values:
        q = sp.Rational(q_value)
        previous = sp.Integer(0)
        for B in range(1, max_B + 1):
            D, Ddot, _ = solve_lax_feedback(B, q)
            Z, _ = solve_adjoint_trace_certificate(D)
            current = sp.factor(sp.trace(Z * Ddot))
            assert sp.factor(current - previous) == predicted_trace_increment(B, q)
            previous = current


def arithmetic_bound_checks(max_B):
    for B in range(1, max_B + 1):
        coefficients = [
            2 * (B - k + 1) * (B - 2 * k + 1) for k in range(2, B + 1)
        ]
        assert sum(a * k for a, k in zip(coefficients, range(2, B + 1))) == -2 * B * (B - 1)
        E = B * (B**2 - 1) // 3
        assert E + sum(
            a * (k - 1) for a, k in zip(coefficients, range(2, B + 1))
        ) == 0


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--max-B", type=int, default=4)
    parser.add_argument("--q-values", nargs="*", type=int, default=[2, 3])
    parser.add_argument("--determinant-cross-check-B", type=int, default=3)
    args = parser.parse_args()

    arithmetic_bound_checks(100)
    scalar_size_recurrence_checks(args.max_B, args.q_values)
    records = exact_checks(
        args.max_B, args.q_values, args.determinant_cross_check_B
    )
    print(
        {
            "finite_lax_trace_checks": records,
            "all_B_lax_trace_formula": "OPEN",
            "q2_O_B2_bound": "CONDITIONAL_ON_ALL_B_TRACE_FORMULA",
            "A1_CONTROLLABILITY_LAX_TRACE": "PASS",
        }
    )


if __name__ == "__main__":
    main()
