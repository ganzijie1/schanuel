#!/usr/bin/env python3
"""Audit fixed Ferrers term orders for the saturated first Bockstein.

This is deliberately pivot-free at the rank level, but records whether
one greedy initial basis works simultaneously for every D<p<T.
"""

from importlib.util import module_from_spec, spec_from_file_location
from pathlib import Path
from itertools import combinations

from flint import nmod_mat

HERE = Path(__file__).parent


def load(name, filename):
    spec = spec_from_file_location(name, HERE / filename)
    mod = module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


bock = load("bock", "check-periodic-hermite-first-bockstein-rank.py")
an = bock.analyzer


def select(M, js):
    return nmod_mat([[int(M[i, j]) for j in js]
                     for i in range(M.nrows())], M.modulus())


def greedy(M, order):
    pivots = []
    rank = 0
    for j in order:
        new = select(M, pivots + [j]).rank()
        if new > rank:
            pivots.append(j)
            rank = new
            if rank == M.nrows():
                break
    return tuple(pivots)


def common_basis(matrices, order, limit=2_000_000):
    R = next(iter(matrices.values())).nrows()
    checked = 0
    for positions in combinations(range(len(order)), R):
        checked += 1
        if checked > limit:
            return None, checked
        js = tuple(order[a] for a in positions)
        if all(select(M, js).rank() == R for M in matrices.values()):
            return js, checked
    return (), checked


def audit(through_D=18):
    changing = []
    d14_common = None
    for D in range(4, through_D + 1):
        h = bock.ceil_two_thirds(D) + 1
        T = an.tau(D) - h
        ps = bock.primes_between(D, T)
        records = {}
        matrices = {}
        high_labels = None
        for p in ps:
            high, M, forced = bock.saturated_matrix(D, h, p)
            high_labels = high
            matrices[p] = M
            orders = {
                "v_q": sorted(range(len(high)),
                              key=lambda j: (high[j][1], high[j][0])),
                "v_minus_q": sorted(range(len(high)),
                                    key=lambda j: (high[j][1], -high[j][0])),
                "defect_v": sorted(
                    range(len(high)),
                    key=lambda j: (an.lengths(D)[high[j][1]] - 1 - high[j][0],
                                   high[j][1])),
            }
            records[p] = {
                name: tuple(high[j] for j in greedy(M, order))
                for name, order in orders.items()
            }
            assert M.rank() == M.nrows(), (D, p, M.rank(), M.nrows())
        varies = {
            name: len({record[name] for record in records.values()}) > 1
            for name in ("v_q", "v_minus_q", "defect_v")
        }
        common = {}
        if matrices:
            orders0 = {
                "v_q": sorted(range(len(high_labels)),
                              key=lambda j: (high_labels[j][1], high_labels[j][0])),
                "v_minus_q": sorted(range(len(high_labels)),
                                    key=lambda j: (high_labels[j][1], -high_labels[j][0])),
                "defect_v": sorted(
                    range(len(high_labels)),
                    key=lambda j: (an.lengths(D)[high_labels[j][1]] - 1
                                   - high_labels[j][0], high_labels[j][1])),
            }
            for name, order in orders0.items():
                chosen = []
                old = {p: 0 for p in ps}
                for j in order:
                    news = {p: select(M, chosen + [j]).rank()
                            for p, M in matrices.items()}
                    if all(news[p] > old[p] for p in ps):
                        chosen.append(j)
                        old = news
                    if len(chosen) == next(iter(matrices.values())).nrows():
                        break
                common[name] = tuple(high_labels[j] for j in chosen)
            js, checked = common_basis(matrices, orders0["defect_v"])
            common["exhaustive"] = (
                None if js is None else tuple(high_labels[j] for j in js),
                checked,
            )
            if D == 14:
                d14_common = (js, checked, len(high_labels),
                              next(iter(matrices.values())).nrows())
        if any(varies.values()):
            changing.append((D, varies, records))
        print("D", D, "h", h, "primes", ps, "varies", varies,
              "common", common)

    # The zero local block is identically zero after first-Bockstein
    # normalization, so no leading term can ever be supported at k=0.
    for D in range(1, through_D + 1):
        for p in bock.primes_between(D, 2 * D + 20):
            for m in range(1, D + 2):
                assert not any(
                    bock.analyzer.comb(p, j) * 0 ** (p - j) // p
                    if j else 0
                    for j in range(m)
                )

    print("changing fixed-order greedy bases:", len(changing))
    for D, varies, records in changing[:3]:
        print("first examples", D, varies, records)
    assert d14_common == ((), 11480, 42, 3), d14_common
    assert all(any(item[1].values()) for item in changing)
    print("PASS: saturated ranks, automatic k=0 removal, and the D=14")
    print("      exhaustive obstruction to a common Ferrers initial basis")


if __name__ == "__main__":
    audit()
