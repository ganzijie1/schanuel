"""Low-memory exact checker for the AFREC split-kernel common-bulk theorem."""

import itertools
import math
from pathlib import Path

import sympy as sp
from sympy.matrices.normalforms import smith_normal_form
from sympy.polys.domains import ZZ


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "AFREC-SPLIT-KERNEL-COMMON-BULK-THEOREM.md"


def falling(x, k):
    value = 1
    for i in range(k):
        value *= x - i
    return value


def pascal_packet(q, J, shift):
    return sp.Matrix([[falling(shift + j, k) for j in range(J + 1)]
                      for k in range(q + 1)])


def nonzero_smith_diagonal(matrix):
    diagonal = smith_normal_form(matrix, domain=ZZ)
    return [abs(int(diagonal[i, i]))
            for i in range(min(diagonal.rows, diagonal.cols))
            if diagonal[i, i] != 0]


def maximal_content(matrix, rank):
    values = []
    for rows in itertools.combinations(range(matrix.rows), rank):
        for cols in itertools.combinations(range(matrix.cols), rank):
            determinant = int(matrix.extract(rows, cols).det())
            if determinant:
                values.append(abs(determinant))
    return math.gcd(*values)


def finite_difference_vector(J, q, start):
    vector = [0] * (J + 1)
    for i in range(q + 2):
        vector[start + i] = (-1) ** (q + 1 - i) * math.comb(q + 1, i)
    return sp.Matrix(vector)


def check_packet(q, J, shift):
    packet = pascal_packet(q, J, shift)
    factorials = [math.factorial(k) for k in range(q + 1)]
    pivot = packet[:, :q + 1]
    assert abs(int(pivot.det())) == math.prod(factorials)
    assert nonzero_smith_diagonal(packet) == factorials

    syzygies = [finite_difference_vector(J, q, j)
                for j in range(J - q)]
    for vector in syzygies:
        assert packet * vector == sp.zeros(q + 1, 1)

    source_change = sp.eye(J + 1)
    for offset, vector in enumerate(syzygies):
        source_change[:, q + 1 + offset] = vector
    assert int(source_change.det()) == 1
    expected = packet[:, :q + 1].row_join(sp.zeros(q + 1, J - q))
    assert packet * source_change == expected
    if J > q:
        assert len(packet.nullspace()) == J - q
    else:
        assert not packet.nullspace()
    return packet, factorials


def check_augmented(packet, factorials, a, lam):
    q1, source_rank = packet.shape
    lam_row = sp.Matrix([lam])
    top = sp.Matrix([[a] + list(lam_row * packet)])
    augmented = top.col_join(sp.zeros(q1, 1).row_join(packet))
    boundary = sp.zeros(q1, 1).row_join(packet)

    shear = sp.eye(q1 + 1)
    for j, value in enumerate(lam):
        shear[0, j + 1] = -value
    diagonal_form = sp.zeros(q1 + 1, source_rank + 1)
    diagonal_form[0, 0] = a
    diagonal_form[1:, 1:] = packet
    assert int(shear.det()) == 1
    assert shear * augmented == diagonal_form

    common = math.prod(factorials)
    assert maximal_content(boundary, q1) == common
    assert maximal_content(augmented, q1 + 1) == abs(a) * common
    assert abs(int(boundary[:, 1:q1 + 1].det())) == common
    assert abs(int(augmented[:, :q1 + 1].det())) == abs(a) * common

    if a % factorials[-1] == 0:
        assert nonzero_smith_diagonal(augmented) == factorials + [abs(a)]

    # Gram-volume identity: squared volumes are determinants of Gram matrices.
    b_pivot = boundary[:, 1:q1 + 1]
    m_pivot = augmented[:, :q1 + 1]
    b_volume_sq = int((b_pivot.T * b_pivot).det())
    m_volume_sq = int((m_pivot.T * m_pivot).det())
    assert m_volume_sq == a * a * b_volume_sq


def check_returned_boundary_growth():
    for prime in (2, 3, 5):
        for n in range(2, 7):
            boundary = sp.Matrix([[prime, prime ** n]])
            augmented = sp.Matrix([[1, 0], [prime, prime ** n]])
            kernel_vector = sp.Matrix([prime ** (n - 1), -1])
            assert boundary * kernel_vector == sp.zeros(1, 1)
            assert kernel_vector[0] == prime ** (n - 1)
            ratio = maximal_content(augmented, 2) // maximal_content(boundary, 1)
            assert ratio == prime ** (n - 1)


def check_report_scope():
    text = REPORT.read_text(encoding="utf-8")
    required = [
        "SPLIT-KERNEL COMMON-BULK THEOREM                    PROVED",
        "SPECIALIZED LINEAR SYZYGIES FOR P_(q,J,s)           PROVED ALL RANKS",
        "ACTUAL ROY SKI WITH SUBCRITICAL |aD|                 OPEN",
        "FINITE-CUTOFF FREA                                   OPEN",
        "SCHANUEL                                             NOT CLAIMED",
    ]
    for token in required:
        assert token in text


def main():
    for q in range(0, 6):
        for extra in range(0, 5):
            J = q + extra
            for shift in range(0, 4):
                packet, factorials = check_packet(q, J, shift)
                a = math.factorial(q + 1)
                lam = [(-1) ** i * (i + shift + 1) for i in range(q + 1)]
                check_augmented(packet, factorials, a, lam)
    check_returned_boundary_growth()
    check_report_scope()
    print("AFREC split-kernel common-bulk checker: PASS")


if __name__ == "__main__":
    main()
