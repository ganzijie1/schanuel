#!/usr/bin/env python3
"""Exact PID audit for Note 1710.

This separates saturation of ker(A) from saturation of its projection to a
chosen set of free coordinates.  All non-rational calculations are exact in
Q(sqrt(2))[Theta].
"""

from itertools import combinations

import sympy as sp


T = sp.symbols("Theta")
A2 = sp.sqrt(2)
K = sp.QQ.algebraic_field(A2)


def poly(x):
    return sp.Poly(sp.cancel(x), T, extension=A2)


def canon(x):
    return K.to_sympy(K.from_sympy(sp.cancel(x)))


def generic_congruence_example(d=6):
    # A=(Theta,1,...,1).  Its projected kernel is
    # {u: sum(u_i)=0 mod Theta}; it has d-1 constant directions but index T.
    A = sp.Matrix([[T] + [1] * d])
    cols = []
    for i in range(d - 1):
        u = sp.zeros(d, 1)
        u[i] = 1
        u[d - 1] = -1
        cols.append(u)
    last = sp.zeros(d, 1)
    last[d - 1] = T
    cols.append(last)
    U = sp.Matrix.hstack(*cols)
    x = sp.Matrix([[-sp.cancel(sum(U[:, j])) / T for j in range(d)]])
    C = x.col_join(U)
    assert A * C == sp.zeros(1, d)
    assert sp.expand(U.det()) in (T, -T)
    assert U.subs(T, 0).rank() == d - 1

    # Oversampling by small combinations cannot repair the missing invariant
    # factor: every maximal minor is still divisible by Theta.
    W = sp.eye(d).row_join(sp.ones(d, 1)).row_join(
        sp.Matrix([[(i + 1) % 3 - 1 for i in range(d)]]).T)
    wide = U * W
    minors = [poly(wide[:, I].det(method="berkowitz"))
              for I in combinations(range(wide.cols), d)]
    assert all(sp.rem(f, poly(T)).is_zero for f in minors)
    return d, len(minors)


def hermite_packet():
    columns = sorted(((i, j) for i in range(3) for j in range(3)),
                     key=lambda c: float(c[0] + c[1] * A2))
    rows = [(n, t) for n in range(2) for t in range(2)]
    A = sp.Matrix([[(i + j * A2)**t * 2**(i * n) * T**(j * n)
                    for i, j in columns] for n, t in rows])
    B, E = list(range(4)), list(range(4, 9))
    AB, AE = A[:, B], A[:, E]
    D = poly(AB.det(method="berkowitz"))

    # The determinantal divisor is already 1: these two chart minors are
    # coprime.  Thus a primitive kernel basis has free-block determinant D.
    D2 = poly(A[:, [0, 1, 2, 4]].det(method="berkowitz"))
    assert sp.gcd(D, D2).degree() == 0
    delta = sp.Poly(1, T, extension=A2)

    H = AB.adjugate(method="berkowitz") * AE
    tau = canon(sp.solve(D.as_expr(), T)[0])
    ABtau = AB.applyfunc(lambda z: canon(z.subs(T, tau)))
    Atau = A.applyfunc(lambda z: canon(z.subs(T, tau)))
    Htau = H.applyfunc(lambda z: canon(z.subs(T, tau)))
    assert (ABtau.rank(), Atau.rank(), Htau.rank()) == (3, 4, 1)

    # Pick a nonzero row ell of H(tau).  Four constant columns span ker(ell),
    # and the fifth is D e_p.  This is an exact basis of the congruence module
    # H u = 0 mod D.
    ell = next(sp.Matrix([list(Htau.row(i))]) for i in range(Htau.rows)
               if any(Htau[i, j] != 0 for j in range(Htau.cols)))
    p = next(j for j in range(ell.cols) if ell[0, j] != 0)
    ucols = []
    for i in range(ell.cols):
        if i == p:
            continue
        u = sp.zeros(ell.cols, 1)
        u[i] = 1
        u[p] = canon(-ell[0, i] / ell[0, p])
        ucols.append(u)
    u = sp.zeros(ell.cols, 1)
    u[p] = D.as_expr()
    ucols.append(u)
    U = sp.Matrix.hstack(*ucols)
    HU = H * U
    Q = HU.applyfunc(lambda z: sp.exquo(poly(z), D).as_expr())
    C = (-Q).col_join(U)
    assert (A * C).applyfunc(sp.expand) == sp.zeros(A.rows, len(E))
    detU = poly(U.det(method="berkowitz"))
    assert sp.exquo(detU, D).degree() == 0
    assert U.subs(T, tau).rank() == len(E) - 1

    # Pluecker normalization on the chosen chart: det(U)=unit*D/delta.
    assert poly(detU.as_expr() * delta.as_expr()).monic() == D.monic()
    return columns, D.as_expr(), tau, p, detU.as_expr()


def pluecker_and_residual_formula_toy():
    # A non-primitive row makes the division by Delta_N(A) visible.
    A = sp.Matrix([[T**2, T, 0]])
    # Primitive kernel basis; columns (-1,T,0) and (0,0,1).
    C = sp.Matrix([[-1, 0], [T, 0], [0, 1]])
    assert A * C == sp.zeros(1, 2)
    delta1 = poly(T)
    B = [1]
    E = [0, 2]
    assert poly(C[E, :].det()).monic() == \
        poly(A[:, B].det() / T).monic()

    v = sp.Matrix([[0, 0, T]])
    residual = v * C
    residual_gcd = sp.gcd(poly(residual[0, 0]),
                          poly(residual[0, 1])).monic()
    augmented = A.col_join(v)
    maximal = [poly(augmented[:, I].det(method="berkowitz"))
               for I in combinations(range(3), 2)]
    delta2 = maximal[0]
    for f in maximal[1:]:
        delta2 = sp.gcd(delta2, f)
    assert residual_gcd == poly(delta2.as_expr() / delta1.as_expr()).monic()
    return delta1.as_expr(), delta2.as_expr(), residual_gcd.as_expr()


def main():
    generic = generic_congruence_example()
    hermite = hermite_packet()
    residual = pluecker_and_residual_formula_toy()
    print("short-kernel saturation audit: PASS")
    print("generic (rank, oversampled maximal minors):", generic)
    print("Hermite (columns, D, root, pivot, det U):", hermite)
    print("determinantal-divisor toy (Delta_N, Delta_N+1, gcd):", residual)


if __name__ == "__main__":
    main()
