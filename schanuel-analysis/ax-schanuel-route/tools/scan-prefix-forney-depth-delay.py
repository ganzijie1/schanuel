#!/usr/bin/env python3
"""Scan generic versus actual top-Ferrers depth for compatible prefixes.

For W_(D,R)=span(U_1,...,U_R), the actual depth is the first s for which
the restriction to Ferrers columns q+v >= tau_D-s has row rank R.  The
generic depth replaces rank by the number of available columns.
"""

from __future__ import annotations

from argparse import ArgumentParser
from importlib.machinery import SourceFileLoader
from pathlib import Path


HERE = Path(__file__).resolve().parent
FORNEY = SourceFileLoader(
    "compatible_jet_forney_depth",
    str(HERE / "analyze-compatible-jet-forney-spectrum.py"),
).load_module()
BASE = FORNEY._BASE


def ceil_two_thirds(D: int) -> int:
    value = 0
    while value ** 3 < D ** 2:
        value += 1
    return value


def parameters(D: int):
    h = ceil_two_thirds(D) + 1
    T = BASE.tau(D) - h
    R = (T - 1) // (D + 1)
    return h, T, R


def generic_depth(D: int, R: int) -> int:
    return next(s for s in range(BASE.tau(D) + 1) if BASE.capacity(D, s) >= R)


def actual_depths(D: int, modulus: int, Rmax: int, search_limit: int, top_only: bool):
    if top_only:
        labels, positive = BASE.top_matrix(D, search_limit, modulus)
        assert positive.nrows() == Rmax
    else:
        labels, rows = FORNEY.compatible_rows(D, modulus, max_r=Rmax)
        positive = FORNEY.select_rows(rows, 1, Rmax + 1)
    tau = BASE.tau(D)
    answer = [None] * (Rmax + 1)
    for s in range(search_limit + 1):
        selected = [j for j, (q, v) in enumerate(labels) if q + v >= tau - s]
        tail = FORNEY.select_columns(positive, selected)
        for R in range(1, Rmax + 1):
            if answer[R] is None and FORNEY.select_rows(tail, 0, R).rank() == R:
                answer[R] = s
        if all(answer[R] is not None for R in range(1, Rmax + 1)):
            break
    assert all(answer[R] is not None for R in range(1, Rmax + 1)), (
        D, Rmax, search_limit, answer
    )
    return tuple(answer[1:])


def record(D: int, primes: list[int], all_prefixes: bool, extra_depth: int):
    h, T, target_R = parameters(D)
    Rmax = D if all_prefixes else target_R
    if Rmax <= 0:
        return None
    # Proper-prefix target depths are expected near h.  Full-prefix scans
    # need the whole Ferrers depth range.
    search_limit = BASE.tau(D) if all_prefixes else h
    modular = [
        actual_depths(D, prime, Rmax, search_limit, top_only=not all_prefixes)
        for prime in primes
    ]
    assert all(values == modular[0] for values in modular[1:]), (D, modular)
    actual = modular[0]
    generic = tuple(generic_depth(D, R) for R in range(1, Rmax + 1))
    delay = tuple(a - g for a, g in zip(actual, generic))
    return {
        "D": D,
        "h": h,
        "T": T,
        "target_R": target_R,
        "Rmax": Rmax,
        "generic": generic,
        "actual": actual,
        "delay": delay,
    }


def main():
    parser = ArgumentParser()
    parser.add_argument("--start", type=int, default=5)
    parser.add_argument("--through", type=int, default=40)
    parser.add_argument("--primes", type=int, nargs="+", default=[1_000_003, 1_000_033])
    parser.add_argument("--all-prefixes", action="store_true")
    parser.add_argument("--extra-depth", type=int, default=8)
    args = parser.parse_args()

    maximum_delay = -1
    maximizers = []
    for D in range(args.start, args.through + 1):
        item = record(D, args.primes, args.all_prefixes, args.extra_depth)
        if item is None:
            continue
        local = max(item["delay"])
        if local > maximum_delay:
            maximum_delay = local
            maximizers = [(D, i + 1) for i, value in enumerate(item["delay"]) if value == local]
        elif local == maximum_delay:
            maximizers.extend((D, i + 1) for i, value in enumerate(item["delay"]) if value == local)
        assert item["actual"][item["target_R"] - 1] <= item["h"] - 1
        print(
            f"D={D:2d} h={item['h']:2d} R*={item['target_R']:2d} "
            f"g={item['generic']} a={item['actual']} delay={item['delay']}"
        )
    print(f"MAX_DELAY={maximum_delay} MAXIMIZERS={maximizers}")


if __name__ == "__main__":
    main()
