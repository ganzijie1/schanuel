"""Dimension audit for the 2026 counting-relations transfer to Schanuel."""

from __future__ import annotations

from math import sqrt


def weak_counting_applies(ell: int, ambient_dimension: int) -> bool:
    relation_dimension = ell - 1
    return relation_dimension < sqrt(ambient_dimension) - 1


def main() -> None:
    rows = []
    for ell in range(1, 21):
        intrinsic = weak_counting_applies(ell, ell + 1)
        universal = weak_counting_applies(ell, 2 * ell + 1)
        rows.append((ell, intrinsic, universal))

    assert [ell for ell, ok, _ in rows if ok] == [1]
    assert [ell for ell, _, ok in rows if ok] == [1, 2]

    # Adding r graph coordinates adds r equations, so intrinsic dimension and
    # codimension relative to the graph remain unchanged.
    for intrinsic_dimension in range(1, 12):
        for graph_coordinates in range(1, 12):
            ambient = intrinsic_dimension + graph_coordinates
            graph_dimension = ambient - graph_coordinates
            assert graph_dimension == intrinsic_dimension

    print({
        "worst_relation_dimension": "ell-1",
        "intrinsic_model_success_ell": [1],
        "universal_model_success_ell": [1, 2],
        "redundant_jet_dimension_amplification": False,
        "full_schanuel_covered": False,
    })


if __name__ == "__main__":
    main()
