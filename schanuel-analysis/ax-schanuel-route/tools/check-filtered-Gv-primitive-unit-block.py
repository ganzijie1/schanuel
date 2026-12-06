#!/usr/bin/env python3
"""Exact filtered G_v border reduction and primitive Smith audit.

Finite audit only: no all-D conclusion is inferred.
"""

from argparse import ArgumentParser
from fractions import Fraction
from importlib.util import module_from_spec, spec_from_file_location
from pathlib import Path

HERE = Path(__file__).parent


def load(name, filename):
    spec = spec_from_file_location(name, HERE / filename)
    mod = module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


cut = load("ferrers_cutoffs", "check-integral-ferrers-cutoffs.py")
deep = load("deep_primitive_smith", "check-deep-primitive-normal-smith.py")


def D_smooth(n, D):
    n = abs(int(n))
    p = 2
    while p <= D:
        while n % p == 0:
            n //= p
        p += 1
    return n == 1


def newton_polynomials(order):
    answer = []
    current = [Fraction(1)]
    for node in order:
        answer.append(current)
        current = cut.mul(current, [Fraction(-node), Fraction(1)])
    return answer


def border_relations(D):
    order = cut.central_order(D)
    qs = [cut.q_polynomial(D, s) for s in range(D + 1)]
    lam = [len(qs[s]) - 1 for s in order]
    Bs = newton_polynomials(order)
    relations = []
    for v in range(D + 1):
        coeffs = {v: qs[order[v]]}
        for w in range(v + 1, D + 1):
            value = [Fraction(0)]
            for q in range(v, w):
                value = cut.add_scaled(
                    value, coeffs[q],
                    Fraction(cut.newton_value(order, q, w)),
                )
            remainder = cut.monic_remainder(value, qs[order[w]])
            denominator = cut.newton_value(order, w, w)
            coeffs[w] = [-x / denominator for x in remainder]

        row = {}
        for q in range(v, D + 1):
            for i, a in enumerate(coeffs[q]):
                for j, b in enumerate(Bs[q]):
                    if a and b:
                        row[i, j] = row.get((i, j), Fraction(0)) + a * b
        row = {mon: value for mon, value in row.items() if value}
        relations.append(row)
    return lam, relations


def audit_border(D):
    lam, relations = border_relations(D)
    h = deep.scan.ceil_two_thirds(D) + 1
    T = deep.scan.tau(D) - h
    high_to_high_entries = 0
    for v, row in enumerate(relations):
        lead = (lam[v], v)
        assert row.get(lead) == 1, (D, v, lead, row.get(lead))
        lead_degree = sum(lead)
        for mon, value in row.items():
            assert D_smooth(value.denominator, D), (D, v, mon, value)
            if mon == lead:
                continue
            degree = sum(mon)
            assert degree <= lead_degree, (D, v, lead, mon, value)
            if degree == lead_degree:
                # grlex K>S: equal degree and larger S exponent is lower.
                assert mon[1] > v, (D, v, lead, mon)
            # This is the low-to-high block of the border reduction matrix.
            if lead_degree < T:
                assert degree < T, (D, T, v, lead, mon, value)
            elif degree >= T:
                high_to_high_entries += 1
    return T, sum(len(row) for row in relations), high_to_high_entries


def main():
    ap = ArgumentParser()
    ap.add_argument("--through-D", type=int, default=18)
    args = ap.parse_args()
    records = []
    for D in range(1, args.through_D + 1):
        T, terms, high_entries = audit_border(D)
        smith = None
        if D >= 5:
            item = deep.record(D)
            assert item["denominator_large_part"] == 1, item
            assert item["large_part"] == 1, item
            assert item["adjacent_large_part"] == 1, item
            smith = item["smith"]
        records.append((D, T, terms, high_entries, smith))
        print(records[-1])
    print("PASS: exact G_v reduction has zero low-to-high block")
    print("PASS: tested primitive matrices reduce to A_D-unit Smith blocks")


if __name__ == "__main__":
    main()
