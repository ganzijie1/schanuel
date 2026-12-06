#!/usr/bin/env python3
"""Test the Newton-boundary model for the first A3 Bockstein ranks."""

from __future__ import annotations

import argparse
import importlib.util
from pathlib import Path


_PATH = Path(__file__).with_name("verify-cartier-flag-formula.py")
_SPEC = importlib.util.spec_from_file_location("cartier_flags", _PATH)
assert _SPEC is not None and _SPEC.loader is not None
_F = importlib.util.module_from_spec(_SPEC)
_SPEC.loader.exec_module(_F)


def degree_to_amplitude(L: int, residue: int):
    complements, _intervals = _F.flag_complements(L, residue)
    result = {}
    for amplitude, degrees in complements.items():
        for degree in degrees:
            assert degree not in result
            result[degree] = amplitude
    return result


def amplitude_scalar(L: int, first: int, second: int) -> int:
    e = abs(first - second) // 2
    r = (first + second) // 2 - L
    assert r >= 0
    return (2 * e + r) % 3


def profile(L: int):
    arrows = []
    for source in ((0, 0), (0, 2), (2, 0), (2, 2)):
        target = (source[0] + 1, source[1] + 1)
        source_points = _F.standard_points(L, *source)
        target_points = _F.standard_points(L, *target)
        first_amplitudes = degree_to_amplitude(L, source[0])
        second_amplitudes = degree_to_amplitude(L, source[1])
        outside = source_points - target_points
        nonzero = {
            point
            for point in outside
            if amplitude_scalar(
                L, first_amplitudes[point[0]], second_amplitudes[point[1]]
            )
        }
        arrows.append(
            {
                "source": source,
                "target": target,
                "source_points": len(source_points),
                "target_points": len(target_points),
                "outside_target_polygon": len(outside),
                "outside_with_nonzero_scalar": len(nonzero),
            }
        )
    return {
        "L": L,
        "arrows": arrows,
        "predicted_rank": sum(item["outside_with_nonzero_scalar"] for item in arrows),
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("degrees", nargs="*", type=int, default=list(range(2, 8)))
    args = parser.parse_args()
    for degree in args.degrees:
        print(profile(degree), flush=True)
