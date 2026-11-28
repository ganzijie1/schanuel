"""Exact checks for the period-return metric/operator-scaling audit."""

from pathlib import Path
import sys

import sympy as sp

sys.path.insert(0, str(Path(__file__).resolve().parent))
from check_t4_commonroy_multilevel_period_return_frame import (  # noqa: E402
    return_data,
)


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "T4-PERIOD-RETURN-METRIC-OPERATOR-SCALING-AUDIT.md"


def frame_matrices():
    frames = {}
    source_metric = None
    for c in (3, 9, 81):
        kernel, _raw, _hnf, primitive = return_data(2, 2, 5, c)
        metric = kernel * kernel.T
        if source_metric is None:
            source_metric = metric
        else:
            assert metric == source_metric
        frames[c] = sp.simplify(primitive * metric.inv() * primitive.T)
    return frames


def positive_definite_by_sylvester(matrix: sp.Matrix) -> bool:
    return all(matrix[:k, :k].det() > 0 for k in range(1, matrix.rows + 1))


def check_posthoc_tautology(frames) -> None:
    weights = {3: sp.Rational(2), 9: sp.Rational(3), 81: sp.Rational(5)}
    target = sum((weights[c] * frames[c] for c in frames), sp.zeros(3))
    assert positive_definite_by_sylvester(target)
    assert sum((weights[c] * frames[c] for c in frames), sp.zeros(3)) == target


def check_rational_weighted_witness(frames) -> None:
    target = (
        frames[3]
        + sp.Rational(1, 100000) * frames[9]
        + sp.Rational(1, 292) * frames[81]
    )
    lower = target - sp.Rational(1, 2) * sp.eye(3)
    upper = 20 * sp.eye(3) - target
    assert positive_definite_by_sylvester(lower)
    assert positive_definite_by_sylvester(upper)
    assert [sp.factor(lower[:k, :k].det()) for k in range(1, 4)] == [
        sp.Rational(705765481273, 294540400000),
        sp.Rational(
            2553691758419698301627111,
            130131070848240000000000,
        ),
        sp.Rational(
            51345565627362483131704937489231401,
            11759990418430245684000000000000000,
        ),
    ]
    # The Loewner interval gives lambda_max/lambda_min < 20/(1/2)=40.
    assert positive_definite_by_sylvester(target)


def check_diagonal_label_obstruction(frames) -> None:
    positions = ((0, 1), (0, 2), (1, 2))
    expected = (-1, 1, -1)
    for c in (3, 9, 81):
        signs = tuple(sp.sign(frames[c][i, j]) for i, j in positions)
        assert signs == expected

    # Positive combinations preserve each strict sign, hence cannot be diagonal.
    x, y, z = sp.symbols("x y z", positive=True)
    combined = x * frames[3] + y * frames[9] + z * frames[81]
    for (i, j), sign in zip(positions, expected):
        terms = [frames[c][i, j] for c in (3, 9, 81)]
        assert all(sp.sign(term) == sign for term in terms)
        assert combined[i, j] != 0


def check_report_contract() -> None:
    text = REPORT.read_text(encoding="utf-8")
    required = [
        "TRUE_BUT_TAUTOLOGICAL",
        "STANDARD-METRIC POSITIVE RATIONAL WEIGHTED WITNESS:      TRUE_SMALL_PACKET",
        "WITNESS CONDITION NUMBER:                               LESS_THAN_40",
        "DIAGONAL LABEL-METRIC EXACT TIGHTNESS:                   FALSE_SMALL_PACKET",
        "rank K=N^(9/5+o(1))",
        "N^(27/20+o(1))",
        "12 n m log(nm) + n b",
        "COMMONROY_THETA_TOWER_FRAME:                             NOT_CONSTRUCTED",
        "SCHANUEL_PROVED:                                         FALSE",
    ]
    for marker in required:
        assert marker in text, marker


def main() -> None:
    frames = frame_matrices()
    check_posthoc_tautology(frames)
    check_rational_weighted_witness(frames)
    check_diagonal_label_obstruction(frames)
    check_report_contract()
    print("T4_PERIOD_RETURN_METRIC_OPERATOR_SCALING=PASS")
    print("POSTHOC_TARGET_METRIC_TIGHTNESS=TAUTOLOGICAL")
    print("POSITIVE_RATIONAL_WEIGHTED_STANDARD_METRIC_CONDITION_LT_40=PASS")
    print("DIAGONAL_LABEL_METRIC_EXACT_TIGHTNESS=FALSE_SMALL_PACKET")
    print("UNIFORM_SUBCRITICAL_OPERATOR_SCALING=NOT_CONSTRUCTED")
    print("COMMONROY_THETA_TOWER_FRAME=NOT_CONSTRUCTED")
    print("SCHANUEL_PROVED=FALSE")


if __name__ == "__main__":
    main()
