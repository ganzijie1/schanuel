"""Owner-preserving rank-one non-split returned-conormal extension."""

import math
import sys
from pathlib import Path

import sympy as sp
from sympy.matrices.normalforms import smith_normal_form
from sympy.polys.domains import ZZ

sys.path.insert(0, str(Path(__file__).resolve().parent))
from check_t4_r2_h3_normalized_evaluation_compatible_ski import prolongation  # noqa: E402


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "T4-R2-H3-NONSPLIT-RETURNED-CONORMAL-EXTENSION-AUDIT.md"


def nonzero_smith_factors(matrix: sp.Matrix) -> tuple[int, ...]:
    normal = smith_normal_form(matrix, domain=ZZ)
    return tuple(
        abs(int(normal[i, i]))
        for i in range(min(normal.shape))
        if normal[i, i]
    )


def check_nonsplit_returned_conormal_extension() -> None:
    j1 = prolongation({(0, 0): 0, (1, 0): 3, (2, 0): 7})
    j2 = prolongation({(0, 0): 0, (0, 1): 3, (0, 2): 7})
    j = j1.row_join(j2)
    h = sp.Matrix([[1, 2, -3, 0, -2, 2]])
    delta = h * j
    content = math.gcd(*(abs(int(value)) for value in delta if value))
    assert content == 1
    delta_primitive = delta.applyfunc(lambda value: int(value) // content)

    # delta*a=-1 using the entries 6 and 5.
    bezout = sp.zeros(12, 1)
    bezout[0, 0] = -1
    bezout[6, 0] = 1
    assert delta_primitive * bezout == sp.Matrix([[-1]])

    owner = sp.zeros(6, 1)
    owner[0, 0] = 1
    x = content * owner + j * bezout
    c_return = -delta_primitive
    assert x == sp.Matrix([1, -3, 3, -7, 0, 7])
    assert h * x == sp.zeros(1, 1)

    extended = j.row_join(x).col_join(c_return.row_join(sp.zeros(1, 1)))
    epsilon = h.row_join(sp.Matrix([[content]]))
    assert epsilon * extended == sp.zeros(1, 13)
    assert epsilon[0, 0] == 1

    # Explicit integral reduction U D V = diag(J,1), fixing the owner E.
    v1 = sp.eye(13)
    for index in range(12):
        v1[index, 12] = -bezout[index, 0]

    u1 = sp.eye(7)
    u1[0, 6] = content
    u2 = sp.eye(7)
    for index in range(1, 6):
        u2[0, index] = h[0, index]

    v2 = sp.eye(13)
    for index in range(12):
        v2[12, index] = c_return[0, index]
    u3 = sp.eye(7)
    u3[6, 6] = -1

    u = u3 * u2 * u1
    v = v1 * v2
    stabilized = j.row_join(sp.zeros(6, 1)).col_join(
        sp.zeros(1, 12).row_join(sp.ones(1, 1))
    )
    assert u * extended * v == stabilized
    assert abs(int(u.det())) == 1
    assert abs(int(v.det())) == 1

    owner_extended = sp.zeros(7, 1)
    owner_extended[0, 0] = 1
    assert u * owner_extended == owner_extended
    original_evaluation = sp.Matrix([[1, 0, 0, 0, 0, 0, 0]])
    assert epsilon * u.inv() == original_evaluation

    original_factors = nonzero_smith_factors(j)
    extended_factors = nonzero_smith_factors(extended)
    assert original_factors == (1, 1, 3, 18, 18)
    assert extended_factors == (1, 1, 1, 3, 18, 18)
    assert extended_factors[1:] == original_factors

    # Exact finite height ledger.
    assert sum(abs(int(value)) for value in delta) == 35
    assert sum(abs(int(value)) for value in bezout) == 2
    assert sum(abs(int(value)) for value in x) == 21
    assert sum(abs(int(value)) for value in c_return) == 35
    assert sum(abs(int(value)) for value in epsilon) == 11

    # Content d is a cocycle-weight cost, not determinant torsion.  These
    # rank-one models have delta=d and verify that q=d is minimal while the
    # extension still adds only one unit Smith factor.
    for defect_content in range(2, 8):
        toy_j = sp.Matrix([[0], [defect_content]])
        toy_h = sp.Matrix([[1, 1]])
        toy_owner = sp.Matrix([1, 0])
        toy_a = sp.Matrix([-1])
        toy_x = defect_content * toy_owner + toy_j * toy_a
        toy_c = sp.Matrix([[-1]])
        toy_d = toy_j.row_join(toy_x).col_join(toy_c.row_join(sp.zeros(1, 1)))
        toy_epsilon = toy_h.row_join(sp.Matrix([[defect_content]]))
        assert toy_epsilon * toy_d == sp.zeros(1, 2)
        assert nonzero_smith_factors(toy_j) == (defect_content,)
        assert nonzero_smith_factors(toy_d) == (1, defect_content)
        assert all(q * toy_c != -toy_h * toy_j for q in range(1, defect_content))
        assert defect_content * toy_c == -toy_h * toy_j


def check_report_contract() -> None:
    text = REPORT.read_text(encoding="utf-8")
    required = (
        "FINITE_DUAL_COCYCLE                                  PROVED",
        "FINITE_OWNER_PRESERVATION                            PROVED",
        "FINITE_DETERMINANT_AND_SMITH_PRESERVATION             PROVED",
        "GENERAL_EXISTENCE_AS_ABSTRACT_ELEMENTARY_EXPANSION    PROVED",
        "GENERAL_SUBCRITICAL_BEZOUT_HEIGHT                     CLOSED_SEPARATELY",
        "ACTUAL_LABELLED_TOTALIZATION_REALIZATION              OPEN",
        "ACTUAL_ROY_SAME_OBJECT_ANALYTIC_ATTACHMENT            OPEN",
        "SCHANUEL_PROVED                                       FALSE",
    )
    for marker in required:
        assert marker in text, marker


def main() -> None:
    check_nonsplit_returned_conormal_extension()
    check_report_contract()

    print("R2_H3_NONSPLIT_RETURNED_CONORMAL_EXTENSION=PASS")
    print("DEFECT_CONTENT=1")
    print("BEZOUT_L1=2")
    print("RETURN_COLUMN_L1=21")
    print("RETURN_ROW_L1=35")
    print("DUAL_COCYCLE_L1=11")
    print("EXTRA_SMITH_FACTOR=1")
    print("OWNER_FIXED_EXACTLY=True")
    print("TORSION_COST=1")
    print("DEFECT_CONTENT_MODELS_CHECKED=2..7")
    print("GENERAL_SUBCRITICAL_BEZOUT_HEIGHT=CLOSED_BY_GROWTH_AUDIT")
    print("ACTUAL_LABELLED_REALIZATION=OPEN")
    print("SCHANUEL_PROVED=False")


if __name__ == "__main__":
    main()
