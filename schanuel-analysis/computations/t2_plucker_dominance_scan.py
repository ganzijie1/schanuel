"""Scan whether a fixed Plucker term or sign packet dominates the T2 closure."""

from __future__ import annotations

import argparse
from itertools import combinations

from t2_q_initial_state_transfer import audit


def summarize(B: int) -> dict:
    record = audit(B)
    terms = record["primitive_plucker_terms"]
    negatives = [-value for value in terms if value < 0]
    positives = [value for value in terms if value > 0]
    negative_mass = sum(negatives)
    positive_mass = sum(positives)
    dominant_index = max(range(len(terms)), key=lambda index: abs(terms[index]))
    dominant = terms[dominant_index]
    coordinates = list(combinations(range(10), 2))
    ranked_indices = sorted(
        range(len(terms)), key=lambda index: abs(terms[index]), reverse=True
    )
    relative_deficit = (negative_mass - positive_mass) / negative_mass
    # Exact integer comparisons; ratios are reported only as compact decimals.
    result = {
        "B": B,
        "pairing_sign": -1 if record["primitive_plucker_pairing"] < 0 else 1,
        "negative_term_count": len(negatives),
        "positive_term_count": len(positives),
        "negative_mass_exceeds_positive": negative_mass > positive_mass,
        "dominant_index": dominant_index,
        "dominant_coordinate": coordinates[dominant_index],
        "dominant_sign": -1 if dominant < 0 else 1,
        "dominant_alone_exceeds_opposite_mass": (
            -dominant > positive_mass if dominant < 0 else dominant > negative_mass
        ),
        "positive_over_negative_mass": float(positive_mass / negative_mass),
        "B2_relative_deficit": float(B * B * relative_deficit),
        "dominant_over_total_abs": float(
            abs(dominant) / (positive_mass + negative_mass)
        ),
        "top_five_coordinates": [
            {
                "coordinate": coordinates[index],
                "sign": -1 if terms[index] < 0 else 1,
                "absolute_share": float(
                    abs(terms[index]) / (positive_mass + negative_mass)
                ),
            }
            for index in ranked_indices[:5]
        ],
    }
    print(result, flush=True)
    return result


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--values", nargs="*", type=int, default=list(range(5, 13)))
    args = parser.parse_args()
    for value in args.values:
        summarize(value)
