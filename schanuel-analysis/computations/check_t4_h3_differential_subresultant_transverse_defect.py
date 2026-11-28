"""Exact checks for the differential-subresultant transverse-defect no-go."""

from __future__ import annotations

from math import comb, factorial, log
from pathlib import Path

import sympy as sp


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "T4-H3-DIFFERENTIAL-SUBRESULTANT-TRANSVERSE-DEFECT-NOGO.md"


def wronskian(functions: list[sp.Expr], z: sp.Symbol) -> sp.Expr:
    size = len(functions)
    return sp.factor(
        sp.det(sp.Matrix([[sp.diff(f, z, i) for f in functions]
                          for i in range(size)]))
    )


def vandermonde(values: list[int]) -> int:
    product = 1
    for i, left in enumerate(values):
        for right in values[i + 1:]:
            product *= right - left
    return product


def check_common_factor_identity() -> None:
    z = sp.symbols("z")
    samples = [
        (z**3, [1 + z, z**2 + 2, z**3 - z + 1]),
        (1 + z + z**2, [1, z, z**3 + 2 * z]),
    ]
    for common, primitive in samples:
        raw = wronskian([common * item for item in primitive], z)
        transverse = wronskian(primitive, z)
        assert sp.expand(raw - common ** len(primitive) * transverse) == 0


def check_shifted_monomials() -> None:
    z = sp.symbols("z")
    offsets = [0, 2, 5, 9]
    size = len(offsets)
    correction = comb(size, 2)
    coefficient = vandermonde(offsets)
    for shift in (0, 1, 4, 11):
        raw = wronskian([z ** (shift + a) for a in offsets], z)
        expected = coefficient * z ** (
            size * shift + sum(offsets) - correction
        )
        assert sp.expand(raw - expected) == 0
        transverse = sp.factor(raw / z ** (size * shift))
        assert transverse == coefficient * z ** (sum(offsets) - correction)

    # The full raw subresultant remembers the gcd z^T.  Primitive reduction
    # leaves (1,z^d), whose resultant and subresultant sequence ignore T.
    degree_gap = 3
    primitive_sequence = sp.subresultants(1, z**degree_gap, z)
    assert sp.resultant(1, z**degree_gap, z) == 1
    for shift in (1, 3, 7):
        sequence = sp.subresultants(z**shift, z ** (shift + degree_gap), z)
        assert sequence[-1] == z**shift
        assert sp.subresultants(1, z**degree_gap, z) == primitive_sequence


def check_low_contact_exponential_family() -> None:
    z = sp.symbols("z")
    for size in (2, 3, 4):
        contact = size**3
        frequencies = list(range(size))
        raw = wronskian(
            [z**contact * sp.exp(j * z) for j in frequencies], z
        )
        coefficient = vandermonde(frequencies)
        expected = (
            coefficient
            * z ** (size * contact)
            * sp.exp(sum(frequencies) * z)
        )
        assert sp.simplify(raw - expected) == 0
        assert coefficient == sp.prod(factorial(k) for k in range(1, size))

        ambient_dimension = size * (contact + 1)
        assert contact / ambient_dimension < 1 / size
        assert size * contact == size**4

    # The transverse coefficient grows far below the raw contact t^4.
    previous = float("inf")
    print("t raw_contact log_transverse_coefficient normalized_ratio")
    for size in (4, 8, 16, 32, 64):
        coefficient_log = sum(
            log(factorial(k)) for k in range(1, size)
        )
        raw_contact = size**4
        ratio = coefficient_log / raw_contact
        assert ratio < previous
        previous = ratio
        print(size, raw_contact, f"{coefficient_log:.9g}", f"{ratio:.9g}")
    assert previous < 0.001


def check_annihilator_resultants() -> None:
    x = sp.symbols("x")
    for contact in (0, 1, 3, 8):
        order = contact + 1
        left_frequency = 0
        right_frequency = 2
        primitive = sp.resultant(
            x - left_frequency, x - right_frequency, x
        )
        raw = sp.resultant(
            (x - left_frequency) ** order,
            (x - right_frequency) ** order,
            x,
        )
        assert abs(int(primitive)) == 2
        assert abs(int(raw)) == 2 ** (order * order)


def check_report_contract() -> None:
    text = REPORT.read_text(encoding="utf-8")
    for marker in (
        "COMMON_FACTOR_WRONSKIAN_IDENTITY:                  PROVED",
        "PRIMITIVE_SUBRESULTANT_DETECTS_COMMON_SHIFT:       FALSE",
        "TRANSVERSE_DEFECT_DETECTS_TOTAL_CONTACT:           FALSE",
        "LOW_CONTACT_EXPONENTIAL_POLYNOMIAL_COUNTERFAMILY:  PROVED",
        "RAW_DIFFERENTIAL_RESULTANT_AVOIDS_ORDER_CHARGE:    FALSE",
        "FIXED_NODE_SAME_P_PRIMITIVE_QUOTIENT:              STILL_POSSIBLE",
        "SCHANUEL_PROVED:                                   FALSE",
    ):
        assert marker in text, marker


def main() -> None:
    check_common_factor_identity()
    check_shifted_monomials()
    check_low_contact_exponential_family()
    check_annihilator_resultants()
    check_report_contract()
    print("T4_H3_DIFFERENTIAL_SUBRESULTANT_TRANSVERSE_DEFECT_CHECK=PASS")
    print("SCHANUEL_PROVED=False")


if __name__ == "__main__":
    main()
