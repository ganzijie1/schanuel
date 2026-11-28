"""Audit whether duality can reverse the canonical matched-core extension.

For a two-term homological complex C=[C1 -> C0], the shifted dual
D(C)[1] has degree ranks (rank C0, rank C1).  Hence an isomorphism, stable
equivalence, or quasi-isomorphism C ~= D(C)[1] requires chi(C)=0.  We test
this necessary condition on the exact labelled P and K packets.
"""

from __future__ import annotations

from t4_consumer_extension_ext_lift import extension_data


def record(face: str, q: int) -> dict:
    data = extension_data(q, face)
    p0, p1 = data["phi"].shape
    k1, k0 = data["kernel_ranks"]
    chi_p = p0 - p1
    chi_k = k0 - k1
    return {
        "face": face,
        "q": q,
        "P_ranks_C1_C0": [p1, p0],
        "K_ranks_C1_C0": [k1, k0],
        "chi_P": chi_p,
        "chi_K": chi_k,
        "P_shifted_self_duality_not_ruled_out_by_chi": chi_p == 0,
        "K_shifted_self_duality_not_ruled_out_by_chi": chi_k == 0,
        "simultaneous_shifted_self_duality_possible": chi_p == chi_k == 0,
    }


def main() -> None:
    records = {
        face: {q: record(face, q) for q in (1, 2)}
        for face in ("B", "R")
    }
    assert records["B"][1]["P_ranks_C1_C0"] == [12, 12]
    assert records["B"][2]["P_ranks_C1_C0"] == [18, 16]
    assert records["R"][1]["P_ranks_C1_C0"] == [12, 13]
    assert records["R"][2]["P_ranks_C1_C0"] == [18, 17]
    assert records["B"][1]["K_ranks_C1_C0"] == [22, 6]
    assert records["B"][2]["K_ranks_C1_C0"] == [38, 8]
    assert records["R"][1]["K_ranks_C1_C0"] == [22, 11]
    assert records["R"][2]["K_ranks_C1_C0"] == [38, 13]
    assert all(
        not row["simultaneous_shifted_self_duality_possible"]
        for rows in records.values() for row in rows.values()
    )
    assert records["B"][1]["P_shifted_self_duality_not_ruled_out_by_chi"]
    assert all(
        row["chi_K"] != 0
        for rows in records.values() for row in rows.values()
    )
    print({
        "records": records,
        "contractible_stabilization_changes_chi": False,
        "metric_Riesz_map_is_integral_chain_self_duality": False,
        "duality_ext_reversal_available": False,
        "next_supplier": (
            "an explicit complementary complex with opposite Euler class, "
            "plus integral perfect pairings preserving labels and evaluation"
        ),
        "all_q_claim": False,
        "T4_SELF_DUALITY_EXT_REVERSAL_NOGO": "PASS",
    })


if __name__ == "__main__":
    main()
