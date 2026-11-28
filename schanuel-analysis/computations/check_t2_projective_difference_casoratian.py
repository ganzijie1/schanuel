"""Exact projective-difference reduction for the T2 five-plane Casoratian.

The algebraic determinant identity is exact.  Large-B scale checks are
finite diagnostics only and are recomputed with ``--deep``.
"""

from __future__ import annotations

import argparse
import re
from itertools import combinations
from pathlib import Path

import sympy as sp

from check_t2_fundamental_gauge_casoratian import local_plane


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "T2-PROJECTIVE-DIFFERENCE-CASORATIAN-FRONTIER.md"
CHART = (0, 1)


def normalized_plane(B: int) -> tuple[sp.Matrix, sp.Rational]:
    plane = local_plane(B)
    minor = sp.factor(plane[:, CHART].det())
    assert minor != 0
    normalized = plane[:, CHART].inv(method="DM") * plane
    assert normalized[:, CHART] == sp.eye(2)
    return normalized, minor


def forward_difference(values: list[sp.Matrix], order: int) -> sp.Matrix:
    current = values
    for _ in range(order):
        current = [current[index + 1] - current[index]
                   for index in range(len(current) - 1)]
    return current[0]


def audit(B: int) -> dict[str, object]:
    normalized = []
    minors = []
    raw = []
    for offset in range(5):
        plane = local_plane(B + 2 * offset)
        raw.append(plane)
        chart_minor = sp.factor(plane[:, CHART].det())
        assert chart_minor != 0
        minors.append(chart_minor)
        normalized.append(plane[:, CHART].inv(method="DM") * plane)

    raw_stack = sp.Matrix.vstack(*raw)
    normalized_stack = sp.Matrix.vstack(*normalized)
    graphs = [plane[:, 2:10] for plane in normalized]
    differences = sp.Matrix.vstack(*[
        forward_difference(graphs, order) for order in range(1, 5)
    ])
    normalized_det = sp.cancel(normalized_stack.det(method="domain-ge"))
    difference_det = sp.cancel(differences.det(method="domain-ge"))
    assert normalized_det == difference_det
    assert sp.cancel(
        raw_stack.det(method="domain-ge")
        - sp.prod(minors) * difference_det
    ) == 0
    return {
        "B": B,
        "sign": int(sp.sign(difference_det)),
        "scaled_25": sp.cancel(abs(difference_det) * B**25),
    }


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--deep", action="store_true")
    args = parser.parse_args()

    text = REPORT.read_text(encoding="utf-8")
    flat = re.sub(r"\s+", " ", text)
    for anchor in (
        "PROJECTIVE DIFFERENCE IDENTITY PROVED; EVENTUAL SIGN OPEN",
        "det mathcal L_B =",
        "rank(L_B J)=2 is a separate statement",
        "FINITE ASYMPTOTIC CANDIDATE ONLY",
    ):
        assert anchor in flat

    identity_values = range(5, 13) if args.deep else range(5, 9)
    identity_results = [audit(B) for B in identity_values]
    assert all(result["scaled_25"] > 0 for result in identity_results)

    # Finite chart-cover diagnostic.  Every one of the 45 Pluecker
    # coordinates is nonzero on this window, but no all-B claim follows.
    cover_maximum = 18 if args.deep else 10
    pairs = tuple(combinations(range(10), 2))
    planes = {B: local_plane(B) for B in range(5, cover_maximum + 1)}
    nonzero_pairs = [
        pair for pair in pairs
        if all(planes[B][:, pair].det() != 0 for B in planes)
    ]
    assert len(nonzero_pairs) == 45

    asymptotic_results = []
    if args.deep:
        for B in (33, 34, 41, 42, 49, 50):
            result = audit(B)
            if B % 2:
                assert result["sign"] == -1
                assert 800 < result["scaled_25"] < 1300
            else:
                assert result["sign"] == 1
                assert 250 < result["scaled_25"] < 350
            asymptotic_results.append({
                "B": B,
                "sign": result["sign"],
                "B25_abs_D_decimal": str(sp.N(result["scaled_25"], 12)),
            })

    print({
        "exact_difference_identity_window": (5, max(identity_values)),
        "finite_all_45_charts_nonzero_window": (5, cover_maximum),
        "large_B_finite_diagnostics": asymptotic_results,
        "candidate_decay_power": 25,
        "candidate_decay_power_proved": False,
        "eventual_parity_sign_proved": False,
        "central_rank_proved": False,
        "Casoratian_all_B_nonzero_proved": False,
        "T2_PROJECTIVE_DIFFERENCE_CASORATIAN": "PASS",
    })


if __name__ == "__main__":
    main()
