"""Checks for the one-coefficient Spencer normal-gain reduction."""

from pathlib import Path

import sympy as sp


ROOT = Path(__file__).resolve().parents[1]


def convolution_matrix(coeffs: list[sp.Expr], r: int) -> sp.Matrix:
    return sp.Matrix(
        r,
        r,
        lambda i, j: coeffs[i - j] if 0 <= i - j < len(coeffs) else 0,
    )


def main() -> None:
    for r in range(1, 8):
        coeffs = sp.symbols(f"a0:{r}")
        matrix = convolution_matrix(list(coeffs), r)
        assert sp.factor(matrix.det()) == coeffs[0] ** r

    z, x = sp.symbols("z x")
    multiplier = (
        3 * x * z**2 - 12 * x * z + 12 * x + z**3 + 3 * z**2 - 12
    ) / 12
    series = sp.series(multiplier.subs(x, sp.exp(z)), z, 0, 6).removeO()
    gain = sp.series(
        sp.exp(z) * sp.diff(multiplier, x).subs(x, sp.exp(z)), z, 0, 3
    ).removeO()
    assert sp.expand(series).coeff(z, 0) == 0
    assert all(sp.expand(series).coeff(z, k) == 0 for k in range(5))
    assert gain.subs(z, 0) == 1

    text = (ROOT / "T4-SPENCER-UNIT-NORMAL-GAIN-REDUCTION-AUDIT.md").read_text(
        encoding="utf-8"
    )
    required = (
        "TRANSVERSE_RANK_REQUIRES_R_NORMALIZED_GAIN_JETS:     FALSE",
        "TRANSVERSE_RANK_REQUIRES_NONZERO_CONSTANT_GAIN:      TRUE",
        "TRANSVERSE_CONVOLUTION_DETERMINANT:                  a0^r",
        "MINIMUM_LINEAR_EXISTENCE_ROW_COUNT:                  T+1",
        "INTEGRAL_OUTPUT_REQUIRES_DIVISION_BY_a0:             FALSE",
        "ACTIVE_GAIN_SMITH_INDEX_CONTROL:                     OPEN",
        "SINGLE_MULTIPLIER_PRINCIPAL_IDEAL_NOGO_REMAINS:      TRUE",
        "SCHANUEL_PROVED:                                     FALSE",
    )
    for marker in required:
        assert marker in text, marker
    print("PASS: one nonzero normal-gain coefficient restores all r channels")


if __name__ == "__main__":
    main()
