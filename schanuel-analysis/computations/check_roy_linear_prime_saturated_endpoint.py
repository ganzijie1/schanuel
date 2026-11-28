#!/usr/bin/env python3
"""Exact checks for ROY-LINEAR-PRIME-SATURATED-ENDPOINT.md."""

from itertools import combinations, product
from math import gcd, lcm

import sympy as sp
from sympy.matrices.normalforms import smith_normal_form
from sympy.polys.domains import ZZ


U, V, Z, W, s, T = sp.symbols("U V Z W s T")
p = {(i, j): sp.symbols(f"p{i}{j}") for i in range(3) for j in range(2)}
P = sum(p[i, j] * Z**i * W**j for i, j in p)
q = V - s * U


def monomials_total(d):
    if d < 0:
        return []
    # U-first within each V degree makes the monic-V triangularity visible.
    return [U**i * V**j for j in range(d + 1) for i in range(d - j + 1)]


def coeff_vector(f, basis):
    poly = sp.Poly(sp.expand(f), U, V)
    return sp.Matrix([poly.coeff_monomial(b) for b in basis])


def check_saturated_splitting():
    for d in range(7):
        ambient = monomials_total(d)
        section = [U**i for i in range(d + 1)]
        rel = [sp.expand(q * h) for h in monomials_total(d - 1)]
        C = sp.Matrix.hstack(*(coeff_vector(f, ambient) for f in section + rel))
        assert C.rows == C.cols
        assert sp.expand(C.det()) == 1
        for h in monomials_total(d - 1):
            assert sp.expand((q * h).subs(V, s * U)) == 0


def xq_monomials(d, X, Q):
    if d < 0:
        return []
    return [X**i * Q**j for j in range(d + 1) for i in range(d - j + 1)]


def bezout_for(beta, alpha):
    old_r, r = abs(beta), abs(alpha)
    old_s, ss = 1, 0
    old_t, tt = 0, 1
    while r:
        quot = old_r // r
        old_r, r = r, old_r - quot * r
        old_s, ss = ss, old_s - quot * ss
        old_t, tt = tt, old_t - quot * tt
    u = old_s if beta >= 0 else -old_s
    v = old_t if alpha >= 0 else -old_t
    assert u * beta + v * alpha == 1
    return u, v


def check_general_primitive_linear_splitting():
    pairs = [(1, 1), (2, 3), (-2, 5), (5, -3), (1, 0), (0, 1)]
    for alpha, beta in pairs:
        assert gcd(abs(alpha), abs(beta)) == 1
        u, v = bezout_for(beta, alpha)
        X = u * U + v * V
        Q = beta * V - alpha * U
        assert sp.expand(beta * X - v * Q - U) == 0
        assert sp.expand(alpha * X + u * Q - V) == 0
        for d in range(6):
            ambient = monomials_total(d)
            section = [sp.expand(X**i) for i in range(d + 1)]
            rel = [sp.expand(Q * h) for h in xq_monomials(d - 1, X, Q)]
            C = sp.Matrix.hstack(*(coeff_vector(f, ambient) for f in section + rel))
            assert abs(int(C.det())) == 1
            for h in monomials_total(d):
                lhs = sp.expand(h.subs({U: beta * T, V: alpha * T}, simultaneous=True))
                hp = sp.Poly(h, U, V)
                rhs = sum(
                    c * beta**i * alpha**j * T ** (i + j)
                    for (i, j), c in hp.terms()
                )
                assert sp.expand(lhs - rhs) == 0


def Dzw(f):
    return sp.expand(sp.diff(f, Z) + W * sp.diff(f, W))


def dzw_power(f, k):
    for _ in range(k):
        f = Dzw(f)
    return sp.expand(f)


def check_general_primitive_lowering():
    for alpha, beta in [(1, 1), (2, 3), (-2, 5), (5, -3)]:
        u, v = bezout_for(beta, alpha)
        X = u * U + v * V
        Q = beta * V - alpha * U
        theta = lambda f: sp.expand(beta * sp.diff(f, U) + alpha * sp.diff(f, V))
        for m, k, n, a, eps in product(range(2), range(2), range(3), range(3), range(2)):
            base = dzw_power(sp.diff(P, Z, a), k).subs(
                {Z: m * U + V, W: 3 * 2**m}
            )
            col = sp.expand(X**n * Q**eps * base)
            rhs = 0
            if n:
                rhs += n * sp.expand(X ** (n - 1) * Q**eps * base)
            if a < 2:
                next_base = dzw_power(sp.diff(P, Z, a + 1), k).subs(
                    {Z: m * U + V, W: 3 * 2**m}
                )
                rhs += (m * beta + alpha) * sp.expand(X**n * Q**eps * next_base)
            assert sp.expand(theta(col) - rhs) == 0


def check_evaluation_augmentation():
    for alpha, beta in [(1, 1), (2, 3), (-2, 5)]:
        u, v = bezout_for(beta, alpha)
        X = u * U + v * V
        Q = beta * V - alpha * U
        for m, k, n, a, eps in product(range(2), range(2), range(2), range(3), range(2)):
            f = dzw_power(sp.diff(P, Z, a), k)
            ambient = sp.expand(
                X**n * Q**eps * f.subs({Z: m * U + V, W: 3 * 2**m})
            )
            lhs = sp.expand(
                ambient.subs({U: beta * T, V: alpha * T}, simultaneous=True)
            )
            if eps:
                rhs = 0
            else:
                rhs = sp.expand(
                    T**n * f.subs({Z: (m * beta + alpha) * T, W: 3 * 2**m})
                )
            assert sp.expand(lhs - rhs) == 0


def ambient_column(m, k, n, a, eps):
    f = dzw_power(sp.diff(P, Z, a), k)
    f = f.subs({Z: m * U + V, W: 3 * 2**m})
    return sp.expand(U**n * q**eps * f)


def quotient_column(m, k, n, a):
    return sp.expand(ambient_column(m, k, n, a, 0).subs(V, s * U))


def check_lowering_identity():
    theta = lambda f: sp.expand(sp.diff(f, U) + s * sp.diff(f, V))
    for m, k, n, a, eps in product(range(2), range(2), range(3), range(3), range(2)):
        lhs = theta(ambient_column(m, k, n, a, eps))
        rhs = 0
        if n:
            rhs += n * ambient_column(m, k, n - 1, a, eps)
        if a < 2:
            rhs += (m + s) * ambient_column(m, k, n, a + 1, eps)
        assert sp.expand(lhs - rhs) == 0


def polynomial_coeff_vector(f, degree):
    poly = sp.Poly(sp.expand(f), U)
    return sp.Matrix([poly.coeff_monomial(U**r) for r in range(degree + 1)])


def check_matrix_intertwiner():
    # Live quotient source; relation copies obey the same identity separately.
    labels = list(product(range(2), range(2), range(3), range(3)))
    index = {x: i for i, x in enumerate(labels)}
    degree = 4
    Phi = sp.Matrix.hstack(*[
        polynomial_coeff_vector(quotient_column(*x), degree) for x in labels
    ])
    L = sp.zeros(len(labels))
    for x, col in index.items():
        m, k, n, a = x
        if n:
            L[index[m, k, n - 1, a], col] += n
        if a < 2:
            L[index[m, k, n, a + 1], col] += m + s
    LT = sp.zeros(degree + 1)
    for r in range(1, degree + 1):
        LT[r - 1, r] = r
    assert (LT * Phi - Phi * L).applyfunc(sp.expand) == sp.zeros(degree + 1, len(labels))


def rectangle_complex(H=2, K=2):
    vertices = [(n, k) for n in range(H + 1) for k in range(K + 1)]
    hedges = [("m", n, k) for n in range(H) for k in range(K + 1)]
    vedges = [("j", n, k) for n in range(H + 1) for k in range(K)]
    edges = hedges + vedges
    squares = [(n, k) for n in range(H) for k in range(K)]
    vi = {x: i for i, x in enumerate(vertices)}
    ei = {x: i for i, x in enumerate(edges)}
    d1 = sp.zeros(len(vertices), len(edges))
    for e, col in ei.items():
        typ, n, k = e
        lo = (n, k)
        hi = (n + 1, k) if typ == "m" else (n, k + 1)
        d1[vi[lo], col] = -1
        d1[vi[hi], col] = 1
    d2 = sp.zeros(len(edges), len(squares))
    for col, (n, k) in enumerate(squares):
        d2[ei["m", n, k], col] = 1
        d2[ei["j", n + 1, k], col] = 1
        d2[ei["m", n, k + 1], col] = -1
        d2[ei["j", n, k], col] = -1
    return vertices, edges, squares, d1, d2


def check_four_faces_and_totalization():
    vertices, edges, squares, d1, d2 = rectangle_complex()
    assert d1 * d2 == sp.zeros(len(vertices), len(squares))
    faces = {
        "mult_lower": [e for e in edges if e[0] == "j" and e[1] == 0],
        "mult_upper": [e for e in edges if e[0] == "j" and e[1] == 2],
        "jet_lower": [e for e in edges if e[0] == "m" and e[2] == 0],
        "jet_upper": [e for e in edges if e[0] == "m" and e[2] == 2],
    }
    assert all(len(v) == 2 for v in faces.values())
    # Tensor with the actual truncated relation differential
    # A_(D-1) --(V-U)--> A_D.  The total differential uses the Koszul sign.
    degree = 3
    amb = monomials_total(degree)
    rel = monomials_total(degree - 1)
    R = sp.Matrix.hstack(*[
        coeff_vector((V - U) * h, amb) for h in rel
    ])
    T1 = sp.Matrix.hstack(
        sp.kronecker_product(d1, sp.eye(len(amb))),
        sp.kronecker_product(sp.eye(len(vertices)), R),
    )
    upper = sp.Matrix.hstack(
        sp.kronecker_product(d2, sp.eye(len(amb))),
        -sp.kronecker_product(sp.eye(len(edges)), R),
    )
    lower = sp.Matrix.hstack(
        sp.zeros(len(vertices) * len(rel), len(squares) * len(amb)),
        sp.kronecker_product(d1, sp.eye(len(rel))),
    )
    T2 = sp.Matrix.vstack(upper, lower)
    assert T1 * T2 == sp.zeros(T1.rows, T2.cols)


def integer_matrix_for_sample(vals, H=1):
    labels = list(product(range(2), range(2), range(H + 1), range(3)))
    degree = H + 2
    subs = {s: vals[0]}
    for key, val in zip(sorted(p), vals[1:]):
        subs[p[key]] = val
    cols = [polynomial_coeff_vector(quotient_column(*x).subs(subs), degree) for x in labels]
    return sp.Matrix.hstack(*cols)


def smith_content(M):
    S = smith_normal_form(M, domain=ZZ)
    diag = [abs(int(S[i, i])) for i in range(min(S.shape)) if S[i, i] != 0]
    out = 1
    for x in diag:
        out *= x
    return len(diag), out


def check_rank_return_samples():
    samples = [
        (1, 1, 2, 3, 2, -1, 1),
        (2, 2, -1, 1, 1, 2, -2),
        (-1, 1, 1, -2, 3, 0, 1),
        (3, -2, 1, 2, 1, -1, 2),
    ]
    for vals in samples:
        coeffs = vals[1:]
        assert gcd(*[abs(x) for x in coeffs]) == 1
        M = integer_matrix_for_sample(vals)
        B = M[1:, :]
        rB, contB = smith_content(B)
        rM, contM = smith_content(M)
        # p_20 or p_21 is nonzero, so the a=2 collar has a pure constant.
        assert coeffs[4] != 0 or coeffs[5] != 0
        assert rM == rB + 1
        assert contM % contB == 0
        a = contM // contB
        assert a >= 1

        # Literal square localization subpacket: one pure constant collar
        # column and a lexicographically first nonsingular boundary chart.
        labels = list(product(range(2), range(2), range(2), range(3)))
        e_idx = labels.index((0, 0, 0, 2))
        assert all(M[row, e_idx] == 0 for row in range(1, M.rows))
        assert M[0, e_idx] != 0
        chosen = None
        other = [j for j in range(M.cols) if j != e_idx]
        for js in combinations(other, B.rows):
            B0 = B[:, js]
            if B0.det() != 0:
                chosen = js
                break
        assert chosen is not None
        B0 = B[:, chosen]
        c0 = M[0, list(chosen)]
        lam = c0 * B0.inv()
        den = 1
        for x in lam:
            den = lcm(den, int(sp.denom(x)))
        assert all(x.q == 1 for x in (den * lam))
        # Exact shear: c0-lambda B0=0; the constant collar remains c_e.
        assert (c0 - lam * B0) == sp.zeros(1, B.rows)
        assert den >= 1


def main():
    check_saturated_splitting()
    check_general_primitive_linear_splitting()
    check_general_primitive_lowering()
    check_evaluation_augmentation()
    check_lowering_identity()
    check_matrix_intertwiner()
    check_four_faces_and_totalization()
    check_rank_return_samples()
    print("roy linear-prime saturated endpoint: all exact checks passed")


if __name__ == "__main__":
    main()
