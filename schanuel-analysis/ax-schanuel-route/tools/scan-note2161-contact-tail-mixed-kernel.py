#!/usr/bin/env python3
"""Exact low-order scan of the Catalan contact-tail gauge for e + pi."""

from __future__ import annotations

import importlib.util
from fractions import Fraction
from functools import lru_cache
from math import lcm
from pathlib import Path

import mpmath as mp
import sympy as sp

HERE = Path(__file__).resolve().parent


def load(name: str, filename: str):
    spec = importlib.util.spec_from_file_location(name, HERE / filename)
    module = importlib.util.module_from_spec(spec)
    assert spec.loader is not None
    spec.loader.exec_module(module)
    return module


OLD = load("old2161", "search-note1998-signed-ferrers-mkas.py")
SCAN = load("scan2161", "scan-note2043-signed-catalan-energy.py")

t = sp.symbols("t")


def qfrac(value) -> Fraction:
    value = sp.cancel(value)
    assert value.is_Rational
    return Fraction(int(value.p), int(value.q))


@lru_cache(maxsize=None)
def contact_tail(C: int, h: int, d: int, T: int) -> tuple[Fraction, ...]:
    """Coefficients at degrees C+d,...,C+d+T-1 of t R/f."""
    f = sp.sqrt(1 - t**2)
    w = t / (1 + f)
    residual = (1 - t) ** h * t**C * w**d / f
    start = C + d
    series = sp.series(residual, t, 0, start + T).removeO().expand()
    assert all(series.coeff(t, j) == 0 for j in range(start))
    return tuple(qfrac(series.coeff(t, start + j)) for j in range(T))


PHASES = (
    "constant",
    "tail-alternating",
    "row-alternating",
    "checkerboard",
    "moving-step",
    "reverse-moving-step",
    "middle-window",
    "diagonal-band",
)


def phase(kind: int, r: int, j: int, n: int, g: int, T: int) -> int:
    rr = r - g
    rows = n - g
    if kind == 0:
        return 1
    if kind == 1:
        return -1 if j % 2 else 1
    if kind == 2:
        return -1 if rr % 2 else 1
    if kind == 3:
        return -1 if (rr + j) % 2 else 1
    if kind == 4:
        cut = ((rr + 1) * T) // (rows + 1)
        return 1 if j <= cut else -1
    if kind == 5:
        cut = ((rows - rr) * T) // (rows + 1)
        return 1 if j <= cut else -1
    if kind == 6:
        return 1 if abs(2 * j - (T - 1)) <= max(1, T // 2) else -1
    return 1 if abs(j * rows - rr * max(1, T - 1)) <= rows else -1


def gauge_entry(
    n: int, g: int, C: int, h: int, T: int, b: int, q: int,
    kind: int, amplitude: int, r: int, k: int,
) -> Fraction:
    if r < g:
        return Fraction(0)
    d = r - g
    coeffs = contact_tail(C, h, d, T)
    start = C + d
    answer = Fraction(0)
    for j, coefficient in enumerate(coeffs):
        signed = amplitude * phase(kind, r, j, n, g, T) * coefficient
        answer += signed * OLD.beta(start + j, k, b, q)
    return answer


def packet(n: int, T: int, b: int, q: int, kind: int, amplitude: int):
    g = max(1, n // 4)
    h = 0
    C = max(g, n - 1 - g) + 1
    nodes = tuple(range(n))
    pa, pb, da, db = OLD.endpoint_blocks(n, g, h, C, nodes)

    c0 = [[0] * n for _ in range(n)]
    c1 = [[0] * n for _ in range(n)]
    denominator_product = 1
    for k in range(n):
        left = [OLD.beta(m, k, 0, 1) for m in nodes]
        right = [OLD.beta(m, k, 1, 1) for m in nodes]
        gauges = [gauge_entry(n, g, C, h, T, b, q, kind, amplitude, r, k)
                  for r in range(n)]
        delta = 1
        for value in left + right + gauges:
            delta = lcm(delta, value.denominator)
        denominator_product *= delta

        for r in range(n):
            for j in range(n):
                lv = left[j].numerator * (delta // left[j].denominator)
                rv = right[j].numerator * (delta // right[j].denominator)
                c1[r][k] += pa[r][j] * lv + da[r][j] * rv
                c0[r][k] -= pb[r][j] * lv + db[r][j] * rv
            gv = gauges[r].numerator * (delta // gauges[r].denominator)
            c0[r][k] += gv

    coefficients, content = SCAN.primitive(c0, c1)
    if not coefficients:
        return None
    value = mp.polyval(tuple(reversed(coefficients)), mp.e + mp.pi)
    return {
        "n": n,
        "T": T,
        "b": b,
        "q": q,
        "phase": PHASES[kind],
        "amplitude": amplitude,
        "coefficients": coefficients,
        "content": content,
        "denominator_product": denominator_product,
        "energy": float(mp.log(abs(value)) / (n * n)),
    }


def main() -> None:
    mp.mp.dps = 100
    for n in range(3, 7):
        records = []
        for T in range(1, 5):
            for b in range(3):
                for q in range(3):
                    for kind in range(len(PHASES)):
                        for amplitude in (-2, -1, 1, 2):
                            record = packet(n, T, b, q, kind, amplitude)
                            if record is not None:
                                records.append(record)
        records.sort(key=lambda item: item["energy"])
        print(f"n={n} tested={len(records)}")
        for record in records[:5]:
            print(record)


if __name__ == "__main__":
    main()
