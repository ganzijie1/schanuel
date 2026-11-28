#!/usr/bin/env python3
from pathlib import Path

import sympy as sp

from check_commonroy_hypsalt_lite_finite_subrecord import (
    build_record,
    denominator_lcm,
)
from check_commonroy_q2_quotient_stabilization import integral_kernel, smith_factors


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "COMMONROY-Q2-INTEGRAL-COMMUTING-LOWERING-NOGO.md"


def main() -> None:
    record = build_record()
    G = record.comparison_glue
    H = record.comparison_metric
    T = record.source_lowering

    orthogonal_lattice = integral_kernel(G.T * H)
    assert orthogonal_lattice.shape == (34, 22)
    assert G.T * H * orthogonal_lattice == sp.zeros(12, 22)

    gluing_basis = G.row_join(orthogonal_lattice)
    index = abs(int(gluing_basis.det()))
    assert index == 2288515494
    assert smith_factors(gluing_basis) == (1,) * 33 + (index,)

    inverse = gluing_basis.inv()
    assert denominator_lcm(inverse[:, 8]) == index
    numerator = sp.Matrix([
        int(inverse[row, 8] * index) % index for row in range(34)
    ])
    source_numerator = numerator[:12, :]
    assert list(source_numerator) == [
        0,
        0,
        275400,
        59960412,
        29980206,
        2360097,
        347509789,
        2059463577,
        19985031,
        1754208,
        918000,
        2274320703,
    ]

    lowered = (T * source_numerator).applyfunc(lambda value: int(value) % index)
    assert source_numerator[0] == 0
    assert lowered[0] == 2258535288
    assert lowered[0] != 0

    # Every scalar multiple of the gluing generator still has zero in this
    # source coordinate, so no scalar k can satisfy T*a_G = k*a_G mod index.
    assert all((k * int(source_numerator[0])) % index == 0 for k in (0, 1, index - 1))

    text = REPORT.read_text(encoding="utf-8")
    for token in (
        "EXISTS D in Mat_34(Z) WITH D G=G T AND D P=P D       FALSE",
        "GLUING INDEX                                          2288515494",
        "Smith(B)=(1^33,2288515494)",
        "INTEGRAL COMPLEMENT REPAIR FOR CURRENT P              IMPOSSIBLE",
        "GATE I / SCHANUEL                                     OPEN",
    ):
        assert token in text, token

    print("COMMONROY_Q2_INTEGRAL_COMMUTING_LOWERING_NOGO: PASS")
    print(f"ORTHOGONAL_GLUE_INDEX: {index}")
    print("INTEGRAL_COMMUTING_EXTENSION_FOR_CURRENT_PROJECTION: FALSE")


if __name__ == "__main__":
    main()
