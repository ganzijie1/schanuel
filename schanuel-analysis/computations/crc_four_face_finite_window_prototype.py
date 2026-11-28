"""Exact four-face finite-window prototype for CommonRoyCertificate.

Two translated contractible channels produce lower/upper multiplier and
lower/upper jet faces after truncation.  Smith, evaluation, certificate, and
Gram data are all computed from the same endpoint matrix.
"""

from itertools import product
from math import gcd

import sympy as sp
from sympy.matrices.normalforms import smith_normal_form
from sympy.polys.domains import ZZ


WINDOW = tuple(product(range(2), repeat=2))
CHANNELS = ("multiplier", "jet")


def shifted(cell, channel, amount):
    m, j = cell
    return (m + amount, j) if channel == "multiplier" else (m, j + amount)


def smith_factors(matrix):
    normal = smith_normal_form(matrix, domain=ZZ)
    return [
        abs(int(normal[i, i]))
        for i in range(min(normal.rows, normal.cols))
        if normal[i, i] != 0
    ]


def determinantal_divisor(matrix):
    factors = smith_factors(matrix)
    result = 1
    for factor in factors:
        result *= factor
    return result


def main():
    # Each channel uses C1 indices -1,0,1 in its active direction and C0
    # indices 0,1,2.  The other direction remains 0,1.  d shifts +1 and h is
    # its integral inverse.  C0 also contains the primitive constant class.
    c1 = []
    c0_nonconstant = []
    for channel in CHANNELS:
        for passive in range(2):
            for active in (-1, 0, 1):
                cell = (active, passive) if channel == "multiplier" else (passive, active)
                c1.append((channel, cell))
            for active in (0, 1, 2):
                cell = (active, passive) if channel == "multiplier" else (passive, active)
                c0_nonconstant.append((channel, cell))

    c0 = [("constant", None)] + c0_nonconstant
    c0_index = {cell: i for i, cell in enumerate(c0)}
    c1_index = {cell: i for i, cell in enumerate(c1)}

    d = sp.zeros(len(c0), len(c1))
    h = sp.zeros(len(c1), len(c0))
    for source, (channel, cell) in enumerate(c1):
        target_cell = (channel, shifted(cell, channel, 1))
        target = c0_index[target_cell]
        d[target, source] = 1
        h[source, target] = 1

    pi = sp.zeros(len(c0), len(c0))
    pi[0, 0] = 1
    assert d * h + pi == sp.eye(len(c0))
    assert h * d == sp.eye(len(c1))

    c0_window = [("constant", None)] + [
        (channel, cell) for channel in CHANNELS for cell in WINDOW
    ]
    c1_window = [(channel, cell) for channel in CHANNELS for cell in WINDOW]
    i0 = sp.zeros(len(c0), len(c0_window))
    p0 = sp.zeros(len(c0_window), len(c0))
    i1 = sp.zeros(len(c1), len(c1_window))
    p1 = sp.zeros(len(c1_window), len(c1))
    for column, cell in enumerate(c0_window):
        row = c0_index[cell]
        i0[row, column] = 1
        p0[column, row] = 1
    for column, cell in enumerate(c1_window):
        row = c1_index[cell]
        i1[row, column] = 1
        p1[column, row] = 1
    q0 = i0 * p0
    q1 = i1 * p1

    d_t = p0 * d * i1
    h_t = p1 * h * i0
    pi_t = p0 * pi * i0
    eps0 = p0 * d * (sp.eye(len(c1)) - q1) * h * i0
    eps1 = p1 * h * (sp.eye(len(c0)) - q0) * d * i1

    assert d_t * h_t == sp.eye(len(c0_window)) - pi_t - eps0
    assert h_t * d_t == sp.eye(len(c1_window)) - eps1
    # The second escape term has the same sign in epsilon; flipping it breaks
    # the degree-one identity.
    assert h_t * d_t != sp.eye(len(c1_window)) + eps1

    support0 = [c0_window[i] for i in range(len(c0_window)) if eps0[i, i] != 0]
    support1 = [c1_window[i] for i in range(len(c1_window)) if eps1[i, i] != 0]
    expected0 = {
        ("multiplier", (0, 0)),
        ("multiplier", (0, 1)),
        ("jet", (0, 0)),
        ("jet", (1, 0)),
    }
    expected1 = {
        ("multiplier", (1, 0)),
        ("multiplier", (1, 1)),
        ("jet", (0, 1)),
        ("jet", (1, 1)),
    }
    assert set(support0) == expected0
    assert set(support1) == expected1
    face_operator = sp.diag(eps0, eps1)
    assert set(smith_factors(face_operator)) == {1}

    # Constant evaluation is a chain augmentation and kills all returned
    # nonconstant faces.
    evaluation = sp.zeros(1, len(c0_window))
    evaluation[0, 0] = 1
    assert evaluation * d_t == sp.zeros(1, len(c1_window))
    assert evaluation * eps0 == sp.zeros(1, len(c0_window))
    assert pi_t[:, 0] == sp.eye(len(c0_window), 1)[:, 0]

    # One CommonRoyCertificate endpoint matrix: two constant columns plus all
    # truncated boundary/source columns.  Zero upper-face columns stay in the
    # source and become syzygies; they are quotiented before the metric.
    phi = sp.zeros(len(c0_window), 2 + len(c1_window))
    phi[0, 0] = 2
    phi[0, 1] = 3
    phi[:, 2:] = d_t
    b = phi[1:, :]
    quotient_rank = phi.rank() - b.rank()
    certificate_generator = gcd(2, 3)
    certificate = sp.Matrix([-1, 1] + [0] * len(c1_window))
    assert quotient_rank == 1
    assert phi * certificate == sp.eye(len(c0_window), 1)[:, 0]
    assert evaluation * phi * certificate == sp.Matrix([1])

    # Smith is charged once on the adjacent endpoint pair A=[B;c].  The face
    # operator is unit, so multiplying a separate face determinant would be
    # redundant even though it happens to leave this example unchanged.
    active_rows = [0] + [i for i in range(1, len(c0_window)) if any(phi[i, j] for j in range(phi.cols))]
    a_matrix = phi[active_rows, :]
    b_matrix = a_matrix[1:, :]
    delta_a = determinantal_divisor(a_matrix)
    delta_b = determinantal_divisor(b_matrix)
    assert delta_a == delta_b == 1
    assert certificate_generator == delta_a // delta_b

    # The same A and B give the quotient Gram/Schur norm.
    gram_a = a_matrix * a_matrix.T
    gram_b = b_matrix * b_matrix.T
    covolume_squared = sp.Rational(certificate_generator**2) * gram_b.det() / gram_a.det()
    e = sp.zeros(a_matrix.rows, 1)
    e[0, 0] = 1
    minimum_norm_squared = (e.T * gram_a.inv() * e)[0]
    assert covolume_squared == minimum_norm_squared == sp.Rational(1, 13)

    print(
        {
            "ambient_chain_ranks_C1_C0_H0": [len(c1), len(c0), 1],
            "window_chain_ranks_C1_C0_H0": [len(c1_window), len(c0_window), 1],
            "truncated_d_rank": d_t.rank(),
            "four_faces": {
                "lower_multiplier": 2,
                "upper_multiplier": 2,
                "lower_jet": 2,
                "upper_jet": 2,
            },
            "finite_window_identity_exact": True,
            "correct_escape_signs": True,
            "constant_class_primitive": True,
            "evaluation_augmentation": True,
            "face_nonzero_smith_factors": [1],
            "smith_charged_once": True,
            "crc_quotient_rank": quotient_rank,
            "crc_positive_generator": certificate_generator,
            "same_object_covolume_squared": covolume_squared,
            "same_object_minimum_norm_squared": minimum_norm_squared,
            "all_checks_exact": True,
        }
    )


if __name__ == "__main__":
    main()
