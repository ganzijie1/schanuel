#!/usr/bin/env python3
"""Growing-phase, sparse-support Catalan search for Note 2052.

The arithmetic is exact through construction of the primitive polynomial.
Only its final logarithmic evaluation at e+pi uses mpmath.  The exceptional
order-three value is additionally certified by rational interval arithmetic
in check-note2052-growing-catalan-families.py.
"""

from __future__ import annotations

import argparse
import importlib.util
from math import isqrt, lcm, log
from pathlib import Path

import mpmath as mp


HERE = Path(__file__).resolve().parent


def load(name: str, filename: str):
    spec = importlib.util.spec_from_file_location(name, HERE / filename)
    module = importlib.util.module_from_spec(spec)
    assert spec.loader is not None
    spec.loader.exec_module(module)
    return module


SCAN = load("scan2043_for_2052", "scan-note2043-signed-catalan-energy.py")
OLD = load("search1998_for_2052", "search-note1998-signed-ferrers-mkas.py")


PHASE_NAMES = (
    "affine-bilinear",
    "product",
    "diagonal-quadratic",
    "beatty-product-sqrt2",
    "coarse-product",
    "quadratic-over-n",
    "rational-beatty-577-408",
    "mixed-quadratic-over-2n1",
    "sheared-rank",
    "stair-bilinear",
    "anisotropic-quadratic",
    "quadrant",
    "slow-stair-bilinear",
    "ternary-stair-bilinear",
    "odd-grid-bilinear",
    "beatty-plus-stair",
    "beatty-product-sqrt3",
    "beatty-radius-sqrt5",
    "radial-plus-product",
    "ternary-shear",
)


def phase_exponent(kind: int, r: int, j: int, n: int, length: int) -> int:
    values = (
        r * j + r + j,
        (r + 1) * (j + 1),
        (r - j) ** 2 + j,
        isqrt(2 * ((r + 1) * (j + 1)) ** 2),
        ((r + 1) * (j + 1)) // max(1, n // 2),
        (r * r + j * j + r * j) // n,
        ((r + 1) * (j + 1) * 577) // 408,
        (3 * r * j + 2 * r * r + j * j) // (2 * n + 1),
        (r * (j + 1)) // n + j,
        (r + j) // 2 + (r * j) // (n + 1),
        (r * r + 3 * j * j + 5 * r * j) // (n + 1),
        1 if (2 * r - n) * (2 * j - length) >= 0 else 0,
        (r + j) // 2 + (r * j) // (2 * n + 1),
        (r + j) // 3 + (r * j) // (n + 1),
        (r + j) // 2 + ((2 * r + 1) * (2 * j + 1)) // (2 * n + 1),
        isqrt(2 * ((r + 1) * (j + 1)) ** 2) + (r + j) // 2,
        isqrt(3 * ((r + 1) * (j + 1)) ** 2),
        isqrt(5 * ((r + 1) ** 2 + (j + 1) ** 2)),
        (r * r + j * j) // (n + 1) + (r * j) // max(1, n // 2),
        (r + 2 * j) // 3 + (2 * r * j) // (3 * n + 1),
    )
    return values[kind]


def phase_mask(kind: int, n: int, length: int):
    return tuple(
        tuple(
            1 if phase_exponent(kind, r, j, n, length) % 2 == 0 else -1
            for j in range(length)
        )
        for r in range(n)
    )


def support_catalog(n: int):
    candidates = (
        ("consecutive", tuple(range(n))),
        ("even", tuple(2 * j for j in range(n))),
        ("beatty-sqrt2", tuple(isqrt(2 * j * j) for j in range(n))),
        ("quadratic-spread", tuple(j + j * j // n for j in range(n))),
        (
            "two-block",
            tuple(range((n + 1) // 2)) + tuple(range(2 * n, 2 * n + n // 2)),
        ),
        ("convex-pairs", tuple(j + (j // 2) ** 2 for j in range(n))),
    )
    for name, nodes in candidates:
        assert len(nodes) == n and len(set(nodes)) == n
        yield name, nodes


def unique(items):
    answer = []
    for item in items:
        if item not in answer:
            answer.append(item)
    return tuple(answer)


def weights_a(n: int):
    a = max(1, n // 3)
    return unique(((0, 0), (0, 1), (1, 0), (1, 1),
                   (a, 0), (0, a), (a, a), (n, 1)))


def weights_b(n: int):
    a = max(1, n // 3)
    return unique(((0, 0), (0, 1), (1, 0), (1, 1),
                   (a, 0), (0, a), (n, 0), (0, n), (n, n)))


def packet(n, g, h, cap_c, nodes, left, right, phase):
    nodes = tuple(nodes)
    pa, pb, da, db = OLD.endpoint_blocks(n, g, h, cap_c, nodes)
    mask = phase_mask(phase, n, len(nodes))
    c0 = [[0] * n for _ in range(n)]
    c1 = [[0] * n for _ in range(n)]
    denominator_product = 1
    for k in range(n):
        lv = [OLD.beta(m, k, *left) for m in nodes]
        rv = [OLD.beta(m, k, *right) for m in nodes]
        delta = 1
        for value in lv + rv:
            delta = lcm(delta, value.denominator)
        denominator_product *= delta
        for r in range(n):
            for j in range(len(nodes)):
                li = lv[j].numerator * (delta // lv[j].denominator)
                ri = (mask[r][j] * rv[j].numerator
                      * (delta // rv[j].denominator))
                c1[r][k] += pa[r][j] * li + da[r][j] * ri
                c0[r][k] -= pb[r][j] * li + db[r][j] * ri
    coefficients, content = SCAN.primitive(c0, c1)
    if len(coefficients) < 2 or sum(value != 0 for value in coefficients) < 2:
        return None
    value = mp.polyval(tuple(reversed(coefficients)), mp.e + mp.pi)
    primitive_energy = float(mp.log(abs(value)) / (n * n))
    content_credit = log(content) / (n * n)
    denominator_cost = log(denominator_product) / (n * n)
    raw_energy = primitive_energy + content_credit
    analytic_energy = raw_energy - denominator_cost
    return {
        "n": n,
        "g": g,
        "h": h,
        "C": cap_c,
        "nodes": nodes,
        "left": left,
        "right": right,
        "phase": phase,
        "phase_name": PHASE_NAMES[phase],
        "degree": len(coefficients) - 1,
        "coefficients": coefficients,
        "content": content,
        "denominator_product": denominator_product,
        "primitive_energy": primitive_energy,
        "analytic_energy": analytic_energy,
        "denominator_cost": denominator_cost,
        "content_credit": content_credit,
        "net_arithmetic_cost": denominator_cost - content_credit,
    }


BEST_A = {
    3: (0, 2, (1, 0), (0, 1), 9),
    4: (0, 3, (0, 0), (0, 0), 11),
    5: (0, 3, (0, 0), (0, 0), 4),
    6: (0, 4, (0, 0), (0, 0), 11),
    7: (0, 4, (0, 0), (0, 0), 17),
    8: (0, 5, (0, 1), (0, 0), 2),
    9: (0, 5, (0, 1), (1, 1), 0),
}


def recorded_a(n: int):
    h, cap_c, left, right, phase = BEST_A[n]
    return packet(n, (n - 1) // 2, h, cap_c, tuple(range(n)),
                  left, right, phase)


def scan_a(n: int):
    """Exhaust catalog A: growing phases and two polynomial scales."""
    g = (n - 1) // 2
    distance = max(g, n - 1 - g)
    best = None
    tested = nondegenerate = 0
    for h in (0, 1):
        for cap_c in (distance + 1, n + distance):
            for left in weights_a(n):
                for right in weights_a(n):
                    for phase in range(len(PHASE_NAMES)):
                        tested += 1
                        result = packet(
                            n, g, h, cap_c, tuple(range(n)),
                            left, right, phase,
                        )
                        if result is None:
                            continue
                        nondegenerate += 1
                        if best is None or result["primitive_energy"] < best["primitive_energy"]:
                            best = result
    return tested, nondegenerate, best


def scan_b(n: int):
    """Exhaust catalog B: six supports and small/double-scale beta weights."""
    g = (n - 1) // 2
    cap_c = max(g, n - 1 - g) + 1
    best = None
    tested = nondegenerate = 0
    for support_name, nodes in support_catalog(n):
        for left in weights_b(n):
            for right in weights_b(n):
                for phase in range(len(PHASE_NAMES)):
                    tested += 1
                    result = packet(n, g, 0, cap_c, nodes, left, right, phase)
                    if result is None:
                        continue
                    result["support_name"] = support_name
                    nondegenerate += 1
                    if best is None or result["primitive_energy"] < best["primitive_energy"]:
                        best = result
    return tested, nondegenerate, best


def print_recorded() -> None:
    print("catalog-A recorded envelope")
    for n in sorted(BEST_A):
        print(recorded_a(n))
    print("continuation of the exceptional stair-bilinear law")
    for n in range(3, 11):
        g = (n - 1) // 2
        cap_c = max(g, n - 1 - g) + 1
        print(packet(n, g, 0, cap_c, tuple(range(n)), (1, 0), (0, 1), 9))


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--mode", choices=("records", "scan-a", "scan-b", "full"),
                        default="records")
    parser.add_argument("--min-n", type=int, default=3)
    parser.add_argument("--max-n", type=int, default=8)
    parser.add_argument("--precision", type=int, default=100)
    args = parser.parse_args()
    mp.mp.dps = args.precision
    if args.mode == "records":
        print_recorded()
        return
    for n in range(args.min_n, args.max_n + 1):
        if args.mode in ("scan-a", "full"):
            print("A", n, scan_a(n), flush=True)
        if args.mode in ("scan-b", "full"):
            print("B", n, scan_b(n), flush=True)


if __name__ == "__main__":
    main()

