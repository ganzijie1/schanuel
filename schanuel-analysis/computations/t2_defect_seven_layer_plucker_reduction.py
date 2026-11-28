"""Low-memory symbolic reduction of seven T2 layer ranks to four Plueckers."""

from __future__ import annotations

from itertools import combinations
from pathlib import Path

import sympy as sp


BLOCKS = {
    "Q": (0, 1), "W": (2, 3), "C2": (4, 5),
    "C1": (6, 7), "C3": (8, 9),
}
LAYERS = (
    (("C1", "C3"),),
    (("C1", "C1"), ("Q", "C1"), ("Q", "C3")),
    (("C2", "C1"), ("C2", "C3"), ("Q", "Q")),
    (("C3", "C3"), ("Q", "C2"), ("W", "C1"), ("W", "C3")),
    (("C2", "C2"), ("Q", "W")),
    (("W", "C2"),),
    (("W", "W"),),
)
PIVOTS = (
    (23, 24, 25, 26),
    (3, 4, 5, 6, 9, 10, 11, 12, 22),
    (0, 14, 15, 16, 17, 18, 19, 20, 21),
    (1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 27),
    (0, 1, 4, 7, 13),
    (1, 2, 7, 8),
    (0,),
)


def layer_rows(layer, pair_index):
    result = set()
    for left, right in layer:
        for i in BLOCKS[left]:
            for j in BLOCKS[right]:
                if i != j:
                    result.add(pair_index[tuple(sorted((i, j)))])
    return sorted(result)


def main() -> None:
    x = sp.symbols("x0:16")
    X = sp.Matrix(2, 8, x)
    W = (-X).col_join(sp.eye(8))
    ambient_pairs = list(combinations(range(10), 2))
    source_pairs = list(combinations(range(8), 2))
    pair_index = {pair: index for index, pair in enumerate(ambient_pairs)}
    exterior = sp.Matrix(
        45, 28,
        lambda row, column: W.extract(
            ambient_pairs[row], source_pairs[column]
        ).det(),
    )

    # In H=[I|X], these are p_23/p_01, p_24/p_01, p_47/p_01.
    p23 = x[0] * x[9] - x[1] * x[8]
    p24 = x[0] * x[10] - x[2] * x[8]
    p47 = x[2] * x[13] - x[5] * x[10]
    expected = (1, p23**4, p23, p23**2, p24 * p47, 1, 1)

    dimensions = []
    determinants = []
    for layer, pivots, target in zip(LAYERS, PIVOTS, expected):
        rows = layer_rows(layer, pair_index)
        minor = exterior.extract(rows, pivots)
        assert minor.rows == minor.cols == len(rows)
        determinant = sp.factor(minor.det())
        assert sp.expand(determinant - target) == 0
        dimensions.append(len(rows))
        determinants.append(determinant)

    assert tuple(dimensions) == (4, 9, 9, 13, 5, 4, 1)
    root = Path(__file__).resolve().parents[1]
    report = (root / "T2-DEFECT-SEVEN-LAYER-PLUCKER-REDUCTION.md").read_text(
        encoding="utf-8"
    )
    for anchor in (
        "Psi_B=p_01(B) p_23(B) p_24(B) p_47(B) != 0",
        "(p_24 p_47)/(p_01^2)",
        "T2-DEFECT-SEVEN-LAYER-PSI-THEOREM.md",
        "CommonRoy Gate I",
    ):
        assert anchor in report, anchor

    print({
        "layer_dimensions": tuple(dimensions),
        "normalized_fixed_minors": tuple(map(str, determinants)),
        "provider": "p01*p23*p24*p47 != 0",
        "all_B_provider_proved_elsewhere": True,
        "finite_B_evaluation_used": False,
        "T2_DEFECT_SEVEN_LAYER_PLUCKER_REDUCTION": "PASS",
    })


if __name__ == "__main__":
    main()
