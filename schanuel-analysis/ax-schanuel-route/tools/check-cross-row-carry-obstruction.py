#!/usr/bin/env python3
"""Exact audits for Note 1763's cross-row carry obstruction."""

from __future__ import annotations

from collections import Counter, defaultdict

import sympy as s


def check_adjacent_transfer_state():
    x, aa, dd, uu, vv = s.symbols("x aa dd uu vv")
    J = s.Matrix([[0, 1], [-1, 0]])
    Q = s.Matrix([[x+aa, uu], [vv, x+dd]])
    N = s.expand(Q.T*J*Q.subs(x, x+1))
    H = s.Matrix([[-vv, (aa-dd)/2], [(aa-dd)/2, uu]])
    lam = s.factor(Q.det()+x+(aa+dd)/2)
    assert all(s.factor(entry) == 0 for entry in (N-H-lam*J))

    p, q, n = s.symbols("p q n")
    delta = q-p
    substitutions = {
        uu: -1/delta,
        aa: -n+p/delta,
        dd: -((n+1)*q-n*p)/delta,
        vv: p*q/delta,
    }
    canonical_H = H.subs(substitutions).applyfunc(s.factor)
    assert s.factor(canonical_H.det()+s.Rational(1, 4)) == 0
    z = s.symbols("z")
    vector = s.Matrix([1, z])
    quadratic = s.factor((vector.T*canonical_H*vector)[0])
    assert s.factor(quadratic-(z-p)*(z-q)/(p-q)) == 0

    # As the two effective pivot weights vary, the leakage matrices span
    # all symmetric 2 by 2 matrices.  M_S=Phi_S(J) alone is not closed.
    leakage_vectors = []
    for pp, qq in ((0, 1), (0, 2), (1, 2)):
        matrix = canonical_H.subs({p: pp, q: qq})
        leakage_vectors.append(s.Matrix([matrix[0, 0],
                                         matrix[0, 1],
                                         matrix[1, 1]]))
    assert s.Matrix.hstack(*leakage_vectors).det() != 0


def check_minimal_cauchy_binet_cancellation():
    U, V, theta, r1, r2 = s.symbols("U V Theta r1 r2")
    matrix = s.Matrix([[r1, r1*U**2], [r2, r2*V]])
    determinant = s.factor(matrix.det())
    assert s.expand(determinant-r1*r2*(V-U**2)) == 0
    assert determinant != 0
    assert s.expand(determinant.subs({U: theta, V: theta**2})) == 0

    # Both Cauchy--Binet allocations have the same actual Theta weight two,
    # are individually nonzero, and have opposite signs.
    allocations = {(2, 0): -r1*r2, (0, 1): r1*r2}
    assert all(sum((1, 2)[j]*exponent for j, exponent in enumerate(key)) == 2
               for key in allocations)
    assert s.factor(sum(allocations.values())) == 0


def carry_fibres(layer_count):
    fibres = defaultdict(list)

    def visit(layer, digits):
        if layer > layer_count:
            weight = sum(j*digits[j-1] for j in range(1, layer_count+1))
            fibres[weight].append(tuple(digits))
            return
        for digit in range(3):
            visit(layer+1, digits+[digit])

    visit(1, [])
    return fibres


def check_carry_ledger(max_layers=8):
    first = carry_fibres(2)
    assert (2, 0) in first[2]
    assert (0, 1) in first[2]
    assert len(first[2]) == 2

    for layers in range(1, max_layers+1):
        fibres = carry_fibres(layers)
        assert sum(map(len, fibres.values())) == 3**layers
        assert set(fibres) == set(range(layers*(layers+1)+1))
        kernel_dimension = 3**layers-len(fibres)
        if layers == 1:
            assert kernel_dimension == 0
        else:
            assert kernel_dimension > 0


def check_economic_interval_schedule(max_r=80):
    for r in range(8, max_r+1):
        # Process every even-numbered row and reserve the following odd row
        # for its terminal pair.  Dropping one endpoint when r is odd makes
        # each processed interval pairable.  Pivot and interface labels are
        # then literally disjoint.
        processed_rows = r//2
        interval_width = r-(r % 2)
        eliminated_columns = processed_rows*interval_width
        eliminated_pairs = eliminated_columns//2
        assert interval_width % 2 == 0
        assert eliminated_pairs >= (r-1)*(r-1)//4

        processed = {(i, 2*j)
                     for j in range(processed_rows)
                     for i in range(interval_width)}
        reserved_rows = [{(i, 2*j+1) for i in range(r)}
                         for j in range(processed_rows)]
        assert all(processed.isdisjoint(row) for row in reserved_rows)
        # After s processed intervals Note 1760 leaves r-s candidates, and
        # here s never reaches r.
        assert all(r-s > 0 for s in range(1, processed_rows+1))


def check_scalar_degree_is_not_injective(max_layers=10):
    for layers in range(2, max_layers+1):
        counts = Counter()
        for weight, vectors in carry_fibres(layers).items():
            counts[weight] = len(vectors)
        assert max(counts.values()) >= 2
        # Total scalar degree has only O(s^2) values, versus 3^s refined
        # layer channels before diagonal specialization.
        assert len(counts) == layers*(layers+1)+1


if __name__ == "__main__":
    check_adjacent_transfer_state()
    check_minimal_cauchy_binet_cancellation()
    check_carry_ledger()
    check_economic_interval_schedule()
    check_scalar_degree_is_not_injective()
    print("PASS: rowwise ECT schedule retains Theta(r^2) pivot depth")
    print("COUNTEREXAMPLE: V-U^2 dies under U=Theta, V=Theta^2")
    print("FIRST CARRY: row-1 quadratic and row-2 linear channels both weigh 2")
    print("SYMMETRIC SPLIT: its leakage spans Sym_2; Note 1764 gives a better rank-one regrouping")
    print("NEEDED: rank-one boundary orientation plus carry control")
