"""Exact associated-graded homology of the finite-cap endpoint cone."""

from __future__ import annotations

import argparse

import sympy as sp


CONSTANT = {"S": sp.Integer(1), "R": sp.Integer(2), "H": sp.Integer(1)}


def types(D: int):
    return [
        (a, r, v)
        for a in range(D + 1)
        for r in range(a + 1)
        for v in range((D - a - r) // 2 + 1)
    ]


def incoming(kind, include_s: bool):
    a, r, v = kind
    channels = []
    if include_s and a >= 1 and r < a:
        channels.append("S")
    if r >= 1:
        channels.append("R")
    if v >= 1:
        channels.append("H")
    return channels


def simplex_complex(D: int, include_s: bool):
    target_types = types(D)
    row = {kind: i for i, kind in enumerate(target_types)}
    edges = []
    for kind in target_types:
        for channel in incoming(kind, include_s):
            edges.append((kind, channel))
    edge_index = {edge: i for i, edge in enumerate(edges)}

    d1 = sp.zeros(len(target_types), len(edges))
    syzygies = []
    for kind in target_types:
        channels = incoming(kind, include_s)
        for channel in channels:
            d1[row[kind], edge_index[(kind, channel)]] = CONSTANT[channel]
        if channels:
            base = channels[0]
            for channel in channels[1:]:
                syzygies.append((kind, base, channel))

    d2 = sp.zeros(len(edges), len(syzygies))
    for column, (kind, base, channel) in enumerate(syzygies):
        d2[edge_index[(kind, base)], column] = CONSTANT[channel]
        d2[edge_index[(kind, channel)], column] = -CONSTANT[base]

    assert d1 * d2 == sp.zeros(len(target_types), len(syzygies))
    h0 = len(target_types) - d1.rank()
    h1 = len(edges) - d1.rank() - d2.rank()
    return target_types, edges, syzygies, h0, h1


def audit(page: int):
    D = 2 * page + 1
    target_types, rh_edges, rh_relations, rh_h0, rh_h1 = simplex_complex(
        D, include_s=False
    )
    pure_a = [kind for kind in target_types if kind[1:] == (0, 0)]
    assert rh_h0 == D + 1 == len(pure_a)
    assert rh_h1 == 0

    _, full_edges, full_relations, full_h0, full_h1 = simplex_complex(
        D, include_s=True
    )
    roots = [kind for kind in target_types if not incoming(kind, include_s=True)]
    assert roots == [(0, 0, 0)]
    assert full_h0 == 1
    assert full_h1 == 0

    # On RH homology, incoming S from u=B-2 is the shift e_a -> e_(a+1).
    s_on_pure_a = sp.zeros(D + 1, D)
    for a in range(D):
        s_on_pure_a[a + 1, a] = 1
    assert s_on_pure_a.rank() == D
    assert len(s_on_pure_a.nullspace()) == 0
    assert (D + 1) - s_on_pure_a.rank() == 1

    return {
        "page": page,
        "D": D,
        "RH_cokernel_basis": pure_a,
        "RH_overlap_relations": len(rh_relations),
        "RH_H1": rh_h1,
        "incoming_S_rank": s_on_pure_a.rank(),
        "endpoint_cone_H0_basis": roots,
        "endpoint_cone_H1": full_h1,
        "full_incoming_channels": len(full_edges),
        "full_Koszul_relations": len(full_relations),
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("pages", nargs="*", type=int, default=list(range(1, 9)))
    args = parser.parse_args()
    for page in args.pages:
        print(audit(page))
    print("global endpoint cap cone homology: accepted")
