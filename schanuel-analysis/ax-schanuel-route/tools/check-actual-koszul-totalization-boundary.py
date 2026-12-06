#!/usr/bin/env python3
"""Audit the three-factor Koszul signs and the actual Hermite comparison.

There are deliberately two different checks here.

* With central coefficients, the Ferrers two-term presentation and the two
  ordinary Koszul complexes have the usual signed tensor differential.
* In the actual lower chart the Ferrers coefficients lie in the Weyl algebra
  Q<z,D>/(Dz-zD-1).  The grid multiplier P(D) is not central.  The naive
  tensor square therefore has a nonzero mixed commutator.  Actual Hermite
  carriers still give a comparison square, because one first applies the
  row operator and only then divides its spectral transform by P(v).
"""

from __future__ import annotations

import importlib.util
from fractions import Fraction
from pathlib import Path

import sympy as sp


HERE = Path(__file__).resolve().parent


def load(filename: str, name: str):
    spec = importlib.util.spec_from_file_location(name, HERE / filename)
    assert spec is not None and spec.loader is not None
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


EDGE = load("check-ferrers-weyl-edge-syzygies.py", "actual_total_edge")
CARRIER = load("check-actual-chart-grid-carriers.py", "actual_total_carrier")


fx, fy, gu, gv, ferrers = sp.symbols("f_x f_y g_u g_v delta")


def add(out, state, coefficient):
    value = sp.expand(out.get(state, 0) + coefficient)
    if value:
        out[state] = value
    elif state in out:
        del out[state]


def koszul(mask: int, values):
    out = {}
    position = 0
    for bit, value in enumerate(values):
        if mask & (1 << bit):
            add(out, mask ^ (1 << bit), (-1) ** position * value)
            position += 1
    return out


def total_d(state):
    """State=(Ferrers mask, amplitude mask, grid mask)."""
    fmask, amask, gmask = state
    out = {}
    for new, coefficient in koszul(fmask, (ferrers,)).items():
        add(out, (new, amask, gmask), coefficient)
    fdegree = fmask.bit_count()
    for new, coefficient in koszul(amask, (fx, fy)).items():
        add(out, (fmask, new, gmask), (-1) ** fdegree * coefficient)
    adegree = amask.bit_count()
    for new, coefficient in koszul(gmask, (gu, gv)).items():
        add(
            out,
            (fmask, amask, new),
            (-1) ** (fdegree + adegree) * coefficient,
        )
    return out


def apply_total(linear):
    out = {}
    for state, scalar in linear.items():
        for target, coefficient in total_d(state).items():
            add(out, target, scalar * coefficient)
    return out


def check_central_totalization():
    for fmask in range(2):
        for amask in range(4):
            for gmask in range(4):
                state = (fmask, amask, gmask)
                assert apply_total(total_d(state)) == {}, state

    # Three representative mixed boundaries, fixing all sign conventions.
    assert total_d((1, 1, 0)) == {
        (0, 1, 0): ferrers,
        (1, 0, 0): -fx,
    }
    assert total_d((0, 1, 1)) == {
        (0, 0, 1): fx,
        (0, 1, 0): -gu,
    }
    assert total_d((1, 1, 1)) == {
        (0, 1, 1): ferrers,
        (1, 0, 1): -fx,
        (1, 1, 0): gu,
    }


def check_weyl_obstruction():
    """Check [P,z P^a+R P' P^(a-1)]=P'P^a != 0."""
    D, z = sp.symbols("D z")
    P = D * (D - 1) * (D - 2) * (D - 3) * (D - 4)
    Pprime = sp.diff(P, D)
    for exponent in range(1, 7):
        # Normal forms have z on the left.  P*z = z*P+P'.
        R = exponent + 3
        p_times_b = z * P ** (exponent + 1) + Pprime * P**exponent
        p_times_b += R * Pprime * P**exponent
        b_times_p = z * P ** (exponent + 1)
        b_times_p += R * Pprime * P**exponent
        commutator = sp.expand(p_times_b - b_times_p)
        assert sp.expand(commutator - Pprime * P**exponent) == 0
        assert commutator != 0


def add_scaled(target, source, scalar=Fraction(1)):
    for label, value in source.items():
        EDGE.BASE.add_term(target, label, scalar * value)


def actual_edge_terms(L: int, c: int, H: int, q: int):
    """Return the four already-operated Hermite rows in one Ferrers edge."""
    P = list(EDGE.annihilator(L))
    Pprime = [(j + 1) * P[j + 1] for j in range(len(P) - 1)]
    rn = EDGE.relation_power(c + 1, H)
    rl = EDGE.relation_power(c, H)
    rd = EDGE.relation_power(c, H - 1)
    power = max(rn, rl, rd + 1)

    new = lambda shift: EDGE.ferrers_relation(L, c + 1, H, shift)
    left = lambda shift: EDGE.ferrers_relation(L, c, H, shift)
    down = lambda shift: EDGE.ferrers_relation(L, c, H - 1, shift)
    terms = [
        EDGE.apply_operator(new, EDGE.operator_power(L, power - rn), q),
        {},
        {},
        {},
    ]
    add_scaled(
        terms[1],
        EDGE.apply_operator(left, EDGE.operator_power(L, power - rl), q),
        -1,
    )
    if q > 0:
        add_scaled(
            terms[2],
            EDGE.apply_operator(down, EDGE.operator_power(L, power - rd), q - 1),
            -1,
        )
    derivative = EDGE.LAYER.multiply(
        Pprime, EDGE.operator_power(L, power - 1 - rd)
    )
    add_scaled(terms[3], EDGE.apply_operator(down, derivative, q), -power)
    return terms


def check_actual_carrier_square():
    """Apply rows first, then spectral transform and monic division."""
    checked = 0
    for L in (3, 4):
        divisor = list(EDGE.annihilator(L))
        for c in range(min(2, L - 1)):
            for H in range(1, min(7, 3 * L) + 1):
                for q in (0, 1):
                    terms = actual_edge_terms(L, c, H, q)
                    row_sum = {}
                    for term in terms:
                        add_scaled(row_sum, term)
                    assert not row_sum, (L, c, H, q, row_sum)

                    for i in range(L + 1):
                        for j in range(L + 1):
                            carrier_sum = {}
                            for term in terms:
                                spectral = CARRIER.spectral_polynomial(term, i, j)
                                quotient, remainder = CARRIER.divide_monic_univariate(
                                    spectral, divisor, variable=1
                                )
                                assert not remainder, (L, c, H, q, i, j, remainder)
                                for monomial, value in quotient.items():
                                    CARRIER.add_term(carrier_sum, monomial, value)
                            assert not carrier_sum, (L, c, H, q, i, j, carrier_sum)
                            checked += 1
    return checked


if __name__ == "__main__":
    check_central_totalization()
    check_weyl_obstruction()
    checked = check_actual_carrier_square()
    print(
        "PASS: 32 central total states have D^2=0; the naive Weyl/grid "
        "mixed square is nonzero; actual divide-after-action carrier squares "
        f"commute in {checked} amplitude-edge cases"
    )
