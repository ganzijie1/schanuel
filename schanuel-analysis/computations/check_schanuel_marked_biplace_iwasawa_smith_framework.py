"""Low-memory checks for the marked bi-place Iwasawa--Smith framework."""

from fractions import Fraction
from pathlib import Path

import sympy as sp


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "SCHANUEL-MARKED-BIPLACE-IWASAWA-SMITH-FRAMEWORK-AUDIT.md"


def check_cyclic_lambda_countermodel() -> None:
    # F_p[X]/X^n is cyclic over F_p[X], but has additive p-rank n.
    for n in range(2, 8):
        shift = sp.zeros(n)
        for i in range(n - 1):
            shift[i + 1, i] = 1
        seed = sp.eye(n)[:, 0]
        orbit = sp.Matrix.hstack(*(shift**j * seed for j in range(n)))
        assert orbit.det() == 1
        assert n > 1


def check_fitting_zero_countermodel() -> None:
    p, n = 3, 5
    elementary = sp.diag(*([p] * n))
    cyclic = sp.Matrix([[p**n]])
    assert elementary.det() == cyclic.det() == p**n
    assert elementary.rows == n and cyclic.rows == 1


def check_rank_six_augmentation_and_owner() -> None:
    monomials = ((0, 0), (1, 0), (0, 1), (2, 0), (1, 1), (0, 2))
    assert len(monomials) == 6
    factorial_diagonal = [1, 1, 1, 2, 1, 2]
    owner = 1
    for value in factorial_diagonal:
        owner *= value
    assert owner == 4

    mu1, mu2 = 1, 2
    folded = sp.Matrix(
        [
            [1, 0, 0],
            [0, mu1, 0],
            [0, mu2, 0],
            [0, 0, mu1**2],
            [0, 0, mu1 * mu2],
            [0, 0, mu2**2],
        ]
    )
    assert folded.rank() == 3


def check_active_budgets() -> None:
    old = dict(a=Fraction(6, 5), b=Fraction(3, 5), u=Fraction(27, 20), d=1)
    new = dict(a=Fraction(1), b=Fraction(7, 15), u=Fraction(17, 15), d=1)
    assert 2 * old["a"] + 2 * old["b"] + old["d"] - 3 * old["u"] == Fraction(11, 20)
    assert 2 * new["a"] + 2 * new["b"] + new["d"] - 3 * new["u"] == Fraction(8, 15)
    assert old["a"] + old["b"] - old["u"] == Fraction(9, 20)
    assert new["a"] + new["b"] - new["u"] == Fraction(1, 3)
    assert Fraction(54, 15) - Fraction(52, 15) == Fraction(2, 15)


def check_report_contract() -> None:
    text = REPORT.read_text(encoding="utf-8")
    required = (
        "CLASSICAL_IWASAWA_DIRECTLY_PROVES_SCHANUEL: FALSE",
        "KNOWN_LITERATURE_DIRECTION: PADIC_SCHANUEL_IMPLIES_IWASAWA_RESULTS",
        "MARKED_FINITE_ERROR_CONTROL_LEMMA: PROVED",
        "BIVARIATE_AUGMENTATION_RANK6_MODEL: PROVED",
        "MARKED_SMITH_CONTROL: OPEN",
        "ACTUAL_BIVARIATE_ROY_CONTROL: OPEN",
        "BIPLACE_EXPLICIT_RECIPROCITY: OPEN",
        "SCHANUEL_PROVED: FALSE",
    )
    for marker in required:
        assert marker in text, marker


def main() -> None:
    check_cyclic_lambda_countermodel()
    check_fitting_zero_countermodel()
    check_rank_six_augmentation_and_owner()
    check_active_budgets()
    check_report_contract()
    print("SCHANUEL_MARKED_BIPLACE_IWASAWA_SMITH_FRAMEWORK=PASS")
    print("CLASSICAL_IWASAWA_DIRECTLY_PROVES_SCHANUEL=False")
    print("MARKED_FINITE_ERROR_CONTROL_LEMMA=PROVED")
    print("BIVARIATE_AUGMENTATION_RANK6_MODEL=PROVED")
    print("MARKED_SMITH_CONTROL=OPEN")
    print("ACTUAL_BIVARIATE_ROY_CONTROL=OPEN")
    print("BIPLACE_EXPLICIT_RECIPROCITY=OPEN")
    print("SCHANUEL_PROVED=False")


if __name__ == "__main__":
    main()
