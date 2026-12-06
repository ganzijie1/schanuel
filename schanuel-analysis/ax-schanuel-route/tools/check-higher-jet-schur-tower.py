"""Exact checks for Note 1678: the iterated higher-jet Schur tower."""

import sympy as sp

X = sp.symbols("X", positive=True)


def hermite_rep(beta, nodes, T):
    """Degree < S*T polynomial matching X**beta through order T-1."""
    N = len(nodes) * T
    cs = sp.symbols(f"c0:{N}")
    h = sum(cs[j] * X**j for j in range(N))
    equations = []
    for x in nodes:
        for t in range(T):
            equations.append(
                sp.diff(h, X, t).subs(X, x)
                - sp.diff(X**beta, X, t).subs(X, x)
            )
    sol = sp.solve(equations, cs, dict=True)[0]
    return sp.expand(h.subs(sol))


def quotient_rows(beta, nodes, T, levels):
    Q = sp.prod(X - x for x in nodes)
    h = hermite_rep(beta, nodes, T)
    d = (X**beta - h) / Q**T
    return sp.Matrix(
        [sp.simplify(sp.limit(sp.diff(d, X, k), X, x) / sp.factorial(k))
         for k in range(levels) for x in nodes]
    ), h


def confluent_dd(beta, multiset):
    """Leading coefficient of the Hermite interpolant on a multiset."""
    distinct = []
    multiplicities = []
    for x in multiset:
        if x in distinct:
            multiplicities[distinct.index(x)] += 1
        else:
            distinct.append(x)
            multiplicities.append(1)
    degree = len(multiset)
    cs = sp.symbols(f"a0:{degree}")
    p = sum(cs[j] * X**j for j in range(degree))
    equations = []
    for x, m in zip(distinct, multiplicities):
        for t in range(m):
            equations.append(
                sp.diff(p, X, t).subs(X, x)
                - sp.diff(X**beta, X, t).subs(X, x)
            )
    sol = sp.solve(equations, cs, dict=True)[0]
    return sp.simplify(sol[cs[-1]])


def R_column(beta, nodes, T, k):
    out = []
    for n, x in enumerate(nodes):
        multiset = []
        for m, y in enumerate(nodes):
            multiset += [y] * (T + k + 1 if m == n else T)
        out.append(confluent_dd(beta, multiset))
    return sp.Matrix(out)


def check_case(nodes, T, gamma0, gamma1):
    # Exact repeated-knot identity for two levels.
    for beta in gamma0 + gamma1:
        rows, h = quotient_rows(beta, nodes, T, 2)
        claimed = sp.Matrix.vstack(R_column(beta, nodes, T, 0),
                                   R_column(beta, nodes, T, 1))
        assert all(sp.simplify(v) == 0 for v in rows - claimed)

        # Exact triangular conversion from quotient jets to raw jets.
        Q = sp.prod(X - x for x in nodes)
        fminus = X**beta - h
        for n, x in enumerate(nodes):
            r0, r1 = rows[n], rows[len(nodes) + n]
            lhs0 = sp.diff(fminus, X, T).subs(X, x) / sp.factorial(T)
            lhs1 = sp.diff(fminus, X, T + 1).subs(X, x) / sp.factorial(T + 1)
            rhs0 = sp.diff(Q**T, X, T).subs(X, x) / sp.factorial(T) * r0
            rhs1 = (sp.diff(Q**T, X, T + 1).subs(X, x)
                    / sp.factorial(T + 1) * r0
                    + sp.diff(Q**T, X, T).subs(X, x)
                    / sp.factorial(T) * r1)
            assert sp.simplify(lhs0 - rhs0) == 0
            assert sp.simplify(lhs1 - rhs1) == 0

    R0g = sp.Matrix.hstack(*(R_column(b, nodes, T, 0) for b in gamma0))
    R1g = sp.Matrix.hstack(*(R_column(b, nodes, T, 1) for b in gamma0))
    R0d = sp.Matrix.hstack(*(R_column(b, nodes, T, 0) for b in gamma1))
    R1d = sp.Matrix.hstack(*(R_column(b, nodes, T, 1) for b in gamma1))
    assert R0g.det() != 0
    K = sp.simplify(R1d - R1g * R0g.inv() * R0d)
    stacked = R0g.row_join(R0d).col_join(R1g.row_join(R1d))
    assert sp.simplify(K.det() - stacked.det() / R0g.det()) == 0

    # Scalar bordered-minor identity for every second-level entry.
    for i in range(len(nodes)):
        for j in range(len(nodes)):
            border = R0g.row_join(R0d[:, j])
            border = border.col_join(R1g[i, :].row_join(sp.Matrix([[R1d[i, j]]])))
            assert sp.simplify(K[i, j] - border.det() / R0g.det()) == 0

    # Complete ordinary-derivative alternant factorization, up to the
    # row permutation from level-major to centre-major order.
    N = len(nodes) * T
    frequencies = list(range(N)) + gamma0 + gamma1
    full_rows = []
    for x in nodes:
        for t in range(T + 2):
            full_rows.append([
                sp.diff(X**b, X, t).subs(X, x) / sp.factorial(t)
                for b in frequencies
            ])
    E = sp.Matrix(full_rows)
    base_rows = []
    for x in nodes:
        for t in range(T):
            base_rows.append([
                sp.diff(X**b, X, t).subs(X, x) / sp.factorial(t)
                for b in range(N)
            ])
    B0 = sp.Matrix(base_rows)
    Q = sp.prod(X - x for x in nodes)
    factor = B0.det() * sp.prod(sp.diff(Q, X).subs(X, x) ** (2 * T)
                               for x in nodes) * stacked.det()
    assert sp.simplify(abs(E.det()) - abs(factor)) == 0
    return K


def main():
    # Symbolic Desnanot--Jacobi identity behind Bareiss exact division.
    z = sp.symbols("z0:16")
    M = sp.Matrix(4, 4, z)
    def minor(drop_rows, drop_cols):
        rows = [i for i in range(4) if i not in drop_rows]
        cols = [j for j in range(4) if j not in drop_cols]
        return M.extract(rows, cols).det()
    dj = (M.det() * minor({2, 3}, {2, 3})
          - minor({3}, {3}) * minor({2}, {2})
          + minor({3}, {2}) * minor({2}, {3}))
    assert sp.expand(dj) == 0

    # Perfect-square nodes keep all half-integral powers rational.
    K_211 = check_case([sp.Integer(1), sp.Integer(4)], 1,
                       [sp.Rational(3, 2), sp.Rational(5, 2)],
                       [sp.Rational(7, 2), sp.Rational(9, 2)])
    K_212 = check_case([sp.Integer(1), sp.Integer(4)], 2,
                       [sp.Rational(7, 2), sp.Rational(9, 2)],
                       [sp.Rational(11, 2), sp.Rational(13, 2)])
    K_311 = check_case([sp.Integer(1), sp.Integer(4), sp.Integer(9)], 1,
                       [sp.Rational(7, 2), sp.Rational(9, 2), sp.Rational(11, 2)],
                       [sp.Rational(13, 2), sp.Rational(15, 2), sp.Rational(17, 2)])
    assert K_211.det() != 0 and K_212.det() != 0 and K_311.det() != 0

    # A genuine third level for (S,T)=(2,1): no new structure appears.
    nodes = [sp.Integer(1), sp.Integer(4)]
    blocks = ([sp.Rational(3, 2), sp.Rational(5, 2)],
              [sp.Rational(7, 2), sp.Rational(9, 2)],
              [sp.Rational(11, 2), sp.Rational(13, 2)])
    previous = blocks[0] + blocks[1]
    A2 = sp.Matrix.vstack(*[
        sp.Matrix.hstack(*(R_column(b, nodes, 1, k) for b in previous))
        for k in range(2)
    ])
    old_next = sp.Matrix.vstack(*[
        sp.Matrix.hstack(*(R_column(b, nodes, 1, k) for b in blocks[2]))
        for k in range(2)
    ])
    new_old = sp.Matrix.hstack(*(R_column(b, nodes, 1, 2) for b in previous))
    new_next = sp.Matrix.hstack(*(R_column(b, nodes, 1, 2) for b in blocks[2]))
    K2 = sp.simplify(new_next - new_old * A2.inv() * old_next)
    A3 = A2.row_join(old_next).col_join(new_old.row_join(new_next))
    assert A2.det() != 0
    assert sp.simplify(K2.det() - A3.det() / A2.det()) == 0
    assert K2.det() != 0
    print("higher-jet Schur tower and Bareiss checks: PASS")


if __name__ == "__main__":
    main()
