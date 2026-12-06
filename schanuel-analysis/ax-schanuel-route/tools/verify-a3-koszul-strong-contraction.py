#!/usr/bin/env python3
"""Exact strong contraction of the finite mu_4 rectangle Koszul complex.

For P=Q=L+1 we restrict the Koszul resolution to the finite multidegree
box 0<=degree_x,degree_y<=2L+1.  The matrices are integral and sparse.
The script constructs d, i, p, h for L=1,2,3 and verifies every strong
deformation retract identity over Z (not only modulo a prime).
"""

from dataclasses import dataclass
import sympy as sp


@dataclass
class Model:
    L: int
    c0: list
    c1: list
    c2: list
    homology: list
    d1: sp.Matrix
    d2: sp.Matrix
    inclusion: sp.Matrix
    projection: sp.Matrix
    h0: sp.Matrix
    h1: sp.Matrix


def character(label, L):
    state, a, b = label
    P = L + 1
    shift = {"1": 0, "ex": P, "ey": -P, "exy": 0}[state]
    return (a - b + shift) % 4


def matrix(rows, columns, entries):
    answer = sp.zeros(len(rows), len(columns))
    row_index = {label: i for i, label in enumerate(rows)}
    column_index = {label: i for i, label in enumerate(columns)}
    for row, column, value in entries:
        answer[row_index[row], column_index[column]] = value
    return answer


def build(L):
    P = L + 1
    top = 2 * L + 1
    c0 = [("1", a, b) for a in range(top + 1) for b in range(top + 1)]
    c1 = (
        [("ex", a, b) for a in range(P) for b in range(top + 1)]
        + [("ey", a, b) for a in range(top + 1) for b in range(P)]
    )
    c2 = [("exy", a, b) for a in range(P) for b in range(P)]
    homology = [("H", a, b) for a in range(P) for b in range(P)]

    d1_entries = []
    for state, a, b in c1:
        target = ("1", a + P, b) if state == "ex" else ("1", a, b + P)
        d1_entries.append((target, (state, a, b), 1))
    d1 = matrix(c0, c1, d1_entries)

    # d(ex wedge ey)=x^P ey-y^P ex.
    d2_entries = []
    for source in c2:
        _, a, b = source
        d2_entries.append((("ey", a + P, b), source, 1))
        d2_entries.append((("ex", a, b + P), source, -1))
    d2 = matrix(c1, c2, d2_entries)

    inclusion = matrix(
        c0,
        homology,
        [(('1', a, b), ('H', a, b), 1) for a in range(P) for b in range(P)],
    )
    projection = matrix(
        homology,
        c0,
        [(('H', a, b), ('1', a, b), 1) for a in range(P) for b in range(P)],
    )

    # Prefer division by x^P on the double-high quadrant.
    h0_entries = []
    for target in c0:
        _, a, b = target
        if a >= P:
            h0_entries.append((("ex", a - P, b), target, 1))
        elif b >= P:
            h0_entries.append((("ey", a, b - P), target, 1))
    h0 = matrix(c1, c0, h0_entries)

    h1_entries = []
    for source in c1:
        state, a, b = source
        if state == "ey" and a >= P:
            h1_entries.append((("exy", a - P, b), source, 1))
    h1 = matrix(c2, c1, h1_entries)

    return Model(L, c0, c1, c2, homology, d1, d2, inclusion, projection, h0, h1)


def verify(model):
    z00 = sp.zeros(len(model.c0), len(model.c0))
    z11 = sp.zeros(len(model.c1), len(model.c1))
    z22 = sp.zeros(len(model.c2), len(model.c2))
    assert model.d1 * model.d2 == sp.zeros(len(model.c0), len(model.c2))
    assert model.d1 * model.h0 == sp.eye(len(model.c0)) - model.inclusion * model.projection
    assert model.h0 * model.d1 + model.d2 * model.h1 == sp.eye(len(model.c1))
    assert model.h1 * model.d2 == sp.eye(len(model.c2))
    assert model.h1 * model.h0 == sp.zeros(len(model.c2), len(model.c0))
    assert model.h0 * model.inclusion == sp.zeros(len(model.c1), len(model.homology))
    assert model.projection * model.d1 == sp.zeros(len(model.homology), len(model.c1))
    assert model.projection * model.inclusion == sp.eye(len(model.homology))

    # Every nonzero entry preserves the adjusted mu_4 character.
    for differential, rows, columns in (
        (model.d1, model.c0, model.c1),
        (model.d2, model.c1, model.c2),
        (model.h0, model.c1, model.c0),
        (model.h1, model.c2, model.c1),
    ):
        for row, column in differential.todok().keys():
            assert character(rows[row], model.L) == character(columns[column], model.L)

    # Gorenstein endpoint pairing on H: (a,b)<->(L-a,L-b).
    complements = {(a, b): (model.L - a, model.L - b)
                   for a in range(model.L + 1) for b in range(model.L + 1)}
    assert len(set(complements.values())) == len(complements)
    return complements


for L in (1, 2, 3):
    model = build(L)
    complements = verify(model)
    counts = {r: 0 for r in range(4)}
    for label in model.homology:
        _, a, b = label
        counts[(a - b) % 4] += 1
    print(
        f"L={L} dims=({len(model.c2)},{len(model.c1)},{len(model.c0)}) "
        f"H0={len(model.homology)} ranks=({model.d2.rank()},{model.d1.rank()}) "
        f"characters={counts} entries={{0,+1,-1}}"
    )
    print("  endpoint_order=", sorted(complements, key=lambda ab: (ab[0] + ab[1], ab[0], ab[1])))
    print("  dual_order=", [complements[ab] for ab in sorted(complements, key=lambda ab: (ab[0] + ab[1], ab[0], ab[1]))])

print("PASS: d h+h d=1-i p and all side conditions hold integrally.")
