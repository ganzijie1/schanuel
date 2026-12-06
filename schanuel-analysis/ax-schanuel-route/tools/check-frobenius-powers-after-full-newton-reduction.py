#!/usr/bin/env python3
"""Audit Frobenius powers after complete central-Newton reduction.

For p>D, Q_p(K)=K^p-K has translated jet -z at every interpolation
node.  Hence the normal form of Q_p^r is independent of p.  The code
constructs the triangular Groebner relations directly over F_p, reduces
the powers, and records their first retained high-window terms.
"""

from __future__ import annotations

from math import comb
import sympy as sp


def ceil_two_thirds(D: int) -> int:
    h = 0
    while h**3 < D**2:
        h += 1
    return h


def tau(D: int) -> int:
    return ((D + 2) ** 2) // 4


def central_order(D: int) -> list[int]:
    if D % 2 == 0:
        d = D // 2
        return [d] + [x for j in range(1, d + 1) for x in (d - j, d + j)]
    d = (D - 1) // 2
    return [x for j in range(d + 1) for x in (d - j, d + 1 + j)]


def lengths(D: int) -> list[int]:
    return [(s + 1) * (D - s + 1) for s in central_order(D)]


def target_rank(D: int, h: int) -> int:
    return (tau(D) - h - 1) // (D + 1)


def trim(a: list[int], p: int) -> list[int]:
    while len(a) > 1 and a[-1] % p == 0:
        a.pop()
    return a


def add(a: list[int], b: list[int], p: int, scale: int = 1) -> list[int]:
    out = a[:] + [0] * max(0, len(b) - len(a))
    for i, x in enumerate(b):
        out[i] = (out[i] + scale * x) % p
    return trim(out, p)


def mul(a: list[int], b: list[int], p: int) -> list[int]:
    out = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        if x:
            for j, y in enumerate(b):
                out[i + j] = (out[i + j] + x * y) % p
    return trim(out, p)


def divmod_monic(a: list[int], divisor: list[int], p: int) -> tuple[list[int], list[int]]:
    remainder = a[:]
    quotient = [0] * max(1, len(a) - len(divisor) + 1)
    while len(remainder) >= len(divisor) and any(remainder):
        degree = len(remainder) - len(divisor)
        coefficient = remainder[-1] % p
        quotient[degree] = coefficient
        for i, x in enumerate(divisor):
            remainder[i + degree] = (remainder[i + degree] - coefficient * x) % p
        trim(remainder, p)
    return trim(quotient, p), trim(remainder, p)


def q_polynomial(D: int, s: int, p: int) -> list[int]:
    answer = [1]
    for k in range(s + 1):
        for _ in range(D - s + 1):
            answer = mul(answer, [(-k) % p, 1], p)
    return answer


def newton_value(order: list[int], v: int, w: int, p: int) -> int:
    answer = 1
    for ell in range(v):
        answer = answer * (order[w] - order[ell]) % p
    return answer


def groebner_relations(D: int, p: int):
    order = central_order(D)
    qs = [q_polynomial(D, s, p) for s in range(D + 1)]
    relations = []
    for v in range(D + 1):
        coeffs = {v: qs[order[v]]}
        for w in range(v + 1, D + 1):
            value = [0]
            for u in range(v, w):
                value = add(value, coeffs[u], p, newton_value(order, u, w, p))
            _, remainder = divmod_monic(value, qs[order[w]], p)
            denominator = newton_value(order, w, w, p)
            coeffs[w] = [(-x * pow(denominator, -1, p)) % p for x in remainder]
        relations.append([coeffs[w] for w in range(v, D + 1)])
    return relations


def frobenius_power(p: int, r: int) -> list[int]:
    answer = [0] * (p * r + 1)
    for a in range(r + 1):
        answer[r + a * (p - 1)] = ((-1) ** (r - a) * comb(r, a)) % p
    return trim(answer, p)


def normal_layers(D: int, p: int, r: int, relations=None) -> dict[int, list[int]]:
    relations = relations or groebner_relations(D, p)
    layers = {0: frobenius_power(p, r)}
    for w in range(D + 1):
        relation = relations[w]
        quotient, remainder = divmod_monic(layers.get(w, [0]), relation[0], p)
        layers[w] = remainder
        if any(quotient):
            for u in range(w + 1, D + 1):
                layers[u] = add(
                    layers.get(u, [0]), mul(quotient, relation[u - w], p), p, -1
                )
    return {v: f for v, f in layers.items() if any(f)}


def high_support(D: int, layers: dict[int, list[int]]) -> list[tuple[int, int]]:
    T = tau(D) - ceil_two_thirds(D) - 1
    return [(q, v) for v, f in layers.items() for q, x in enumerate(f) if x and q + v >= T]


def first_cell(support: list[tuple[int, int]]):
    return min(support, key=lambda cell: (sum(cell), cell[1], cell[0])) if support else None


def audit_local_jet_identity() -> None:
    # At every node and to every permitted jet order, Q_p(k+z)^r=(-z)^r.
    # This is the associated-graded statement before coefficient resonances.
    for D in range(5, 30):
        for p in list(sp.primerange(D + 1, 3 * D + 10))[:2]:
            R = target_rank(D, ceil_two_thirds(D) + 1)
            for r in range(1, R + 1):
                for s in range(D + 1):
                    m = D - s + 1
                    for k in range(s + 1):
                        # Expand (k+z)^p-(k+z) and check every retained
                        # coefficient, rather than merely invoking Frobenius.
                        jet = []
                        for j in range(m):
                            value = comb(p, j) * pow(k, p - j, p)
                            if j == 0:
                                value -= k
                            if j == 1:
                                value -= 1
                            jet.append(value % p)
                        assert jet == [0, p - 1] + [0] * (m - 2) if m >= 2 else jet == [0]


def audit_first_cells(through_D: int = 14):
    records = []
    collisions = []
    for D in range(5, through_D + 1):
        h = ceil_two_thirds(D) + 1
        T = tau(D) - h
        lam0 = lengths(D)[0]
        R = target_rank(D, h)
        for p in sp.primerange(D + 1, T):
            hard = [r for r in range(1, R + 1) if p * r >= lam0]
            if not hard:
                continue
            relations = groebner_relations(D, p)
            rows = []
            for r in hard:
                support = high_support(D, normal_layers(D, p, r, relations))
                rows.append((r, min((v for _, v in support), default=None),
                             first_cell(support), len(support)))
            seen = {}
            for row in rows:
                if row[2] is not None and row[2] in seen:
                    collisions.append((D, p, seen[row[2]], row))
                seen[row[2]] = row
            records.append((D, p, T, lam0, R, rows))
    return records, collisions


def main() -> None:
    audit_local_jet_identity()
    records, collisions = audit_first_cells()
    print("PASS: Q_p^r has the universal associated-graded local jet (-z)^r")
    if collisions:
        print("FIRST FIRST-CELL COLLISION:", collisions[0])
    else:
        print("PASS: no first-cell collision in hard powers through D=14")
    print("boundary records:")
    for record in records[-5:]:
        print(record)


if __name__ == "__main__":
    main()
