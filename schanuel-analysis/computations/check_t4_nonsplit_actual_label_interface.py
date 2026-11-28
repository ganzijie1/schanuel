"""Actual-label and metrized interface for the non-split stabilization."""

import sys
from pathlib import Path

import sympy as sp

sys.path.insert(0, str(Path(__file__).resolve().parent))
from check_t4_r2_h3_normalized_evaluation_compatible_ski import prolongation  # noqa: E402


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "T4-NONSPLIT-ACTUAL-LABEL-AND-METRIC-INTERFACE-AUDIT.md"


def check_nonsplit_actual_label_interface() -> None:
    j1 = prolongation({(0, 0): 0, (1, 0): 3, (2, 0): 7})
    j2 = prolongation({(0, 0): 0, (0, 1): 3, (0, 2): 7})
    j = j1.row_join(j2)
    h = sp.Matrix([[1, 2, -3, 0, -2, 2]])
    delta = h * j
    bezout = sp.zeros(12, 1)
    bezout[0, 0] = -1
    bezout[6, 0] = 1
    owner = sp.zeros(6, 1)
    owner[0, 0] = 1
    x = owner + j * bezout
    c_return = -delta
    extended = j.row_join(x).col_join(c_return.row_join(sp.zeros(1, 1)))

    # The explicit target reduction U from the non-split extension audit.
    u1 = sp.eye(7)
    u1[0, 6] = 1
    u2 = sp.eye(7)
    for index in range(1, 6):
        u2[0, index] = h[0, index]
    u3 = sp.eye(7)
    u3[6, 6] = -1
    u = u3 * u2 * u1

    inclusion = sp.zeros(7, 6)
    inclusion[:6, :6] = sp.eye(6)
    projection = sp.zeros(6, 7)
    projection[:6, :6] = sp.eye(6)
    relative_comparison = projection * u * inclusion
    expected = sp.eye(6)
    expected[0, :] = h
    assert relative_comparison == expected
    assert relative_comparison != sp.eye(6)
    assert (relative_comparison - sp.eye(6)).rank() == 1
    lowest_jet = sp.Matrix([[1, 0, 0, 0, 0, 0]])
    assert lowest_jet * relative_comparison == h
    assert relative_comparison * owner == owner

    # Existing actual source columns have constant-row gcd three.  The new
    # column X has primitive constant coordinate one and cannot be an integral
    # combination of those labelled columns.
    actual_constant_role_coefficients = (3, -9, 0, 0, -3, 9)
    assert sp.gcd_list(actual_constant_role_coefficients) == 3
    assert int(x[0, 0]) == 1
    assert int(x[0, 0]) % 3 != 0

    # Unimodular determinant data are preserved, but Euclidean metric data are
    # not.  Exact transport restores an isometry at the price of cross terms.
    euclidean_pullback = u.T * u
    assert euclidean_pullback.det() == 1
    assert euclidean_pullback != sp.eye(7)
    assert any(euclidean_pullback[i, j] for i in range(7) for j in range(7) if i != j)
    arbitrary_weights = sp.diag(2, 3, 5, 7, 11, 13, 17)
    transported = u.T * arbitrary_weights * u
    assert transported.det() == arbitrary_weights.det()
    assert transported != arbitrary_weights

    # The dual row is valid only on the enlarged endpoint.
    epsilon = h.row_join(sp.ones(1, 1))
    assert epsilon * extended == sp.zeros(1, 13)
    assert h * j != sp.zeros(1, 12)


def check_report_contract() -> None:
    text = REPORT.read_text(encoding="utf-8")
    required = (
        "EXISTING_ACTUAL_LABEL SUPPLIER                         ABSENT",
        "ABSOLUTE_BASED ELEMENTARY EXPANSION                    VALID",
        "AMBIENT-RELATIVE ELEMENTARY EXPANSION                  INVALID",
        "OWNER AND UNMETRIZED DETERMINANT                       PRESERVED",
        "STANDARD EUCLIDEAN METRIC                              NOT PRESERVED",
        "EXACT TRANSPORTED METRIC                               AVAILABLE",
        "ACTUAL T2 WEIGHTED SAME-OBJECT METRIC                  OPEN",
        "SCHANUEL_PROVED                                        FALSE",
    )
    for marker in required:
        assert marker in text, marker


def main() -> None:
    check_nonsplit_actual_label_interface()
    check_report_contract()

    print("T4_NONSPLIT_ACTUAL_LABEL_INTERFACE=PASS")
    print("EXISTING_ACTUAL_SOURCE_LABEL_SUPPLIER=False")
    print("ACTUAL_CONSTANT_IMAGE_INDEX=3")
    print("REQUIRED_NEW_COLUMN_CONSTANT_COORDINATE=1")
    print("AMBIENT_RELATIVE_COMPARISON_IS_IDENTITY=False")
    print("AMBIENT_RELATIVE_DEFECT_RANK=1")
    print("BASED_DETERMINANT_PRESERVED=True")
    print("STANDARD_EUCLIDEAN_METRIC_PRESERVED=False")
    print("EXACT_TRANSPORTED_METRIC_AVAILABLE=True")
    print("ACTUAL_WEIGHTED_SAME_OBJECT_CONSUMER=OPEN")
    print("SCHANUEL_PROVED=False")


if __name__ == "__main__":
    main()
