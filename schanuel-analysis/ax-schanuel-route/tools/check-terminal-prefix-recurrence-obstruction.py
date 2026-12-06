#!/usr/bin/env python3
"""Exact obstructions and one localized rescue for terminal recurrences.

The least-residue matrices are the fully Newton-reduced, first-Bockstein
saturated matrices used by the mixed Popov scan.  The checks distinguish
reversibility over F_p from reversibility over Z[1/D!].
"""

from __future__ import annotations

from fractions import Fraction
from importlib.util import module_from_spec, spec_from_file_location
from pathlib import Path

import sympy as sp


HERE = Path(__file__).resolve().parent


def load(name, filename):
    spec = spec_from_file_location(name, HERE / filename)
    module = module_from_spec(spec)
    assert spec.loader is not None
    spec.loader.exec_module(module)
    return module


EXPLORE = load("terminal_prefix_explore", "explore-terminal-prefix-recurrence.py")
MIXED = EXPLORE.MIXED


def small_degree_obstructions():
    assert all(record["order"] == 0 for D in (5, 6)
               for record in EXPLORE.degree_records(D))

    d7 = [record for record in EXPLORE.degree_records(7)
          if record["p"] == 11]
    assert len(d7) == 1
    assert d7[0]["window"] == [(17, 3), (19, 1)]
    assert d7[0]["tail"] == [1, 0]
    assert not d7[0]["reversible_mod_p"]

    d9 = [record for record in EXPLORE.degree_records(9)
          if record["p"] == 11 and record["window"][0] == (26, 3)]
    assert len(d9) == 1
    assert d9[0]["order"] == 2
    assert d9[0]["tail"] == [-46, -50, 61]
    assert d9[0]["reversible_mod_p"]
    assert d9[0]["left_large"] == [23]
    assert d9[0]["right_large"] == [61]


def d45_localized_order_five_rescue():
    D, p = 45, 59
    prefix = [
        (549, 3), (551, 1), (548, 3), (549, 2),
        (550, 1), (551, 0), (545, 5), (547, 3),
    ]
    diagonal = [(544 + j, 5 - j) for j in range(6)]
    labels, rows, forced = MIXED.newton_high_rows(D, p)
    assert forced == [True] * 9 + [False, False]
    index = {label: j for j, label in enumerate(labels)}
    columns = {
        label: sp.Matrix([int(row[index[label]]) for row in rows])
        for label in prefix + diagonal
    }

    # The common Popov prefix has length eight, so the quotient dimension is
    # three.  Its first four-column window has a unique primitive relation,
    # but both endpoint coefficients have prime factors greater than D.
    first = sp.Matrix.hstack(
        *[columns[label] for label in prefix + diagonal[:4]]
    )
    relation = EXPLORE.primitive_relation(first)
    expected_tail = [
        36435697030683126,
        -53182077833095524,
        -236765365317451614,
        148375755136944210,
    ]
    assert relation is not None and relation[-4:] == expected_tail
    assert 541 in EXPLORE.large_prime_factors(expected_tail[0], D)
    assert 67 in EXPLORE.large_prime_factors(expected_tail[-1], D)

    # Using all six diagonal columns gives an order-five recurrence whose
    # two endpoints are exactly 1.  The following coefficients multiply the
    # eight prefix columns followed by c_1,...,c_4.
    coefficients = list(map(Fraction, [
        "-11302424496050923/24",
        "82089049305005489/264",
        "-1450013270216122/99",
        "-72000413483962657/792",
        "21438929972491579/792",
        "17287364780350279/198",
        "34903067424075971/396",
        "1998764386349069/36",
        "-5591601674900765/44",
        "-45587503833693493/132",
        "10814467261575149/66",
        "108392806651803",
    ]))
    assert all(
        all(prime <= D for prime in sp.factorint(value.denominator))
        for value in coefficients
    )
    auxiliary = prefix + diagonal[1:5]
    residual = columns[diagonal[0]] + columns[diagonal[5]]
    for coefficient, label in zip(coefficients, auxiliary):
        residual += sp.Rational(
            coefficient.numerator, coefficient.denominator
        ) * columns[label]
    assert residual == sp.zeros(len(rows), 1)


def main():
    small_degree_obstructions()
    d45_localized_order_five_rescue()
    print("PASS: D=7,p=11 is the first literal nonreversible adjacent packet")
    print("PASS: D=9,p=11 has a reversible order-two relation with nonunit lifted endpoints")
    print("PASS: D=45,p=59 has a Z[1/45!]-reversible order-five rescue")


if __name__ == "__main__":
    main()
