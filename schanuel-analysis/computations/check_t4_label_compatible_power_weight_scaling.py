"""Exact checks for the label-compatible power-weight scaling audit."""

from pathlib import Path
import sys

import sympy as sp

sys.path.insert(0, str(Path(__file__).resolve().parent))
from check_t4_commonroy_multilevel_period_return_frame import (  # noqa: E402
    return_data,
)
from check_t4_growing_level_top_smith_rankone import (  # noqa: E402
    origin_matrix,
    specialization_rows,
)


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "T4-LABEL-COMPATIBLE-POWER-WEIGHT-SCALING-AUDIT.md"


def positive_definite_by_sylvester(matrix: sp.Matrix) -> bool:
    return all(matrix[:k, :k].det() > 0 for k in range(1, matrix.rows + 1))


def normalized_frame(A: int, B: int, T: int, c: int) -> sp.Matrix:
    kernel, _raw, _hnf, primitive = return_data(A, B, T, c)
    source_metric = kernel * kernel.T
    return sp.simplify(primitive * source_metric.inv() * primitive.T)


def check_power_weight_certificates() -> None:
    # The weights are fixed by degree before any frame is inspected.
    for B in (2, 3, 4):
        gram = sp.zeros(3)
        for c in (3, 9, 81):
            weight = sp.Rational(1, c ** (2 * (B - 1)))
            gram += weight * normalized_frame(2, B, 5, c)

        assert positive_definite_by_sylvester(
            gram - sp.Rational(1, 100) * sp.eye(3)
        )
        assert positive_definite_by_sylvester(10 * sp.eye(3) - gram)


def check_origin_projector_reduction() -> None:
    A, B, T, c = 2, 3, 5, 9
    kernel, raw, hnf, primitive = return_data(A, B, T, c)
    evaluation = sp.Matrix(specialization_rows(A, B, c))
    origin = sp.Matrix(origin_matrix(A, B, T))
    ambient_rank = (A + 1) * (B + 1)

    assert raw == evaluation * kernel.T
    assert origin.rank() == T
    assert origin * kernel.T == sp.zeros(T, kernel.rows)

    projector_from_kernel = sp.simplify(
        kernel.T * (kernel * kernel.T).inv() * kernel
    )
    projector_from_rows = sp.simplify(
        sp.eye(ambient_rank) - origin.T * (origin * origin.T).inv() * origin
    )
    assert projector_from_kernel == projector_from_rows

    frame_from_basis = sp.simplify(
        primitive * (kernel * kernel.T).inv() * primitive.T
    )
    frame_from_projector = sp.simplify(
        hnf.inv()
        * evaluation
        * projector_from_rows
        * evaluation.T
        * hnf.inv().T
    )
    assert frame_from_basis == frame_from_projector


def check_projective_height_formula() -> None:
    B, L = sp.symbols("B L", integer=True, positive=True)
    # Symbolic endpoint difference for lambda_n=3^{-2n(B-1)}.
    first_exponent = -2 * (B - 1)
    last_exponent = -2 * L * (B - 1)
    assert sp.simplify(
        first_exponent - last_exponent - 2 * (B - 1) * (L - 1)
    ) == 0

    # Active exponent arithmetic: B*L has exponent 3/5+33/50=63/50.
    assert sp.Rational(3, 5) + sp.Rational(33, 50) == sp.Rational(63, 50)
    assert sp.Rational(63, 50) < sp.Rational(27, 20)
    assert sp.Rational(27, 20) - sp.Rational(63, 50) == sp.Rational(9, 100)


def check_median_determinant_formula() -> None:
    for length in range(2, 25):
        costs = {
            k: sum(abs(n - k) for n in range(1, length + 1))
            for k in range(-1, length + 3)
        }
        assert min(costs.values()) == length * length // 4

    # A q-dimensional labelled block repeats every level exponent q times.
    q, B, length = 7, 11, 8
    median_cost = min(
        q * (B - 1) * sum(abs(n - k) for n in range(1, length + 1))
        for k in range(1, length + 1)
    )
    assert median_cost == q * (B - 1) * (length * length // 4)

    # Even two levels activate q*B, whose exponent is 9/5 > 27/20.
    assert sp.Rational(6, 5) + sp.Rational(3, 5) == sp.Rational(9, 5)
    assert sp.Rational(9, 5) - sp.Rational(27, 20) == sp.Rational(9, 20)


def check_report_contract() -> None:
    text = REPORT.read_text(encoding="utf-8")
    required = [
        "PREDECLARED DEGREE POWER WEIGHTS:                    CONSTRUCTED",
        "THREE ADJACENT EXACT GRAM CERTIFICATES:              PASS",
        "PROJECTIVE WEIGHT HEIGHT:                            SUBCRITICAL",
        "LITERAL INTEGRAL BLOCK-SCALING COST:                 SUPERCRITICAL",
        "ORIGIN-JET PROJECTOR REDUCTION:                      EXACT",
        "min_(k in Z) sum_(n=1)^L |n-k|=floor(L^2/4)",
        "UNIFORM LABELLED LOEWNER BOUND:                      NOT_PROVED",
        "LABEL_COMPATIBLE_PERIOD_SCALING:                     NOT_CONSTRUCTED",
        "COMMONROY_THETA_TOWER_FRAME:                         NOT_CONSTRUCTED",
        "SCHANUEL_PROVED:                                     FALSE",
    ]
    for marker in required:
        assert marker in text, marker


def main() -> None:
    check_power_weight_certificates()
    check_origin_projector_reduction()
    check_projective_height_formula()
    check_median_determinant_formula()
    check_report_contract()
    print("T4_LABEL_COMPATIBLE_POWER_WEIGHT_SCALING=PASS")
    print("PREDECLARED_POWER_WEIGHTS=CONSTRUCTED")
    print("EXACT_THREE_WINDOW_LOEWNER_CERTIFICATES=PASS")
    print("PROJECTIVE_WEIGHT_HEIGHT=SUBCRITICAL")
    print("INTEGRAL_BLOCK_SCALING_COST=SUPERCRITICAL")
    print("ORIGIN_JET_PROJECTOR_REDUCTION=EXACT")
    print("UNIFORM_LABELLED_LOEWNER_BOUND=NOT_PROVED")
    print("LABEL_COMPATIBLE_PERIOD_SCALING=NOT_CONSTRUCTED")
    print("SCHANUEL_PROVED=FALSE")


if __name__ == "__main__":
    main()
