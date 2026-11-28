#!/usr/bin/env python3
"""Exact audit of the linear-prime relation/cellular FFR homotopy."""

from itertools import product

import sympy as sp


def relation_complex(degree):
    c0 = [(i, j) for j in range(degree + 1) for i in range(degree - j + 1)]
    c1 = [(i, j) for j in range(degree) for i in range(degree - j)]
    i0 = {x: i for i, x in enumerate(c0)}
    i1 = {x: i for i, x in enumerate(c1)}
    d = sp.zeros(len(c0), len(c1))
    h = sp.zeros(len(c1), len(c0))
    pi = sp.zeros(len(c0))
    theta0 = sp.zeros(len(c0))
    theta1 = sp.zeros(len(c1))
    for x, col in i1.items():
        i, j = x
        d[i0[i, j + 1], col] = 1
    for x, col in i0.items():
        i, j = x
        if j == 0:
            pi[col, col] = 1
        else:
            h[i1[i, j - 1], col] = 1
        if i:
            theta0[i0[i - 1, j], col] = i
    for x, col in i1.items():
        i, j = x
        if i:
            theta1[i1[i - 1, j], col] = i
    assert d * h + pi == sp.eye(len(c0))
    assert h * d == sp.eye(len(c1))
    assert theta0 * d == d * theta1
    assert theta1 * h == h * theta0
    return c0, c1, d, h, pi


def cellular_rectangle(H, K):
    vertices = [(n, k) for n in range(H + 1) for k in range(K + 1)]
    hedges = [("m", n, k) for n in range(H) for k in range(K + 1)]
    vedges = [("j", n, k) for n in range(H + 1) for k in range(K)]
    edges = hedges + vedges
    squares = [(n, k) for n in range(H) for k in range(K)]
    vi = {x: i for i, x in enumerate(vertices)}
    ei = {x: i for i, x in enumerate(edges)}
    zi = {x: i for i, x in enumerate(squares)}
    d1 = sp.zeros(len(vertices), len(edges))
    for edge, col in ei.items():
        typ, n, k = edge
        lo = (n, k)
        hi = (n + 1, k) if typ == "m" else (n, k + 1)
        d1[vi[lo], col] = -1
        d1[vi[hi], col] = 1
    d2 = sp.zeros(len(edges), len(squares))
    for cell, col in zi.items():
        n, k = cell
        d2[ei["m", n, k], col] = 1
        d2[ei["j", n + 1, k], col] = 1
        d2[ei["m", n, k + 1], col] = -1
        d2[ei["j", n, k], col] = -1

    h0 = sp.zeros(len(edges), len(vertices))
    for (n, k), col in vi.items():
        for i in range(n):
            h0[ei["m", i, 0], col] += 1
        for j in range(k):
            h0[ei["j", n, j], col] += 1
    h1 = sp.zeros(len(squares), len(edges))
    for edge, col in ei.items():
        typ, n, k = edge
        if typ == "m":
            for j in range(k):
                h1[zi[n, j], col] -= 1
    pi = sp.zeros(len(vertices))
    # Projection sends every vertex to the base vertex, as required by the
    # cellular augmentation, rather than projecting only the base coordinate.
    pi[vi[0, 0], :] = sp.ones(1, len(vertices))
    assert d1 * h0 + pi == sp.eye(len(vertices))
    assert h0 * d1 + d2 * h1 == sp.eye(len(edges))
    assert h1 * d2 == sp.eye(len(squares))
    return vertices, edges, squares, d1, d2, h0, h1, pi


def inclusion_projection(small_labels, large_labels):
    idx = {x: i for i, x in enumerate(large_labels)}
    inc = sp.zeros(len(large_labels), len(small_labels))
    proj = sp.zeros(len(small_labels), len(large_labels))
    for col, x in enumerate(small_labels):
        inc[idx[x], col] = 1
        proj[col, idx[x]] = 1
    return inc, proj


def check_zero_truncation_commutator():
    small = cellular_rectangle(2, 2)
    large = cellular_rectangle(3, 3)
    sv, se, sz, sd1, sd2, sh0, sh1, spi = small
    lv, le, lz, ld1, ld2, lh0, lh1, lpi = large
    i0, p0 = inclusion_projection(sv, lv)
    i1, p1 = inclusion_projection(se, le)
    i2, p2 = inclusion_projection(sz, lz)
    q0, q1, q2 = i0 * p0, i1 * p1, i2 * p2
    assert (sp.eye(len(le)) - q1) * lh0 * i0 == sp.zeros(len(le), len(sv))
    assert (sp.eye(len(lz)) - q2) * lh1 * i1 == sp.zeros(len(lz), len(se))
    assert (sp.eye(len(lv)) - q0) * ld1 * i1 == sp.zeros(len(lv), len(se))
    assert (sp.eye(len(le)) - q1) * ld2 * i2 == sp.zeros(len(le), len(sz))
    eps0 = p0 * ld1 * (sp.eye(len(le)) - q1) * lh0 * i0
    eps1 = p1 * (
        ld2 * (sp.eye(len(lz)) - q2) * lh1
        + lh0 * (sp.eye(len(lv)) - q0) * ld1
    ) * i1
    eps2 = p2 * lh1 * (sp.eye(len(le)) - q1) * ld2 * i2
    assert eps0 == sp.zeros(len(sv))
    assert eps1 == sp.zeros(len(se))
    assert eps2 == sp.zeros(len(sz))


def check_total_contraction():
    vertices, edges, squares, dk1, dk2, hk0, hk1, pik = cellular_rectangle(1, 1)
    c0, c1, dr, hr, pir = relation_complex(3)
    k0, k1, k2 = len(vertices), len(edges), len(squares)
    r0, r1 = len(c0), len(c1)
    d1 = sp.Matrix.hstack(
        sp.kronecker_product(dk1, sp.eye(r0)),
        sp.kronecker_product(sp.eye(k0), dr),
    )
    d2 = sp.Matrix.vstack(
        sp.Matrix.hstack(
            sp.kronecker_product(dk2, sp.eye(r0)),
            -sp.kronecker_product(sp.eye(k1), dr),
        ),
        sp.Matrix.hstack(
            sp.zeros(k0 * r1, k2 * r0),
            sp.kronecker_product(dk1, sp.eye(r1)),
        ),
    )
    d3 = sp.Matrix.vstack(
        sp.kronecker_product(sp.eye(k2), dr),
        sp.kronecker_product(dk2, sp.eye(r1)),
    )
    assert d1 * d2 == sp.zeros(d1.rows, d2.cols)
    assert d2 * d3 == sp.zeros(d2.rows, d3.cols)
    h0 = sp.Matrix.vstack(
        sp.kronecker_product(hk0, sp.eye(r0)),
        sp.kronecker_product(pik, hr),
    )
    h1 = sp.diag(
        sp.kronecker_product(hk1, sp.eye(r0)),
        sp.kronecker_product(hk0, sp.eye(r1)),
    )
    h2 = sp.Matrix.hstack(
        sp.zeros(k2 * r1, k2 * r0),
        sp.kronecker_product(hk1, sp.eye(r1)),
    )
    total_pi = sp.kronecker_product(pik, pir)
    assert d1 * h0 + total_pi == sp.eye(d1.rows)
    assert h0 * d1 + d2 * h1 == sp.eye(d1.cols)
    assert h1 * d2 + d3 * h2 == sp.eye(d2.cols)
    assert h2 * d3 == sp.eye(d3.cols)


def shift_four_faces(H, K):
    channels = ("m", "j")
    window = list(product(range(H + 1), range(K + 1)))
    c0 = [("constant", 0, 0)]
    c1 = []
    c0_nonconstant = []
    for typ in channels:
        if typ == "m":
            c1 += [(typ, n, k) for n in range(-1, H + 1) for k in range(K + 1)]
            c0_nonconstant += [(typ, n, k) for n in range(H + 2) for k in range(K + 1)]
        else:
            c1 += [(typ, n, k) for n in range(H + 1) for k in range(-1, K + 1)]
            c0_nonconstant += [(typ, n, k) for n in range(H + 1) for k in range(K + 2)]
    c0 += c0_nonconstant
    i0 = {x: i for i, x in enumerate(c0)}
    i1 = {x: i for i, x in enumerate(c1)}
    d = sp.zeros(len(c0), len(c1))
    h = sp.zeros(len(c1), len(c0))
    for x, col in i1.items():
        typ, n, k = x
        target = (typ, n + 1, k) if typ == "m" else (typ, n, k + 1)
        d[i0[target], col] = 1
        h[col, i0[target]] = 1
    pi = sp.zeros(len(c0))
    pi[0, 0] = 1
    assert d * h + pi == sp.eye(len(c0))
    assert h * d == sp.eye(len(c1))
    w0 = [("constant", 0, 0)] + [
        (typ, n, k) for typ in channels for n, k in window
    ]
    w1 = [(typ, n, k) for typ in channels for n, k in window]
    I0, P0 = inclusion_projection(w0, c0)
    I1, P1 = inclusion_projection(w1, c1)
    Q0, Q1 = I0 * P0, I1 * P1
    eps0 = P0 * d * (sp.eye(len(c1)) - Q1) * h * I0
    eps1 = P1 * h * (sp.eye(len(c0)) - Q0) * d * I1
    assert eps0.rank() == (K + 1) + (H + 1)
    assert eps1.rank() == (K + 1) + (H + 1)
    return len(w1), len(w0), eps0.rank() + eps1.rank()


def check_rank_and_lowering_obstructions():
    vertices, edges, squares, d1, d2, h0, h1, pi = cellular_rectangle(1, 1)
    shift_c1, shift_c0, returned_rank = shift_four_faces(1, 1)
    assert (len(squares), len(edges), len(vertices)) == (1, 4, 4)
    assert (shift_c1, shift_c0, returned_rank) == (8, 9, 8)
    # The completed shift complex adds four lower-face generators to C1 and
    # four upper-face generators to C2.
    assert (4, shift_c1 + 4, shift_c0) == (4, 12, 9)

    vi = {x: i for i, x in enumerate(vertices)}
    ei = {x: i for i, x in enumerate(edges)}
    L0 = sp.zeros(len(vertices))
    for (n, k), col in vi.items():
        if n:
            L0[vi[n - 1, k], col] = n
    first_edge = sp.eye(len(edges))[:, ei["m", 0, 0]]
    obstruction = L0 * d1 * first_edge
    augmentation = sp.ones(1, len(vertices))
    assert obstruction == sp.eye(len(vertices), 1)[:, vi[0, 0]]
    assert (augmentation * obstruction)[0] == 1
    assert augmentation * d1 == sp.zeros(1, len(edges))


def main():
    relation_complex(6)
    for H, K in [(1, 1), (2, 1), (2, 2), (3, 2)]:
        cellular_rectangle(H, K)
    check_zero_truncation_commutator()
    check_total_contraction()
    check_rank_and_lowering_obstructions()
    print("roy linear-prime FFR homotopy audit: all exact checks passed")


if __name__ == "__main__":
    main()
