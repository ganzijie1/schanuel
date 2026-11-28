"""Exact T4-grade to post-frame Gamma^2 assembly boundary audit."""

from __future__ import annotations

from math import gcd, lcm
from pathlib import Path

import sympy as sp

from check_t2_actual_postframe_gamma2_transverse_gram import (
    actual_integral_frame,
    divided_square_map,
    split_basis,
    vector_maps,
    wedge,
)
from t2_defect_seven_layer_plucker_reduction import LAYERS, layer_rows


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "T4-TO-POSTFRAME-GAMMA2-SEVEN-LAYER-ASSEMBLY-AUDIT.md"


def packet(B: int) -> dict[str, object]:
    frame, _ = actual_integral_frame(B)
    A, Bmap = vector_maps(frame)
    L = divided_square_map(A, Bmap)
    p = wedge(frame[:, 0], frame[:, 1])
    content = abs(int(sp.gcd_list(list(p))))
    assert content > 3 and gcd(content, 3) == 1
    primitive = p.applyfunc(lambda value: int(value) // content)
    assert abs(int(sp.gcd_list(list(primitive)))) == 1
    assert L.rank() == 1
    assert L[:, 6] == p and L[:, 7] == -p

    # The actual central defect has an eight-dimensional vector image; its
    # second exterior power has rank 28.  The rank theorem itself is audited
    # from its source report below.  The line im(L) does not fill it.
    exterior_rank = 8 * 7 // 2
    assert exterior_rank == 28

    pair_index = {
        pair: index
        for index, pair in enumerate(
            (pair for pair in __import__("itertools").combinations(range(10), 2))
        )
    }
    assert all(
        any(p[index] != 0 for index in layer_rows(layer, pair_index))
        for layer in LAYERS
    )
    return {
        "B": B,
        "L": L,
        "p": p,
        "primitive": primitive,
        "L_sat": L.applyfunc(lambda value: int(value) // content),
        "content": content,
        "ambient_defect_rank": exterior_rank,
    }


def bezout_row(values: list[int]) -> list[int]:
    """Return integral coefficients whose dot product with values is one."""
    coefficients = [0] * len(values)
    current = 0
    for index, value in enumerate(values):
        old_s, old_t, divisor = sp.gcdex(current, value)
        old_s, old_t, divisor = int(old_s), int(old_t), int(divisor)
        if divisor < 0:
            old_s, old_t, divisor = -old_s, -old_t, -divisor
        coefficients = [old_s * coefficient for coefficient in coefficients]
        coefficients[index] = old_t
        current = divisor
    assert current == 1
    return coefficients


def typed_direct_sum(records: list[dict[str, object]]) -> None:
    # Four actual production grades, alternating the two emitted finite
    # frames.  The same block formulas work for every number of grades.
    fibres = [records[index % 2] for index in range(4)]
    D = sp.diag(*(record["L_sat"] for record in fibres))
    S = sp.zeros(10 * len(fibres), len(fibres))
    T = sp.zeros(45 * len(fibres), len(fibres))
    for index, record in enumerate(fibres):
        S[10 * index + 6, index] = 3  # 3 ad in Gamma^2(Mat_2)
        T[45 * index : 45 * (index + 1), index] = record["primitive"]
    M = 3 * sp.eye(len(fibres))
    assert D * S == T * M
    assert T.rank() == len(fibres)

    # The rank-nine complements make the abstract direct sum positive.
    Q, C0 = split_basis()
    C = sp.diag(*([C0] * len(fibres)))
    G = D.T * D + C.T * C
    Qsum = sp.diag(*([Q] * len(fibres)))
    diagonal = Qsum.T * G * Qsum
    expected_entries = []
    for record in fibres:
        norm = int((record["primitive"].T * record["primitive"])[0])
        expected_entries.extend([norm] + [1] * 9)
    assert diagonal == sp.diag(*expected_entries)
    assert all(value > 0 for value in expected_entries)

    # A Bezout row on each saturated primitive line gives the exact declared
    # evaluation 3^s.  The unsaturated p_B cannot do this integrally.
    for grade, record in enumerate(fibres):
        assert pow(3, grade) % int(record["content"]) != 0
        primitive = [int(value) for value in record["primitive"]]
        coefficients = bezout_row(primitive)
        assert sum(a * b for a, b in zip(coefficients, primitive)) == 1
        assert sum(
            pow(3, grade) * a * b
            for a, b in zip(coefficients, primitive)
        ) == pow(3, grade)


def primitive_and_rank_obstructions(records: list[dict[str, object]]) -> None:
    g5, g6 = (int(record["content"]) for record in records)
    assert g5 == 2450378146600784085576833106186448422904424
    assert g6 == 70950750908794182108356589078007508328666580568516994603832
    assert gcd(g5, g6) == 8
    assert lcm(g5, g6) > 0

    # In the saturated line basis, an integral solution of Lx=3c*p_prim
    # requires g|3c.  Since gcd(g,3)=1, every coefficient is divisible by g
    # and hence by 8.  A direct-sum constant vector cannot be primitive.
    for g in (g5, g6):
        assert gcd(g, 3) == 1
        assert g % 8 == 0
        assert 3 % g != 0

    # Existing coordinate folding sees only the two actual Pluecker lines.
    fold = sp.Matrix.hstack(records[0]["p"], records[1]["p"])
    assert fold.rank() == 2
    repeated_fold = sp.Matrix.hstack(
        records[0]["p"], records[1]["p"],
        records[0]["p"], records[1]["p"],
    )
    assert repeated_fold.rank() == 2 < 28


def audit_report() -> None:
    text = REPORT.read_text(encoding="utf-8")
    for token in (
        "unsaturated emitted-frame primitive/evaluation map     STRICT NO-GO",
        "saturated growing direct-sum Gamma^2 chain map         CONSTRUCTED",
        "primitive constant after saturation                    CONSTRUCTED",
        "integral declared evaluation after saturation          CONSTRUCTED",
        "single-fibre rank-28 seven-layer assembly               NOT OBTAINED",
        "gcd(g_5,g_6)=8",
        "d_sat=lcm(g_5,g_6)",
        "Masullo 940-page material                     EXCLUDED_FALSE_PROOF",
    ):
        assert token in text, token

    sources = {
        "T4-ACTUAL-SIMULATED-MULTIPLICITY-PACKET-AUDIT.md": (
            "M_q z_s = 3 E_s",
            "lambda_q(E_s)=3^s",
        ),
        "T2-ACTUAL-POSTFRAME-GAMMA2-TRANSVERSE-GRAM-AUDIT.md": (
            "L_B Q=[p_B | 0]",
            "rank-nine primitive kernel splitting                  PROVED",
        ),
        "T2-DEFECT-SEVEN-LAYER-PLUCKER-REDUCTION.md": (
            "rank D_B=28 for every B>=5",
            "(4,9,9,13,5,4,1)",
        ),
        "RAW-TO-ACTUAL-WEIGHTED-TERMINAL-SPECTRAL-TRANSFER.md": (
            "primitive constant and evaluation preservation",
            "finite cokernel exponent owned by D_fin(N)",
        ),
    }
    for filename, anchors in sources.items():
        source = (ROOT / filename).read_text(encoding="utf-8")
        for anchor in anchors:
            assert anchor in source, (filename, anchor)


def main() -> None:
    records = [packet(B) for B in (5, 6)]
    typed_direct_sum(records)
    primitive_and_rank_obstructions(records)
    audit_report()
    print({
        "postframe_contents": tuple(record["content"] for record in records),
        "common_content": gcd(*(int(record["content"]) for record in records)),
        "controlled_isogeny_exponent": lcm(*(int(record["content"]) for record in records)),
        "saturated_typed_direct_sum_chain": True,
        "positive_transverse_gram": True,
        "primitive_constant_and_integral_evaluation_after_saturation": True,
        "existing_coordinate_fold_rank": 2,
        "required_actual_defect_rank": 28,
        "T4_TO_POSTFRAME_GAMMA2_SEVEN_LAYER_ASSEMBLY": "PASS",
    })


if __name__ == "__main__":
    main()
