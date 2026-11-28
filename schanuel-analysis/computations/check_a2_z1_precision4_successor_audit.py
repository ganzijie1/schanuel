"""Successor audit for the 133-state precision-four coefficient transfer."""

from __future__ import annotations

import argparse
import importlib.util
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "A2-Z1-PRECISION4-SUCCESSOR-AUDIT.md"
BASE_CHECKER = ROOT / "computations" / "check_a2_z1_precision4_allorder_closure_audit.py"
EXPECTED = {
    0: (887, "57a23d5122d0682c1a13f79136ab0c9159a5b26e6edc38a38d30b18f6df8e23a", 1, 22),
    1: (962, "410cc8c3b0517126df0a9c9b32f20853602b5399d599732a7bc325c5f4d34f99", 5, 48),
    2: (569, "6cbdfd42d59075bf563bbbfc082f2cd9275aef79d8dee049998b87cd1f87d661", 5, 46),
    3: (2101, "23abafd3fdc04373182a138a9e02813bae598d3be4c18af854903cefac3a8556", 2, 35),
}


def load_base():
    spec = importlib.util.spec_from_file_location("precision4_closure", BASE_CHECKER)
    module = importlib.util.module_from_spec(spec)
    assert spec.loader is not None
    spec.loader.exec_module(module)
    return module


def gf2_rank(rows) -> int:
    """Rank of bit-packed rows over F_2."""
    pivots = {}
    for row in rows:
        while row:
            column = row.bit_length() - 1
            if column in pivots:
                row ^= pivots[column]
            else:
                pivots[column] = row
                break
    return len(pivots)


def build_one_phase(base, rho: int, states, family):
    """Build only n=1; the closure checker separately proves all phases equal."""
    closure = base.closure
    target_cache = {state: closure.anchor_dual(rho, state) for state in family}
    source_optima = {}
    graph = {}
    for target in states:
        source_order, target_optimum, sources = base.cutoff_sources(
            rho, target, target_cache[target], 1
        )
        for source, bottom_base in sources.items():
            if source not in source_optima:
                source_optima[source] = closure.anchor_dual(rho, source)[4]
            source_base = base.source_optimum(rho, source, source_optima[source], 0)
            gamma = (
                source_base
                + 6 * source_order * (source_order - 1)
                + bottom_base
                - target_optimum
            )
            if gamma > base.CUTOFF:
                continue
            value = base.coefficient(source_order, target, source, bottom_base, gamma)
            if source in family and value:
                graph[(target, source)] = (gamma, value)
    return graph


def coefficient_ranks(graph, states):
    """Return ranks of T(0) and multiplication by T on (F_2[q]/q^5)^133."""
    index = {state: i for i, state in enumerate(states)}
    constant_rows = [0] * len(states)
    lifted_rows = [0] * (5 * len(states))
    for (target, source), (_, value) in graph.items():
        target_index = index[target]
        source_index = index[source]
        if value & 1:
            constant_rows[target_index] |= 1 << source_index
        for shift in range(5):
            if not (value >> shift) & 1:
                continue
            for degree in range(5 - shift):
                row = 5 * target_index + degree + shift
                column = 5 * source_index + degree
                lifted_rows[row] |= 1 << column
    return gf2_rank(constant_rows), gf2_rank(lifted_rows)


def check_contract(base) -> None:
    assert base.EXPECTED_GRAPH == {
        rho: (edge_count, digest)
        for rho, (edge_count, digest, _, _) in EXPECTED.items()
    }
    text = REPORT.read_text(encoding="utf-8")
    for token in (
        "rank T(0)   rank L(T)   nullity L(T)",
        "ExpandedBoundaryClosure(4), transition clause            PROVED",
        "BinaryDoubleHasseStrictness                               OPEN",
        "TwoPrimaryPrimitiveContent                                OPEN",
        "PBH from the 133-state operator                           TYPE ERROR",
        "Masullo 940-page material                    EXCLUDED_FALSE_PROOF",
        "Schanuel                                             NOT CLAIMED",
    ):
        assert token in text


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--recompute",
        action="store_true",
        help="rebuild one phase per residue and recompute the 133/665 ranks",
    )
    args = parser.parse_args()
    base = load_base()
    check_contract(base)
    if args.recompute:
        family = set(base.support.finite_closure()[0]) | set(base.NEW_STATES)
        states = sorted(family, key=repr)
        assert len(states) == 133
        for rho in range(4):
            graph = build_one_phase(base, rho, states, family)
            constant_rank, lifted_rank = coefficient_ranks(graph, states)
            expected_edges, expected_digest, expected_constant, expected_lifted = EXPECTED[rho]
            actual = (
                len(graph),
                base.graph_digest(graph),
                constant_rank,
                lifted_rank,
            )
            assert actual == (
                expected_edges,
                expected_digest,
                expected_constant,
                expected_lifted,
            ), (rho, actual)
    print("A2 precision-four successor audit: PASS")


if __name__ == "__main__":
    main()
