#!/usr/bin/env python3
"""Equicharacteristic digit diagnostic for the ramified Cartier matrix.

Depth one is the genuine associated graded over F_3.  At depth greater than
one this model does not include mixed-characteristic carries during linear
algebra and must not be used as a 3-adic determinant certificate.  Use
verify-ramified-determinant.py for exact mixed-characteristic verification.
"""

from __future__ import annotations

import argparse
import importlib.util
from fractions import Fraction
from pathlib import Path

from flint import nmod_mat


_SMITH_PATH = Path(__file__).with_name("analyze-tanh-amplitude-smith.py")
_SPEC = importlib.util.spec_from_file_location("amplitude_smith", _SMITH_PATH)
assert _SPEC is not None and _SPEC.loader is not None
_S = importlib.util.module_from_spec(_SPEC)
_SPEC.loader.exec_module(_S)

_AUTOMATON_PATH = Path(__file__).with_name("verify-cartier-h-automaton.py")
_AUTO_SPEC = importlib.util.spec_from_file_location("cartier_automaton", _AUTOMATON_PATH)
assert _AUTO_SPEC is not None and _AUTO_SPEC.loader is not None
_C = importlib.util.module_from_spec(_AUTO_SPEC)
_AUTO_SPEC.loader.exec_module(_C)


def h_power_table(maximum_k: int, maximum_a: int, precision: int):
    """Coefficients of H(U)^k modulo 3^precision, H=tanh(sqrt(3U))/sqrt(3U)."""
    modulus = 3**precision
    rational = [Fraction(0) for _ in range(maximum_a + 1)]
    rational[0] = Fraction(1)
    for n in range(1, maximum_a + 1):
        convolution = sum(rational[i] * rational[n - 1 - i] for i in range(n))
        rational[n] = -3 * convolution / (2 * n + 1)
    h = []
    for value in rational:
        denominator = value.denominator % modulus
        assert denominator % 3
        h.append(value.numerator * pow(denominator, -1, modulus) % modulus)

    powers = [[0] * (maximum_a + 1) for _ in range(maximum_k + 1)]
    powers[0][0] = 1
    for k in range(maximum_k):
        following = [0] * (maximum_a + 1)
        for i, first in enumerate(powers[k]):
            if not first:
                continue
            for j, second in enumerate(h[: maximum_a - i + 1]):
                if second:
                    following[i + j] = (following[i + j] + first * second) % modulus
        powers[k + 1] = following
    inverse_four = pow(4, -1, modulus)
    return [
        [value * pow(inverse_four, a, modulus) % modulus for a, value in enumerate(row)]
        for row in powers
    ]


def ramified_components(L: int, precision: int, maximum_degree: int | None = None):
    prime = 3
    rows, _data = _S._N.selected_rows(L)
    cols = _S._N.columns(L)
    maximum_a = max(q for q, _n in rows)
    d_table = h_power_table(2 * L, maximum_a, precision)
    modulus = 3**precision
    natural_maximum_degree = L + 2 * (precision - 1)
    if maximum_degree is None:
        maximum_degree = natural_maximum_degree
    else:
        maximum_degree = min(maximum_degree, natural_maximum_degree)
    components = [
        nmod_mat(len(rows), len(cols), prime) for _ in range(maximum_degree + 1)
    ]
    inverse_two = pow(2, -1, modulus)
    for column, (e, r, k, ell) in enumerate(cols):
        w = r + k + ell
        m = e + k - ell
        i0 = L + w + m
        j0 = L + w - m
        units = _S._N.unit_coefficients(e, r)
        scalar = pow(inverse_two, k + ell, modulus)
        for row, (q, n) in enumerate(rows):
            digits = [0] * (maximum_degree + 1)
            for h, unit_integer in enumerate(units):
                i = L + q + n
                j = L + q - n
                di = i - i0 - h
                dj = j - j0 - h
                if di < 0 or dj < 0 or di % 4 or dj % 4:
                    continue
                first = d_table[k][di // 4]
                second = d_table[ell][dj // 4]
                value = unit_integer * scalar * first * second % modulus
                for digit_index in range(precision):
                    digit = value % 3
                    degree = h + 2 * digit_index
                    if digit and degree < len(digits):
                        digits[degree] += digit
                    value //= 3
            for degree in range(len(digits)):
                digit, carry = digits[degree] % 3, digits[degree] // 3
                if digit:
                    components[degree][row, column] = digit
                if carry and degree + 2 < len(digits):
                    digits[degree + 2] += carry
    return components


def profile(L: int, maximum_order: int, sectors: bool, precision: int):
    components = ramified_components(L, precision)
    result = {
        "L": L,
        "size": components[0].nrows(),
        "component_ranks": [matrix.rank() for matrix in components],
        "digit_depth": precision,
        "model": "exact associated graded" if precision == 1 else "equicharacteristic diagnostic only",
        **_S.recursive_smith_tails(components, 3, maximum_order),
    }
    if sectors:
        result.update(_S.sector_smith_profiles(L, components, 3, maximum_order))
    return result


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("degrees", nargs="*", type=int, default=[1, 2, 3, 4])
    parser.add_argument("--maximum-order", type=int, default=30)
    parser.add_argument("--sectors", action="store_true")
    parser.add_argument("--precision", type=int, default=1)
    args = parser.parse_args()
    for degree in args.degrees:
        print(
            profile(degree, args.maximum_order, args.sectors, args.precision),
            flush=True,
        )
