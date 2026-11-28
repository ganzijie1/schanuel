from fractions import Fraction
from math import gcd
from pathlib import Path

import sympy as sp


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "T4-R2-ADAPTIVE-ROY-ROW-ESCAPE-AUDIT.md"


def matrix_rank(rows):
    return sp.Matrix(rows).rank()


def check_sharp_dimension_theorem():
    # Positive sharp case: n=8, rank(E)=4, codim(S)=3.  Every such S has
    # nonzero image; this example attains the lower bound R-C=1.
    n = 8
    E = sp.Matrix.hstack(*[sp.eye(n).col(i) for i in range(4)]).T
    # S is spanned by e_3,...,e_7 (zero based): dimension 5, codimension 3.
    S = sp.Matrix.hstack(*[sp.eye(n).col(i) for i in range(3, 8)])
    R = E.rank()
    C = n - S.rank()
    image_rank = (E * S).rank()
    assert (R, C, image_rank) == (4, 3, 1)
    assert image_rank == R - C

    # Sharp negative case R=C: choose S inside ker(E).
    E_negative = sp.Matrix.hstack(*[sp.eye(n).col(i) for i in range(3)]).T
    S_negative = sp.Matrix.hstack(*[sp.eye(n).col(i) for i in range(3, 8)])
    assert E_negative.rank() == 3
    assert n - S_negative.rank() == 3
    assert (E_negative * S_negative).rank() == 0

    # A prescribed scalar row fails as soon as one uncontrolled dimension is
    # allowed, regardless of the ambient dimension.
    ev = sp.Matrix([[1] + [0] * (n - 1)])
    scalar_kernel = sp.Matrix.hstack(*[sp.eye(n).col(i) for i in range(1, n)])
    assert ev.rank() == 1
    assert n - scalar_kernel.rank() == 1
    assert (ev * scalar_kernel).rank() == 0


def primitive_part(vector):
    content = 0
    for value in vector:
        content = gcd(content, abs(value))
    assert content > 0
    return tuple(value // content for value in vector)


def check_primitive_reduction():
    x = (0, 6, -9)
    z = primitive_part(x)
    ev = (0, 1, 0)
    assert z == (0, 2, -3)
    assert sum(a * b for a, b in zip(ev, x)) != 0
    assert sum(a * b for a, b in zip(ev, z)) != 0
    # Division by the content contracts every balanced gauge.
    assert max(map(abs, z)) <= max(map(abs, x))


def multiply_w_minus_three(q, A, B_minus_one):
    width = A + 1
    p = [0] * ((B_minus_one + 2) * width)
    for j in range(B_minus_one + 1):
        for i in range(width):
            value = q[j * width + i]
            p[j * width + i] -= 3 * value
            p[(j + 1) * width + i] += value
    return p


def evaluate_w(vector, A, B, w):
    width = A + 1
    return [
        sum(vector[j * width + i] * (w**j) for j in range(B + 1))
        for i in range(width)
    ]


def check_exact_kernel_family():
    A, B = 2, 3
    q = [1, -2, 3, 4, 0, -1, 2, 5, -3]  # degrees <=(A,B-1)
    p = multiply_w_minus_three(q, A, B - 1)
    assert any(p)
    assert evaluate_w(p, A, B, 3) == [0] * (A + 1)
    ambient_dimension = (A + 1) * (B + 1)
    ideal_dimension = (A + 1) * B
    assert ambient_dimension - ideal_dimension == A + 1


def check_exponent_ledgers():
    # Existing one-log fixed-c=3 route.
    ambient_1 = Fraction(9, 5)
    exceptional_1 = Fraction(17, 10)
    fixed_return_rank_1 = Fraction(6, 5)
    scalar_rank_power = Fraction(0, 1)
    assert scalar_rank_power < fixed_return_rank_1 < exceptional_1 < ambient_1

    # Reoptimized R2 route.
    a = Fraction(1, 1)
    b = Fraction(7, 15)
    d = Fraction(1, 1)
    u = Fraction(17, 15)
    ambient_2 = 2 * a + 2 * b
    exceptional_2 = 3 * u - d
    triple_packet = 2 * a + b
    assert ambient_2 == Fraction(44, 15)
    assert exceptional_2 == Fraction(36, 15)
    assert triple_packet == Fraction(37, 15)
    assert ambient_2 - exceptional_2 == Fraction(8, 15)
    assert triple_packet - exceptional_2 == Fraction(1, 15)


def report_contract():
    text = REPORT.read_text(encoding="utf-8")
    required = [
        "GENERAL_PACKET_ESCAPE_THRESHOLD                         R>C",
        "GENERAL_PACKET_IMAGE_LOWER_BOUND                        dim E(S)>=R-C",
        "FIXED_SINGLE_ROW_THRESHOLD                              C<1",
        "CURRENT_FIXED_ROW_THRESHOLD                             FAILS",
        "ONELOG_EXACT_KERNEL_FAMILY_COMPATIBLE_WITH_ALL_BOUNDS    TRUE",
        "R2_TRIPLE_PACKET_FORMAL_THRESHOLD                        37/15>36/15",
        "R2_SPECIFIED_DROC_ROW_SURVIVES_FROM_PACKET_RANK           FALSE",
        "ADAPTIVE_CHOICE_WITHIN_PREDECLARED_PACKET_NONCIRCULAR     TRUE",
        "P(Z,W)=(W-3)Q(Z,W)",
        "FixedRoyRowTransversality(N)",
        "SCHANUEL_PROVED                                           FALSE",
    ]
    for marker in required:
        assert marker in text, marker


if __name__ == "__main__":
    check_sharp_dimension_theorem()
    check_primitive_reduction()
    check_exact_kernel_family()
    check_exponent_ledgers()
    report_contract()
    print("T4-R2 AdaptiveRoyRowEscape audit: PASS")
    print("FIXED_SCALAR_DIMENSION_THRESHOLD=C<1")
    print("ONELOG_FIXED_C3_THRESHOLD=FAIL")
    print("R2_PREDECLARED_PACKET_MARGIN=1/15_CONDITIONAL")
    print("SPECIFIED_DROC_ROW_FROM_PACKET_RANK=NOT_IMPLIED")
