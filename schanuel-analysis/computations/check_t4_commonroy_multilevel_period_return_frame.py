"""Exact checks for the CommonRoy multilevel period-return frame audit."""

from math import log
from pathlib import Path
import sys

import sympy as sp

sys.path.insert(0, str(Path(__file__).resolve().parent))
from check_t4_growing_level_top_smith_rankone import (  # noqa: E402
    column_hnf_basis,
    origin_matrix,
    read_on_kernel,
    saturated_kernel_rows,
    specialization_rows,
)


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "T4-COMMONROY-MULTILEVEL-PERIOD-RETURN-FRAME-AUDIT.md"


def return_data(A: int, B: int, T: int, c: int):
    kernel = saturated_kernel_rows(origin_matrix(A, B, T))
    raw = read_on_kernel(specialization_rows(A, B, c), kernel)
    r = sp.Matrix(raw)
    h = column_hnf_basis(raw, A + 1)
    s = h.inv() * r
    assert all(x.q == 1 for x in s)
    assert abs(int(h.det())) > 0
    return sp.Matrix(kernel), r, h, s


def check_normalization_and_sign() -> None:
    # The audited small case has the exact |c-1|^T indices.
    expected = {3: 2**5, 9: 8**5, 81: 80**5}
    for c, index in expected.items():
        _, r, h, s = return_data(2, 2, 5, c)
        assert abs(int(h.det())) == index
        assert abs(sp.factor(h.inv().det())) == sp.Rational(1, index)
        # H^{-1}R is an integral primitive map onto Z^q.
        minors = []
        for columns in __import__("itertools").combinations(range(s.cols), s.rows):
            minors.append(abs(int(s[:, columns].det())))
        assert sp.gcd_list(minors) == 1
        assert h * s == r

    # For degree=-log(covol), a positive sublattice index is a loss.
    d = sp.Symbol("D", positive=True)
    degree_p = sp.Symbol("degree_P", real=True)
    assert sp.simplify((degree_p - sp.log(d)) - degree_p) == -sp.log(d)


def check_non_nesting() -> None:
    _, _, h3, _ = return_data(3, 6, 6, 3)
    _, _, h9, _ = return_data(3, 6, 6, 9)
    _, _, h81, _ = return_data(3, 6, 6, 81)
    t39 = h3.inv() * h9
    t981 = h9.inv() * h81
    assert t39[3, 0] == sp.Rational(67, 2)
    assert t981[1, 0] == sp.Rational(-115, 8)
    assert any(x.q != 1 for x in t39)
    assert any(x.q != 1 for x in t981)


def check_direct_sum_rank_and_vandermonde() -> None:
    A, B, T = 2, 2, 5
    kernel = saturated_kernel_rows(origin_matrix(A, B, T))
    blocks = [
        sp.Matrix(read_on_kernel(specialization_rows(A, B, c), kernel))
        for c in (3, 9)
    ]
    diagonal = sp.Matrix.vstack(*blocks)
    assert diagonal.rank() <= len(kernel) == 4
    assert sum(block.rank() for block in blocks) == 6
    assert diagonal.rank() < sum(block.rank() for block in blocks)

    # det(V tensor I_q)=det(V)^q for a square (B+1)-level evaluation.
    q = A + 1
    levels = [3, 9, 27]
    v = sp.Matrix([[c**j for j in range(B + 1)] for c in levels])
    kron = sp.kronecker_product(v, sp.eye(q))
    vandermonde = sp.prod(
        levels[s] - levels[r]
        for r in range(len(levels))
        for s in range(r + 1, len(levels))
    )
    assert abs(int(v.det())) == vandermonde
    assert abs(int(kron.det())) == vandermonde**q

    # Exact leading sum in log(3^s-3^r): sum_(r<s) s = L(L+1)(L-1)/3.
    for length in range(2, 9):
        lhs = sum(s - 1 for s in range(2, length + 1) for _r in range(1, s))
        # The loop above is sum (s-1)^2, not the needed weighted sum.
        assert lhs == sum((s - 1) ** 2 for s in range(2, length + 1))
        weighted = sum(s * (s - 1) for s in range(2, length + 1))
        assert weighted == length * (length + 1) * (length - 1) // 3

    # The residual sum log(1-3^(r-s)) is O(L), numerically bounded here.
    for length in range(2, 30):
        residual = sum(
            log(1 - 3 ** (r - s))
            for r in range(1, length)
            for s in range(r + 1, length + 1)
        )
        assert abs(residual) < length


def check_canonical_gram_counterexample() -> None:
    A, B, T = 2, 2, 5
    kernel = saturated_kernel_rows(origin_matrix(A, B, T))
    k = sp.Matrix(kernel)
    source_metric = k * k.T
    frames = []
    expected_det = {
        3: sp.Rational(2137, 363132),
        9: sp.Rational(15823, 363132),
        81: sp.Rational(1196551, 363132),
    }
    for c in (3, 9, 81):
        raw = read_on_kernel(specialization_rows(A, B, c), kernel)
        r = sp.Matrix(raw)
        h = column_hnf_basis(raw, A + 1)
        s = h.inv() * r
        f = sp.simplify(s * source_metric.inv() * s.T)
        assert sp.factor(f.det()) == expected_det[c]
        frames.append(f)

    traceless_columns = []
    for f in frames:
        traceless_columns.append(
            sp.Matrix(
                [f[0, 1], f[0, 2], f[1, 2], f[0, 0] - f[1, 1], f[0, 0] - f[2, 2]]
            )
        )
    tight_system = sp.Matrix.hstack(*traceless_columns)
    assert tight_system.rank() == 3
    assert tight_system.nullspace() == []

    equal_frame = sum(frames, sp.zeros(A + 1))
    eigenvalues = sorted(
        float(sp.re(v))
        for v in sp.nroots(equal_frame.charpoly().as_expr(), n=30, maxsteps=1000)
    )
    assert eigenvalues[0] > 0
    assert eigenvalues[-1] / eigenvalues[0] > 2500


def check_report_contract() -> None:
    text = REPORT.read_text(encoding="utf-8")
    required = [
        "COMMONROY_THETA_TOWER_FRAME:                          NOT_CONSTRUCTED",
        "SMITH NORMALIZATION RETAINS ITS INDEX AS EXTRA GAIN:  FALSE",
        "SEPARATE LEVEL INDICES MULTIPLY ON THE DIAGONAL IMAGE: FALSE",
        "Theta(qL^3)",
        "does not prove that no differently metrized nearly-tight frame can ever",
        "SCHANUEL_PROVED:                                      FALSE",
    ]
    for marker in required:
        assert marker in text, marker


def main() -> None:
    check_normalization_and_sign()
    check_non_nesting()
    check_direct_sum_rank_and_vandermonde()
    check_canonical_gram_counterexample()
    check_report_contract()
    print("T4_COMMONROY_MULTILEVEL_PERIOD_RETURN_FRAME=PASS")
    print("NATURAL_COMMON_TARGET_INDEX_SIGN=LOSS")
    print("SMITH_NORMALIZATION_DETERMINANT_PAYBACK=PASS")
    print("GEOMETRIC_RETURN_LATTICES_NEST=FALSE")
    print("DIRECT_SUM_LEVEL_INDICES_MULTIPLY_AUTOMATICALLY=FALSE")
    print("CANONICAL_SMITH_NORMALIZED_TIGHT_FRAME=FALSE")
    print("COMMONROY_THETA_TOWER_FRAME=NOT_CONSTRUCTED")
    print("SCHANUEL_PROVED=FALSE")


if __name__ == "__main__":
    main()
