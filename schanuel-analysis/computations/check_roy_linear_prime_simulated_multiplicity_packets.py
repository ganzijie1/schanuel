#!/usr/bin/env python3
"""Exact audit of Weyl--Spencer cells as simulated-multiplicity packets."""

from itertools import product
from math import gcd
from pathlib import Path

import sympy as sp
from sympy.matrices.normalforms import smith_normal_form
from sympy.polys.domains import ZZ


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "ROY-LINEAR-PRIME-SIMULATED-MULTIPLICITY-PACKET-AUDIT.md"
X, Z, W = sp.symbols("X Z W")


def dzw(f):
    return sp.expand(sp.diff(f, Z) + W * sp.diff(f, W))


def dzw_power(f, k):
    for _ in range(k):
        f = dzw(f)
    return sp.expand(f)


def roles(P, cm, wm, n, k, a):
    f = dzw_power(sp.diff(P, Z, a), k).subs({Z: cm * X, W: wm})
    r = sp.expand(sp.diff(X**n * f, X))
    s = sp.expand(X**n * sp.diff(f, X))
    c = sp.expand(n * X ** (n - 1) * f) if n else sp.Integer(0)
    return r, s, c


def coeff_column(f, degree):
    p = sp.Poly(sp.expand(f), X)
    return sp.Matrix([p.coeff_monomial(X**j) for j in range(degree + 1)])


def prefix_incidence(t):
    d2 = sp.zeros(3 * t, t)
    for j in range(t):
        d2[3 * j, j] = 1
        d2[3 * j + 1, j] = -1
        d2[3 * j + 2, j] = -1
    return d2


def adapted_basis(t):
    one = sp.Matrix([[1, 0, 0], [-1, 1, 0], [-1, 0, 1]])
    return sp.diag(*([one] * t))


def check_all_prefix_label_data():
    for t in range(1, 13):
        d2 = prefix_incidence(t)
        snf = smith_normal_form(d2, domain=ZZ)
        factors = [
            abs(int(snf[j, j]))
            for j in range(min(snf.shape))
            if snf[j, j]
        ]
        assert factors == [1] * t
        assert d2.rank() == t

        basis = adapted_basis(t)
        coordinates = basis.inv() * d2
        expected = sp.zeros(3 * t, t)
        for j in range(t):
            expected[3 * j, j] = 1
        assert coordinates == expected
        assert basis.det() == 1

        # This raw Euclidean Gram is nonzero but is not the based Smith
        # determinant and must not be counted as 3-adic multiplicity.
        gram = d2.T * d2
        assert gram == 3 * sp.eye(t)
        assert gram.det() == 3**t


def check_actual_endpoint_annihilation():
    P = Z**3 * W + 2 * Z**2 * W**2 + Z * W + 3 * W + 1
    labels = list(product(range(5), range(4), range(4)))
    degree = 7
    endpoint_columns = []
    for n, k, a in labels:
        packet = roles(P, 2, 6, n, k, a)
        assert sp.expand(packet[0] - packet[1] - packet[2]) == 0
        endpoint_columns.extend(coeff_column(f, degree) for f in packet)

    epsilon = sp.Matrix.hstack(*endpoint_columns)
    d2 = prefix_incidence(len(labels))
    packet_endpoint = epsilon * d2
    assert packet_endpoint == sp.zeros(degree + 1, len(labels))
    assert packet_endpoint.rank() == 0

    # In adapted coordinates the boundary column vanishes while the two
    # companion roles remain as endpoint columns.
    transformed = epsilon * adapted_basis(len(labels))
    for j in range(len(labels)):
        assert transformed[:, 3 * j] == sp.zeros(degree + 1, 1)


def check_nonzero_role_obstruction():
    r, s, c = roles(Z, 1, 3, 1, 0, 1)
    values = tuple(f.subs(X, 2) for f in (r, s, c))
    assert values == (1, 0, 1)
    assert values[0] - values[1] - values[2] == 0
    assert values[0] != 0 and values[2] != 0


def check_same_a_is_unchanged_but_trivial():
    # A sample endpoint whose constant intersection is 3 Z E.  Appending
    # complete packet columns appends zeros and changes neither its image nor
    # its oriented constant ideal.
    phi = sp.diag(3, 5, 7)
    packet_zeros = sp.zeros(3, 9)
    augmented = phi.row_join(packet_zeros)
    assert augmented[:, :3] == phi
    assert augmented[:, 3:] == packet_zeros
    a_before = gcd(*[abs(int(x)) for x in phi[0, :]])
    a_after = gcd(*[abs(int(x)) for x in augmented[0, :]])
    assert a_before == a_after == 3

    # A unimodular target shear fixing the constant vector preserves a.
    shear = sp.Matrix([[1, 0, 0], [0, 1, 0], [0, 4, 1]])
    assert shear.det() == 1 and shear[:, 0] == sp.Matrix([1, 0, 0])
    returned = shear * augmented
    assert gcd(*[abs(int(x)) for x in returned[0, :]]) == 3
    assert returned[:, 3:] == sp.zeros(3, 9)


def main():
    check_all_prefix_label_data()
    check_actual_endpoint_annihilation()
    check_nonzero_role_obstruction()
    check_same_a_is_unchanged_but_trivial()

    text = REPORT.read_text(encoding="utf-8")
    for anchor in (
        "formal associated-graded label independence                 PROVED",
        "formal block-triangular cumulative determinant               UNIT",
        "active endpoint prefix nonvanishing                           FALSE",
        "primitive cells themselves simulate multiplicity              NO",
        "Masullo 940-page material                    EXCLUDED_FALSE_PROOF",
    ):
        assert anchor in text

    print("all prefix Smith factors: unit")
    print("all complete endpoint packet columns: zero")
    print("same-a return: preserved but arithmetically trivial")
    print("LINEAR_PRIME_SIMULATED_MULTIPLICITY_PACKET_AUDIT: PASS")


if __name__ == "__main__":
    main()
