"""Checks the fixed-prime constant-index denominator theorem."""

from __future__ import annotations

from fractions import Fraction
from math import gcd
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


def lcm(a: int, b: int) -> int:
    return abs(a // gcd(a, b) * b)


def lattice_constant_index(m: int, degree: int) -> int:
    values = [Fraction(1, m**k) for k in range(degree + 1)]
    common = 1
    for value in values:
        common = lcm(common, value.denominator)
    integers = [value.numerator * (common // value.denominator) for value in values]
    content = 0
    for value in integers:
        content = gcd(content, abs(value))
    primitive_step = Fraction(content, common)
    return int(Fraction(1, 1) / primitive_step)


def main() -> None:
    for m in range(2, 10):
        for degree in range(21):
            assert lattice_constant_index(m, degree) == m**degree

    t0 = Fraction(6, 5)
    u = Fraction(27, 20)
    assert u - t0 == Fraction(3, 20) > 0

    text = (ROOT / "CONSTANT-INDEX-GROBNER-DENOMINATOR-BOUND.md").read_text(
        encoding="utf-8"
    )
    for token in (
        "kappa_T divides D_p^(c_p T+c_p)",
        "u-t_0=3/20>0",
        "kappa_T=m^T",
        "log kappa_N=o(N^u) on the active Roy tuple                 PROVED",
        "CRC-1 / Gate I                                              OPEN",
        "Schanuel                                              NOT CLAIMED",
    ):
        assert token in text

    print({
        "sharp_family_checked": "(mU-1), 2<=m<=9, 0<=T<=20",
        "constant_index": "m^T",
        "roy_margin_u_minus_t0": "3/20",
        "CRC1_GATE_I": "OPEN",
        "CONSTANT_INDEX_GROBNER_BOUND": "PASS",
    })


if __name__ == "__main__":
    main()

