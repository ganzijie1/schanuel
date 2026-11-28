"""Precision-five anchor vectors, Hasse output, and exact four-step return."""

from __future__ import annotations

import argparse
import hashlib
import importlib.util
import json
from collections import Counter
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "A2-Z1-PRECISION5-ANCHOR-RETURN-AUDIT.md"
PRECISION = 5
MASK = (1 << PRECISION) - 1

EXPECTED = {
    0: (16, 887, "43c4af2883e85012e4971241104d4e0bb38b5d4c787eec6f7f7c08120adf0551",
        (37, 10, 25, 15, 6, 40), 16,
        "b28153aa09746e79afaa1eb5bdca7a52568116733b5504a74df75179a43c7daf", 1, None, None),
    1: (17, 962, "bf5c8670d478b12cf88ef859f94c433cb173086b016297fcb6491095787f22e8",
        (65, 19, 10, 4, 12, 23), 10,
        "2d095997852421e8256d87247e0992e5cf3cc91380dc6153372ab3b1459d4042", 17, None, None),
    2: (14, 569, "0e87c7dc23203db0555261a8df4d62885d264c356d462fb52d1fcad2055e3bf9",
        (0, 2, 60, 21, 12, 38), 6,
        "a35219ab6b9b8beb98ea11f84ca9c7a084b48404bc1b30718e1b61a5d208b5c8", 16, 4, 1),
    3: (15, 2101, "0787cfbaf4abe6f5cbb5d942d9ee109c9a11a182fdbd624e3184d2da60e50837",
        (0, 85, 4, 6, 10, 28), 37,
        "84302f0e2e4af0702192722fc124a57bf4ac0b90735ab324d0c588cc306f2dd5", 4, None, None),
}


def load(name: str, filename: str):
    spec = importlib.util.spec_from_file_location(name, ROOT / "computations" / filename)
    module = importlib.util.module_from_spec(spec)
    assert spec.loader is not None
    spec.loader.exec_module(module)
    return module


base = load("a2_precision5_closure", "check_a2_z1_precision4_allorder_closure_audit.py")
successor = load("a2_precision5_successor", "check_a2_z1_precision4_successor_audit.py")
support = base.support
four_step = support.four_step
expanded = support.expanded

# The elimination routine loses working digits when it divides by positive-
# valuation pivots.  The established residual audit uses 64 internal digits
# for these determinants; public values here are still masked to q^5.
four_step.SERIES_PRECISION = 64
four_step.SERIES_MASK = (1 << four_step.SERIES_PRECISION) - 1


def multiply(left: int, right: int) -> int:
    return expanded.multiply(left, right, PRECISION)


def action(graph, vector, index):
    answer = [0] * len(vector)
    for (target, source), (_, coefficient) in graph.items():
        answer[index[target]] ^= multiply(coefficient, vector[index[source]])
    return tuple(answer)


def dot(functional, vector, index) -> int:
    answer = 0
    for state, coefficient in functional.items():
        answer ^= multiply(coefficient, vector[index[state]])
    return answer


def valuation(value: int) -> int:
    return PRECISION if not value else (value & -value).bit_length() - 1


def vector_at(order: int, states):
    values = []
    bases = {}
    for state in states:
        optimum, series = support.determinant_series(order, state)
        assert optimum is not None
        bases[state] = optimum
        values.append(series & MASK)
    return tuple(values), bases


def full_hasse(order: int):
    columns = [(m, k) for m in range(order) for k in range(3)]
    optimum, series = four_step.determinant_series(range(order), columns)
    assert optimum is not None
    return optimum, series & MASK


def output_functional(core_order: int, states, state_bases, hasse_base: int):
    """Laplace output for H_(core_order+4), normalized by its assignment base."""
    answer = {}
    full_columns = {(m, k) for m in range(core_order + 4) for k in range(3)}
    for state in states:
        core_columns = set(support.generalized_columns(core_order, state))
        boundary_columns = sorted(full_columns - core_columns)
        assert len(boundary_columns) == 12
        boundary_base, boundary_series = four_step.determinant_series(
            range(core_order, core_order + 4), boundary_columns
        )
        if boundary_base is None:
            continue
        shift = boundary_base + state_bases[state] - hasse_base
        if shift < PRECISION:
            coefficient = (boundary_series << shift) & MASK
            if coefficient:
                answer[state] = coefficient
    return answer


def digest_vector(vector, states) -> str:
    payload = [[repr(state), value] for state, value in zip(states, vector)]
    return hashlib.sha256(json.dumps(payload, separators=(",", ":")).encode("ascii")).hexdigest()


def digest_functional(functional) -> str:
    payload = [[repr(state), value] for state, value in sorted(functional.items(), key=repr)]
    return hashlib.sha256(json.dumps(payload, separators=(",", ":")).encode("ascii")).hexdigest()


def histogram(vector):
    return tuple(Counter(valuation(value) for value in vector)[degree] for degree in range(PRECISION + 1))


def recompute():
    family = set(support.finite_closure()[0]) | set(base.NEW_STATES)
    states = sorted(family, key=repr)
    index = {state: position for position, state in enumerate(states)}
    assert len(states) == 133
    summary = {}
    for rho in range(4):
        anchor = base.closure.core.ANCHOR[rho]
        graph = successor.build_one_phase(base, rho, states, family)
        x0, bases0 = vector_at(anchor, states)
        x1, bases1 = vector_at(anchor + 4, states)
        assert action(graph, x0, index) == x1
        if rho == 2:
            assert x1 == tuple((value << 1) & MASK for value in x0)
        else:
            assert x1 == x0

        h0_base, h0 = full_hasse(anchor + 4)
        h1_base, h1 = full_hasse(anchor + 8)
        ell0 = output_functional(anchor, states, bases0, h0_base)
        ell1 = output_functional(anchor + 4, states, bases1, h1_base)
        assert ell0 == ell1
        returned0 = dot(ell0, x0, index)
        returned1 = dot(ell0, x1, index)
        assert returned0 == h0, (rho, anchor, h0_base, returned0, h0, len(ell0))
        assert returned1 == h1, (rho, anchor + 4, h1_base, returned1, h1, len(ell0))
        assert dot(ell0, action(graph, x0, index), index) == h1

        orbit = []
        vector = x0
        first_zero_vector = None
        first_zero_output = None
        for step in range(PRECISION + 2):
            output = dot(ell0, vector, index)
            orbit.append((histogram(vector), output))
            if first_zero_vector is None and not any(vector):
                first_zero_vector = step
            if first_zero_output is None and output == 0:
                first_zero_output = step
            vector = action(graph, vector, index)

        summary[rho] = {
            "anchor": anchor,
            "edges": len(graph),
            "x_digest": digest_vector(x0, states),
            "x_histogram": histogram(x0),
            "ell_terms": len(ell0),
            "ell_digest": digest_functional(ell0),
            "ell_histogram": tuple(Counter(valuation(v) for v in ell0.values())[d] for d in range(PRECISION)),
            "h_base": h0_base,
            "h_value": h0,
            "orbit": orbit,
            "first_zero_vector": first_zero_vector,
            "first_zero_output": first_zero_output,
        }
        actual = (
            anchor, len(graph), summary[rho]["x_digest"], summary[rho]["x_histogram"],
            len(ell0), summary[rho]["ell_digest"], h0,
            first_zero_vector, first_zero_output,
        )
        assert actual == EXPECTED[rho], (rho, actual)
    return summary


def check_report_contract():
    text = REPORT.read_text(encoding="utf-8")
    for token in (
        "133-dimensional normalized anchor vectors                 CONSTRUCTED",
        "output functionals recovering normalized H_n mod 2        CONSTRUCTED",
        "exact return identity ell_rho T_rho^j x_r                 PROVED",
        "fixed precision all-order nonvanishing                    REFUTED",
        "Masullo 940-page material                    EXCLUDED_FALSE_PROOF",
        "Schanuel                                             NOT CLAIMED",
    ):
        assert token in text


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--recompute", action="store_true")
    parser.add_argument("--discover", action="store_true")
    args = parser.parse_args()
    if args.recompute or args.discover:
        summary = recompute()
        if args.discover:
            print(json.dumps(summary, indent=2))
    if not args.discover:
        check_report_contract()
        print("A2 precision-five anchor/output/return audit: PASS")


if __name__ == "__main__":
    main()
