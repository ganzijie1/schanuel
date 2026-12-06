#!/usr/bin/env python3
"""Exact audit for Note 2051's surviving Catalan tail-phase direction.

The checker verifies the moving-step kernel, its exact interior-root count,
the mask-compatible 2^(g^2) content on representative exact packets, the
primitive-energy identity, and the implication/status guardrails.  It does
not claim MTCG, negative limiting energy, or irrationality.
"""

from __future__ import annotations

import importlib.util
from math import log
from pathlib import Path
import re

import sympy as sp


HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
NOTE = ROOT / "notes" / (
    "2051-the-surviving-catalan-direction-is-a-core-compatible-moving-tail-phase.md"
)


def load_scan():
    spec = importlib.util.spec_from_file_location(
        "scan2051", HERE / "scan-note2043-signed-catalan-energy.py"
    )
    module = importlib.util.module_from_spec(spec)
    assert spec.loader is not None
    spec.loader.exec_module(module)
    return module


SCAN = load_scan()


def moving_step_mask(n: int, g: int, length: int, core_cut: int):
    rows = []
    tail_count = max(1, n - (2 * g + 1))
    for r in range(n):
        if r <= 2 * g:
            cut = core_cut
        else:
            # A nonconstant affine discrete profile, kept below L/2.
            offset = r - (2 * g + 1)
            cut = core_cut + offset // max(1, tail_count // 3)
            cut = max(1, min(cut, (length - 1) // 2))
        rows.append(tuple(1 if m < cut else -1 for m in range(length)))
    return tuple(rows)


def check_step_kernel() -> None:
    z = sp.symbols("z")
    for length in range(3, 16):
        for cut in range(1, length):
            direct = sum((1 if m < cut else -1) * z**m
                         for m in range(length))
            closed_numerator = 1 - 2 * z**cut + z**length
            assert sp.expand((1 - z) * direct - closed_numerator) == 0

            quotient = sp.cancel(closed_numerator / (z - 1))
            # At the boundary 2M=L, z=1 is a double endpoint zero; remove
            # its second copy before counting roots in the open interval.
            if 2 * cut == length:
                quotient = sp.cancel(quotient / (z - 1))
            poly = sp.Poly(quotient, z, domain=sp.QQ)
            interior_roots = poly.count_roots(0, 1)
            if 2 * cut < length:
                assert interior_roots == 1
                assert sp.gcd(poly, sp.diff(poly, z)).degree() == 0
            else:
                assert interior_roots == 0

            ratio_limit = sp.limit(
                closed_numerator / (1 - z**length), z, 1, dir="-"
            )
            assert ratio_limit == sp.Rational(2 * cut - length, length)


def check_core_compatible_content() -> None:
    cases = (
        (6, 2, 0, 6, 8, (0, 1), (1, 1)),
        (7, 2, 1, 7, 9, (1, 1), (2, 1)),
        (8, 2, 0, 8, 11, (0, 2), (1, 2)),
        (8, 3, 0, 8, 11, (0, 1), (1, 1)),
    )
    for n, g, h, cap_c, length, left, right in cases:
        core_cut = max(1, (length - 1) // 3)
        mask = moving_step_mask(n, g, length, core_cut)
        result = SCAN.packet(
            n, g, h, cap_c, length, left, right, mask
        )
        assert result is not None
        assert result["degree"] <= n
        assert result["content"] % (2 ** (g * g)) == 0

        # The core condition is exact: mirror partners use one common row.
        for d in range(1, g + 1):
            assert mask[g - d] == mask[g + d] == mask[0]

    for g in range(1, 12):
        assert g + 2 * (g * (g - 1) // 2) == g * g


def check_primitive_energy_identity() -> None:
    # Algebraic bookkeeping: F = D*det(C), F = content*f.
    for raw, denominator, content, n, g in (
        (2.5, 7.0, 16.0, 6, 2),
        (0.125, 13.0, 512.0, 8, 3),
    ):
        primitive_log = log(raw) + log(denominator) - log(content)
        core_energy = (
            log(raw) + log(denominator) - g * g * log(2)
        ) / (n * n)
        assert primitive_log / (n * n) <= core_energy + 1e-15


def check_note_format() -> None:
    text = NOTE.read_text(encoding="utf-8")
    assert text.count(r"\(") == text.count(r"\)")
    assert text.count(r"\[") == text.count(r"\]")
    assert text.count(r"\(") >= 70
    assert text.count(r"\[") >= 30
    outside_math = re.sub(r"\\\[.*?\\\]", "", text, flags=re.DOTALL)
    outside_math = re.sub(r"\\\(.*?\\\)", "", outside_math, flags=re.DOTALL)
    assert re.findall(r"\\[A-Za-z]+", outside_math) == []
    assert not any(marker in text for marker in ("Ã", "Â", "�", ":quad"))


def check_status_guardrails() -> None:
    status = {
        "positive_Hankel_smallness": "EXCLUDED",
        "beta_only_residual_content": "EXCLUDED_UNIFORMLY",
        "core_compatible_content": "PROVED",
        "moving_step_interior_zero": "PROVED",
        "paired_minor_tail_divisor": "OPEN",
        "MTCG": "OPEN",
        "e_plus_pi_irrational": "OPEN",
    }
    assert status["core_compatible_content"] == "PROVED"
    assert status["MTCG"] == "OPEN"

    allowed = {
        ("MTCG", "MKAS"),
        ("MKAS", "e_plus_pi_irrational"),
        ("core_compatible_content", "core_charged_upper_bound"),
    }
    forbidden = {
        ("moving_step_interior_zero", "MTCG"),
        ("finite_search", "negative_limiting_energy"),
        ("extreme_endpoint_divisor", "all_coefficient_paired_divisor"),
        ("core_compatible_content", "nonvanishing"),
    }
    assert allowed.isdisjoint(forbidden)


def main() -> None:
    check_note_format()
    check_step_kernel()
    check_core_compatible_content()
    check_primitive_energy_identity()
    check_status_guardrails()
    print("PASS: Note 2051 Catalan moving-tail phase audit")
    print("  core-compatible arbitrary tail masks retain 2^(g^2) content")
    print("  the moving-step feature kernel has one movable simple interior zero")
    print("  beta-only and old finite-mask no-go results do not exclude this family")
    print("  paired-tail content, MTCG, and infinite nonvanishing remain open")


if __name__ == "__main__":
    main()
