#!/usr/bin/env python3
"""Reconnaissance for the unexcluded moving-tail Catalan family.

The endpoint and beta data are constructed exactly.  A double-precision
grid scan locates candidates, and the best candidates are reevaluated with
mpmath.  This is an analytic reconnaissance tool, not an irrationality
proof.
"""

from __future__ import annotations

import argparse
import importlib.util
from fractions import Fraction
from math import factorial, lcm, log
from pathlib import Path

import mpmath as mp
import numpy as np
from flint import arb, arb_mat, ctx


HERE = Path(__file__).resolve().parent


def load(name: str, filename: str):
    spec = importlib.util.spec_from_file_location(name, HERE / filename)
    module = importlib.util.module_from_spec(spec)
    assert spec.loader is not None
    spec.loader.exec_module(module)
    return module


CAT = load("catalan_rows_2086", "explore-cauchy-lift-catalan-rows.py")


def derangements(limit: int) -> list[int]:
    values = [0] * (limit + 1)
    values[0] = 1
    if limit:
        values[1] = 0
    for n in range(2, limit + 1):
        values[n] = (n - 1) * (values[n - 1] + values[n - 2])
    return values


def endpoint_fast(poly, m: int, at_one: bool, facts, ders) -> int:
    total = 0
    for (degree,), coefficient in poly.terms():
        index = degree + m
        moment = ders[index] if at_one else facts[index]
        total += int(coefficient) * (-1) ** index * moment
    return total


def beta(m: int, k: int, b: int, q: int) -> Fraction:
    return Fraction(
        factorial(m + b + k) * factorial(q),
        factorial(m + b + k + q + 1),
    )


def sign_row(length: int, cutoff: int) -> np.ndarray:
    row = np.ones(length, dtype=np.float64)
    row[cutoff:] = -1.0
    return row


def cutoff(length: int, numerator: int, denominator: int) -> int:
    value = (length * numerator) // denominator
    return min(length - 1, max(1, value))


class Packet:
    def __init__(self, scale: int, exact_only: bool = False):
        self.scale = scale
        self.n = 48 * scale
        self.g = 4 * scale
        self.b = 7 * scale
        self.q = 4 * scale
        self.h = 2 * scale
        self.length = self.n + self.b + self.q
        cap_c = self.length + self.g
        p_rows, d_rows = CAT.catalan_rows(
            self.n, self.g, self.h, cap_c
        )
        max_degree = max(
            max(p.degree() for p in p_rows),
            max(d.degree() for d in d_rows if not d.is_zero),
        )
        facts = [factorial(j) for j in range(max_degree + self.length + 1)]
        ders = derangements(max_degree + self.length)

        endpoint_exact = lambda rows, at_one: [
            [endpoint_fast(row, m, at_one, facts, ders)
             for m in range(self.length)]
            for row in rows
        ]
        self.pa_exact = endpoint_exact(p_rows, True)
        self.pb_exact = endpoint_exact(p_rows, False)
        self.da_exact = endpoint_exact(d_rows, True)
        self.db_exact = endpoint_exact(d_rows, False)
        if not exact_only:
            self.pa = np.array(self.pa_exact, dtype=np.float64)
            self.pb = np.array(self.pb_exact, dtype=np.float64)
            self.da = np.array(self.da_exact, dtype=np.float64)
            self.db = np.array(self.db_exact, dtype=np.float64)

        vf = [[beta(m, k, self.b, self.q) for k in range(self.n)]
              for m in range(self.length)]
        wf = [[beta(m, k, self.b + 1, self.q) for k in range(self.n)]
              for m in range(self.length)]
        self.vf_exact = vf
        self.wf_exact = wf
        if not exact_only:
            self.v = np.array([[float(x) for x in row] for row in vf])
            self.w = np.array([[float(x) for x in row] for row in wf])
        deltas = []
        for k in range(self.n):
            delta = 1
            for m in range(self.length):
                delta = lcm(delta, vf[m][k].denominator, wf[m][k].denominator)
            deltas.append(delta)
        self.deltas_exact = deltas
        self.log_denominator = sum(log(delta) for delta in deltas)
        if not exact_only:
            self.s = float(mp.e + mp.pi)
            self.p_part = (self.s * self.pa - self.pb) @ self.v
            self.d_moments = self.s * self.da - self.db

    @staticmethod
    def _arb_fraction(value: Fraction) -> arb:
        return arb(value.numerator) / value.denominator

    def exact_row_cache(self, bits: int):
        """Evaluate every row/cutoff choice using exact rational sums."""
        ctx.prec = bits
        sval = arb(1).exp() + arb.pi()
        cache = []
        for r in range(self.n):
            pa = []
            pb = []
            for k in range(self.n):
                pa.append(sum(
                    Fraction(self.pa_exact[r][m]) * self.vf_exact[m][k]
                    for m in range(self.length)
                ))
                pb.append(sum(
                    Fraction(self.pb_exact[r][m]) * self.vf_exact[m][k]
                    for m in range(self.length)
                ))
            prefix_a = [[Fraction(0) for _ in range(self.n)]]
            prefix_b = [[Fraction(0) for _ in range(self.n)]]
            for m in range(self.length):
                prefix_a.append([
                    prefix_a[-1][k]
                    + Fraction(self.da_exact[r][m]) * self.wf_exact[m][k]
                    for k in range(self.n)
                ])
                prefix_b.append([
                    prefix_b[-1][k]
                    + Fraction(self.db_exact[r][m]) * self.wf_exact[m][k]
                    for k in range(self.n)
                ])
            total_a, total_b = prefix_a[-1], prefix_b[-1]
            row_choices = []
            for cut in range(self.length + 1):
                row = []
                for k in range(self.n):
                    a = pa[k] + 2 * prefix_a[cut][k] - total_a[k]
                    b = pb[k] + 2 * prefix_b[cut][k] - total_b[k]
                    row.append(sval * self._arb_fraction(a) - self._arb_fraction(b))
                row_choices.append(row)
            cache.append(row_choices)
        return cache

    def exact_selected_row_cache(self, cuts, bits: int):
        """Evaluate only the requested cutoffs, avoiding the full O(L) cache.

        This is the same exact rational prefix construction as
        ``exact_row_cache``.  It is intended for higher-scale scans where a
        fixed-density grid uses only a small subset of the L+1 cutoffs.
        """
        ctx.prec = bits
        selected_cuts = sorted(set(cuts) | {self.length})
        if selected_cuts[0] < 0 or selected_cuts[-1] > self.length:
            raise ValueError("cutoff outside [0, length]")
        sval = arb(1).exp() + arb.pi()
        cache = []
        for r in range(self.n):
            pa = []
            pb = []
            for k in range(self.n):
                pa.append(sum(
                    Fraction(self.pa_exact[r][m]) * self.vf_exact[m][k]
                    for m in range(self.length)
                ))
                pb.append(sum(
                    Fraction(self.pb_exact[r][m]) * self.vf_exact[m][k]
                    for m in range(self.length)
                ))

            prefix_a = [Fraction(0) for _ in range(self.n)]
            prefix_b = [Fraction(0) for _ in range(self.n)]
            rows = {}
            next_index = 0
            for cut in range(self.length + 1):
                if cut == selected_cuts[next_index]:
                    rows[cut] = [
                        sval * self._arb_fraction(pa[k] + 2 * prefix_a[k])
                        - self._arb_fraction(pb[k] + 2 * prefix_b[k])
                        for k in range(self.n)
                    ]
                    next_index += 1
                    if next_index == len(selected_cuts):
                        break
                for k in range(self.n):
                    prefix_a[k] += (
                        Fraction(self.da_exact[r][cut])
                        * self.wf_exact[cut][k]
                    )
                    prefix_b[k] += (
                        Fraction(self.db_exact[r][cut])
                        * self.wf_exact[cut][k]
                    )

            total_a = prefix_a
            total_b = prefix_b
            # Rows above were formed as P + 2*prefix.  Subtract the complete
            # D-channel total to obtain P + (2*prefix-total), exactly matching
            # exact_row_cache.
            for cut in selected_cuts:
                rows[cut] = [
                    rows[cut][k]
                    - sval * self._arb_fraction(total_a[k])
                    + self._arb_fraction(total_b[k])
                    for k in range(self.n)
                ]
            cache.append(rows)
        return cache

    def exact_score(self, row_cache, core, start, end, core_flip=1, tail_flip=1):
        core_cut = cutoff(self.length, *core)
        start_cut = cutoff(self.length, *start)
        end_cut = cutoff(self.length, *end)
        rows = []
        tail = self.n - (2 * self.g + 1)
        for r in range(self.n):
            if r <= 2 * self.g:
                cut = core_cut
            else:
                j = r - (2 * self.g + 1)
                cut = (start_cut if tail <= 1 else
                       round(start_cut + (end_cut - start_cut) * j / (tail - 1)))
            selected = row_cache[r][cut]
            flip = core_flip if r <= 2 * self.g else tail_flip
            if flip == 1:
                rows.append(selected)
            else:
                all_minus = row_cache[r][0]
                all_plus = row_cache[r][self.length]
                rows.append([
                    all_minus[k] + all_plus[k] - selected[k]
                    for k in range(self.n)
                ])
        determinant = arb_mat(rows).det()
        if not determinant.is_finite() or determinant.contains(0):
            return None
        logdet = abs(determinant).log()
        log_denominator = sum((arb(delta).log() for delta in self.deltas_exact),
                              arb(0))
        energy = (
            logdet + log_denominator
            - self.g * self.g * arb(2).log()
        ) / (self.n * self.n)
        return energy, logdet / (self.n * self.n)

    def matrix(self, core, start, end) -> np.ndarray:
        core_cut = cutoff(self.length, *core)
        start_cut = cutoff(self.length, *start)
        end_cut = cutoff(self.length, *end)
        signs = np.empty((self.n, self.length), dtype=np.float64)
        signs[: 2 * self.g + 1] = sign_row(self.length, core_cut)
        tail = self.n - (2 * self.g + 1)
        for j, r in enumerate(range(2 * self.g + 1, self.n)):
            if tail <= 1:
                cut = start_cut
            else:
                cut = round(start_cut + (end_cut - start_cut) * j / (tail - 1))
            signs[r] = sign_row(self.length, cut)
        return self.p_part + (signs * self.d_moments) @ self.w

    def score(self, core, start, end):
        matrix = self.matrix(core, start, end)
        sign, logdet = np.linalg.slogdet(matrix)
        energy = (
            logdet + self.log_denominator - self.g * self.g * log(2)
        ) / (self.n * self.n)
        return energy, int(sign), logdet / (self.n * self.n)

    def refine(self, core, start, end, digits: int):
        mp.mp.dps = digits
        matrix = self.matrix(core, start, end)
        mm = mp.matrix([[mp.mpf(repr(matrix[r, k]))
                         for k in range(self.n)] for r in range(self.n)])
        logdet = mp.log(abs(mp.det(mm)))
        energy = (
            logdet + self.log_denominator - self.g * self.g * mp.log(2)
        ) / (self.n * self.n)
        return energy


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--scale", type=int, default=1)
    parser.add_argument("--keep", type=int, default=12)
    parser.add_argument("--precision", type=int, default=100)
    parser.add_argument("--arb-bits", type=int, default=1024)
    args = parser.parse_args()

    packet = Packet(args.scale)
    grid = ((1, 10), (3, 20), (1, 5), (1, 4), (3, 10), (7, 20), (2, 5), (9, 20))
    row_cache = packet.exact_row_cache(args.arb_bits)
    records = []
    for core_flip in (1, -1):
        for tail_flip in (1, -1):
            for core in grid:
                for start in grid:
                    for end in grid:
                        result = packet.exact_score(
                            row_cache, core, start, end, core_flip, tail_flip
                        )
                        if result is None:
                            continue
                        energy, raw = result
                        records.append((float(energy), core, start, end,
                                        core_flip, tail_flip, energy, raw))
    records.sort(key=lambda row: row[0])
    print({"parameters": (packet.n, packet.g, packet.length, packet.b,
                           packet.q, packet.h),
           "tested": len(records),
           "log_denominator_per_n2": packet.log_denominator / packet.n**2})
    for record in records[: args.keep]:
        _, core, start, end, core_flip, tail_flip, energy, raw = record
        print({"core": core, "tail_start": start, "tail_end": end,
               "core_flip": core_flip, "tail_flip": tail_flip,
               "core_energy": str(energy),
               "raw_logdet_per_n2": str(raw)})


if __name__ == "__main__":
    main()
