"""Check the exact Serre/J frequency eigen-equation in truncated q-series."""

from __future__ import annotations

import argparse
import importlib.util
from pathlib import Path


_CUSP_PATH = Path(__file__).with_name("check-modular-cusp-jet-lift.py")
_SPEC = importlib.util.spec_from_file_location("modular_cusp_jet_lift", _CUSP_PATH)
assert _SPEC is not None and _SPEC.loader is not None
_CUSP = importlib.util.module_from_spec(_SPEC)
_SPEC.loader.exec_module(_CUSP)

e4_series = _CUSP.e4_series
multiply = _CUSP.multiply
power = _CUSP.power


def e2_series(order: int) -> list[int]:
    return [1] + [
        -24 * sum(d for d in range(1, n + 1) if n % d == 0)
        for n in range(1, order)
    ]


def e6_series(order: int) -> list[int]:
    return [1] + [-504 * sigma5(n) for n in range(1, order)]


def sigma5(n: int) -> int:
    return sum(d**5 for d in range(1, n + 1) if n % d == 0)


def theta(series: list[int]) -> list[int]:
    return [n * coefficient for n, coefficient in enumerate(series)]


def subtract(left: list[int], right: list[int]) -> list[int]:
    return [x - y for x, y in zip(left, right)]


def add(left: list[int], right: list[int]) -> list[int]:
    return [x + y for x, y in zip(left, right)]


def scale(value: int, series: list[int]) -> list[int]:
    return [value * coefficient for coefficient in series]


def delta_from_identity(order: int) -> list[int]:
    # E4^3-E6^2=1728 Delta avoids a second product implementation.
    e4 = e4_series(order)
    e6 = e6_series(order)
    numerator = subtract(power(e4, 3, order), power(e6, 2, order))
    assert all(value % 1728 == 0 for value in numerator)
    return [value // 1728 for value in numerator]


def check(b: int, order: int) -> dict[str, int]:
    e2 = e2_series(order)
    e4 = e4_series(order)
    e6 = e6_series(order)
    delta = delta_from_identity(order)
    largest = 0
    for v in range(b):
        k = b - v
        form = multiply(power(delta, v, order), power(e4, 3 * k, order), order)
        # E4*(theta-B E2)F + k E6*F = 0, since theta(J)/J=-E6/E4.
        covariant = subtract(theta(form), scale(b, multiply(e2, form, order)))
        residual = add(
            multiply(e4, covariant, order),
            scale(k, multiply(e6, form, order)),
        )
        assert not any(residual), (b, v, residual)
        assert all(form[n] == 0 for n in range(v))
        assert form[v] == 1
        largest = max(largest, max(abs(value) for value in form))
    return {"B": b, "checked_order": order, "largest_coefficient": largest}


def power_series_j(exponent: int, order: int) -> list[int]:
    """Return J^exponent shifted by q^exponent as an ordinary series."""
    e4 = e4_series(order + exponent)
    delta = delta_from_identity(order + exponent)
    delta_unit = delta[1:] + [0]
    inverse = inverse_unit(delta_unit, order + exponent)
    shifted_j = multiply(power(e4, 3, order + exponent), inverse, order + exponent)
    return power(shifted_j, exponent, order)


def inverse_unit(series: list[int], order: int) -> list[int]:
    assert series[0] == 1
    inverse = [0] * order
    inverse[0] = 1
    for n in range(1, order):
        inverse[n] = -sum(series[k] * inverse[n - k] for k in range(1, n + 1))
    return inverse


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--max-b", type=int, default=6)
    parser.add_argument("--order", type=int, default=24)
    args = parser.parse_args()
    for b in range(1, args.max_b + 1):
        print(check(b, args.order), flush=True)
    print("modular spectral/Jordan lift checks passed")


if __name__ == "__main__":
    main()
