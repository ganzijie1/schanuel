#!/usr/bin/env python3
"""Verify the explicit Weyl--grid twisted tensor differential.

Normal forms are

    z_u^i z_v^j f(D_u,D_v),

with D_i z_i-z_i D_i=1.  Thus this checker does not replace the Weyl
algebra by a commutative polynomial ring.  It checks every exterior state
of the two-variable grid Koszul complex for actual Ferrers exponents.
"""

from __future__ import annotations

from dataclasses import dataclass
from functools import lru_cache
from math import comb

import sympy as sp


Du, Dv = sp.symbols("D_u D_v")


@dataclass(frozen=True)
class Op:
    # tuple entries are (z_u power, z_v power, polynomial in D_u,D_v)
    terms: tuple

    @staticmethod
    def make(data):
        out = {}
        for zu, zv, value in data:
            value = sp.expand(value)
            if value:
                out[(zu, zv)] = sp.expand(out.get((zu, zv), 0) + value)
        return Op(tuple((zu, zv, value) for (zu, zv), value in sorted(out.items()) if value))

    @staticmethod
    def scalar(value):
        return Op.make(((0, 0, value),))

    def __add__(self, other):
        return Op.make(self.terms + other.terms)

    def __neg__(self):
        return Op.make((zu, zv, -value) for zu, zv, value in self.terms)

    def __sub__(self, other):
        return self + (-other)

    def __mul__(self, other):
        """Composition: self after other, in exact Weyl normal form."""
        result = []
        for au, av, f in self.terms:
            for bu, bv, g in other.terms:
                for ku in range(bu + 1):
                    for kv in range(bv + 1):
                        derivative = sp.diff(f, Du, ku, Dv, kv)
                        coefficient = comb(bu, ku) * comb(bv, kv)
                        result.append(
                            (au + bu - ku, av + bv - kv, coefficient * derivative * g)
                        )
        return Op.make(result)

    def is_zero(self):
        return not self.terms


ZERO = Op.make(())


def z_u():
    return Op.make(((1, 0, 1),))


def z_v():
    return Op.make(((0, 1, 1),))


def add_term(linear, state, coefficient):
    value = linear.get(state, ZERO) + coefficient
    if value.is_zero():
        linear.pop(state, None)
    else:
        linear[state] = value


def relation_power(c, H):
    mu = min(H, max(H - c - 1, (H + c) // 2))
    return mu + 1


@lru_cache(maxsize=None)
def polynomial_P(L, variable):
    value = sp.Integer(1)
    for root in range(2 * L + 1):
        value *= variable - root
    return sp.expand(value)


@lru_cache(maxsize=None)
def edge_coefficients(L, c, H, chart, grid_mask, Pu, Pv):
    rn = relation_power(c + 1, H)
    rl = relation_power(c, H)
    rd = relation_power(c, H - 1)
    R = max(rn, rl, rd + 1)
    a = R - rd
    assert a >= 1

    if chart == "lower":
        P, variable, z, relevant_bit = Pv, Dv, z_v(), 2
    else:
        P, variable, z, relevant_bit = Pu, Du, z_u(), 1
    Pprime = sp.diff(P, variable)

    north = Op.scalar(P ** (R - rn))
    left = -Op.scalar(P ** (R - rl))
    B = z * Op.scalar(P**a) + Op.scalar(R * Pprime * P ** (a - 1))
    # The grid-positive lift is B-C, C=P'P^(a-1).  Since the edge
    # coefficient is -B, its lifted coefficient is -B+C.
    if grid_mask & relevant_bit:
        B = B - Op.scalar(Pprime * P ** (a - 1))
    down = -B
    return {"N": north, "L": left, "D": down}, (R, a, Pprime, P, z)


def grid_boundary(mask, Pu, Pv):
    values = (Op.scalar(Pu), Op.scalar(Pv))
    out = []
    position = 0
    for bit, value in enumerate(values):
        if mask & (1 << bit):
            sign = -1 if position % 2 else 1
            out.append((mask ^ (1 << bit), value if sign == 1 else -value))
            position += 1
    return out


def differential(linear, L, c, H, Pu, Pv):
    out = {}
    for (chart, ferrers_degree, label, mask), coefficient in linear.items():
        if ferrers_degree == 1:
            edge, _ = edge_coefficients(L, c, H, chart, mask, Pu, Pv)
            for vertex, value in edge.items():
                add_term(out, (chart, 0, vertex, mask), value * coefficient)

        total_sign = -1 if ferrers_degree == 1 else 1
        for new_mask, value in grid_boundary(mask, Pu, Pv):
            if total_sign == -1:
                value = -value
            add_term(out, (chart, ferrers_degree, label, new_mask), value * coefficient)
    return out


def reflect_operator(operator):
    return Op.make(
        (zv, zu, value.xreplace({Du: Dv, Dv: Du}))
        for zu, zv, value in operator.terms
    )


def reflect_linear(linear):
    """Swap the charts and gamma_u,gamma_v, including wedge orientation."""
    out = {}
    for (chart, degree, label, mask), coefficient in linear.items():
        new_chart = "upper" if chart == "lower" else "lower"
        new_mask = ((mask & 1) << 1) | ((mask & 2) >> 1)
        sign = -1 if mask == 3 else 1
        value = reflect_operator(coefficient)
        if sign == -1:
            value = -value
        add_term(out, (new_chart, degree, label, new_mask), value)
    return out


def check_one_edge(L, c, H):
    Pu = polynomial_P(L, Du)
    Pv = polynomial_P(L, Dv)
    checked = 0

    for chart in ("lower", "upper"):
        # Check the literal obstruction and its factorization through the
        # corresponding Koszul boundary.
        _, (R, a, Pprime, P, z) = edge_coefficients(L, c, H, chart, 0, Pu, Pv)
        B = z * Op.scalar(P**a) + Op.scalar(R * Pprime * P ** (a - 1))
        C = Op.scalar(Pprime * P ** (a - 1))
        assert Op.scalar(P) * B - B * Op.scalar(P) == Op.scalar(Pprime * P**a)
        assert Op.scalar(P) * (B - C) == B * Op.scalar(P)

        for mask in range(4):
            state = {(chart, 1, "E", mask): Op.scalar(1)}
            first = differential(state, L, c, H, Pu, Pv)
            second = differential(first, L, c, H, Pu, Pv)
            assert not second, (L, c, H, chart, mask, second)
            checked += 1

        # Pure grid states also square to zero, independently at each of
        # the three Ferrers target vertices.
        for vertex in ("N", "L", "D"):
            for mask in range(4):
                state = {(chart, 0, vertex, mask): Op.scalar(1)}
                assert not differential(
                    differential(state, L, c, H, Pu, Pv), L, c, H, Pu, Pv
                )
                checked += 1

    # Reflection is a chain map only with gamma_u gamma_v sent to its
    # negative.  Check this independently rather than merely checking the
    # upper and lower blocks in isolation.
    for mask in range(4):
        state = {("lower", 1, "E", mask): Op.scalar(1)}
        left = reflect_linear(differential(state, L, c, H, Pu, Pv))
        right = differential(reflect_linear(state), L, c, H, Pu, Pv)
        assert left == right, (L, c, H, mask, left, right)
        checked += 1
    return checked


if __name__ == "__main__":
    checked = 0
    edges = 0
    for L in range(2, 6):
        for c in range(L - 1):
            for H in range(1, 3 * L + 1):
                checked += check_one_edge(L, c, H)
                edges += 1
    print(
        "PASS: exact two-variable Weyl normal forms verify the twisted "
        f"Ferrers-grid differential on {checked} states from {edges} actual "
        "edges; both reflected charts satisfy D^2=0"
    )
