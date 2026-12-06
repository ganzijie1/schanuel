#!/usr/bin/env python3
"""Exact torsion-linking audit for Notes 500--501.

This is finite algebra over Z_(41): tau=beta*T^(-1)*alpha modulo R for the
raw matrix C, the Bockstein matrix B, and the comparison j=P*D.  It is not
an exponential normal function.
"""

from importlib.util import module_from_spec, spec_from_file_location
from pathlib import Path

import sympy as sp
from flint import fmpq, fmpq_mat


HERE = Path(__file__).resolve().parent
PRIME = 41
SIZE = 24
LEFT = [
    16, 26, 37, 28, 24, 7, 35, 38, 23, 20, 26, 7,
    8, 23, 2, 1, 3, 32, 11, 3, 34, 18, 38, 1,
]
RIGHT = [
    27, 28, 36, 19, 18, 34, 0, 27, 1, 35, 10, 7,
    40, 27, 21, 38, 20, 17, 14, 24, 29, 30, 2, 1,
]


def load_module(name, filename):
    spec = spec_from_file_location(name, HERE / filename)
    assert spec is not None and spec.loader is not None
    module = module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def to_flint(value):
    return fmpq(int(sp.numer(value)), int(sp.denom(value)))


def to_flint_matrix(matrix):
    return fmpq_mat(
        matrix.rows, matrix.cols, [to_flint(value) for value in matrix]
    )


def valuation(value):
    if value == 0:
        return None
    numerator = abs(int(value.numerator))
    denominator = int(value.denominator)
    result = 0
    while numerator % PRIME == 0:
        numerator //= PRIME
        result += 1
    while denominator % PRIME == 0:
        denominator //= PRIME
        result -= 1
    return result


def linking_order(value):
    value_valuation = valuation(value)
    return 0 if value_valuation is None or value_valuation >= 0 else -value_valuation


def dot_link(beta, inverse, alpha):
    beta = [to_flint(value) for value in beta]
    alpha = [to_flint(value) for value in alpha]
    return sum(
        (beta[i] * inverse[i, j] * alpha[j]
         for i in range(SIZE) for j in range(SIZE)),
        fmpq(0),
    )


def order_matrix(inverse):
    return [
        "".join(str(linking_order(inverse[i, j])) for j in range(SIZE))
        for i in range(SIZE)
    ]


def newton_sums(polynomial, count):
    polynomial = polynomial.monic()
    degree = polynomial.degree()
    coefficients = polynomial.all_coeffs()[1:]
    sums = [sp.Integer(degree)]
    for exponent in range(1, count):
        total = 0
        for index in range(1, min(exponent, degree) + 1):
            if index == exponent and exponent <= degree:
                total += exponent * coefficients[index - 1]
            else:
                total += coefficients[index - 1] * sums[exponent - index]
        sums.append(sp.cancel(-total))
    return sums


def construct_data():
    base = load_module("division_rank", "check-primitive-eisenstein-division-rank.py")
    smith = load_module("higher_smith", "check-q5-higher-bockstein-smith.py")
    packets = [
        base.packet_polynomial(5, torsion_x)
        for torsion_x in base.TWO_TORSION_X
    ]
    values = base.eisenstein_polynomials(92)
    raw = sp.Matrix(base.coefficient_matrix(
        packets[0] * packets[2], 48, SIZE, values
    ))
    bockstein = sp.Matrix(
        [list(raw.row(i)) for i in range(20)]
        + [[sp.cancel((raw[20 + c, j] - 8 * raw[c, j]) / PRIME)
            for j in range(SIZE)] for c in range(4)]
    )
    diagonal = sp.diag(*([1] * 20 + [PRIME] * 4))
    pascal = sp.eye(SIZE)
    for c in range(4):
        pascal[20 + c, c] = 8
    comparison = pascal * diagonal
    assert raw == comparison * bockstein

    alternating = [1 if c % 2 == 0 else -1 for c in range(20)]
    artificial = alternating + [0] * 4
    frequency_9 = alternating + [3, -3, 3, -3]
    trace_zero = newton_sums(packets[0], SIZE)
    trace_two = newton_sums(packets[2], SIZE)
    anti_functional = [sp.cancel(a - b) for a, b in zip(trace_zero, trace_two)]
    symmetric_functional = [sp.cancel(a + b) for a, b in zip(trace_zero, trace_two)]
    anti_trace = list(bockstein * sp.Matrix(anti_functional))
    symmetric_trace = list(bockstein * sp.Matrix(symmetric_functional))

    profiles = {
        "B": smith.smith_valuations(bockstein.tolist(), PRIME),
        "C": smith.smith_valuations(raw.tolist(), PRIME),
        "j": smith.smith_valuations(comparison.tolist(), PRIME),
    }
    assert profiles == {
        "B": [0] * 23 + [1],
        "C": [0] * 20 + [1] * 3 + [2],
        "j": [0] * 20 + [1] * 4,
    }
    natural = {
        "left-kernel border": LEFT,
        "artificial alternating border": artificial,
        "complete Tate frequency m=9": frequency_9,
        "packet anti-trace Bv": anti_trace,
        "packet symmetric trace Bv": symmetric_trace,
    }
    return {"B": bockstein, "C": raw, "j": comparison}, profiles, natural


EXPECTED_ORDER_ROWS = {
    "B": ["1" * 24] * 6 + ["0" * 24] + ["1" * 24] * 17,
    "C": (
        ["2222" + "1" * 16 + "2222"] * 6
        + ["1111" + "0" * 16 + "1111"]
        + ["2222" + "1" * 16 + "2222"] * 17
    ),
    "j": (
        ["0" * 24] * 20
        + ["1" + "0" * 19 + "1" + "0" * 3,
           "01" + "0" * 19 + "1" + "0" * 2,
           "001" + "0" * 19 + "1" + "0",
           "0001" + "0" * 19 + "1"]
    ),
}


EXPECTED_NATURAL = {
    "B": {
        "left-kernel border": (-1, 1, 0),
        "artificial alternating border": (0, 0, 1),
        "complete Tate frequency m=9": (-1, 1, 0),
        "packet anti-trace Bv": (0, 0, 1),
        "packet symmetric trace Bv": (0, 0, 1),
    },
    "C": {name: (-2, 2, 3) for name in (
        "left-kernel border", "artificial alternating border",
        "complete Tate frequency m=9", "packet anti-trace Bv",
        "packet symmetric trace Bv",
    )},
    "j": {
        "left-kernel border": (-1, 1, 3),
        "artificial alternating border": (0, 0, 4),
        "complete Tate frequency m=9": (0, 0, 4),
        "packet anti-trace Bv": (-1, 1, 3),
        "packet symmetric trace Bv": (-1, 1, 3),
    },
}


def check_formal_nonsplit_block():
    mu = sp.symbols("mu")
    block = sp.Matrix([[PRIME, 1], [0, mu]])
    swap = sp.Matrix([[0, 1], [1, 0]])
    clear_row = sp.Matrix([[1, 0], [-mu, 1]])
    clear_column = sp.Matrix([[1, -PRIME], [0, 1]])
    change_sign = sp.diag(1, -1)
    left = change_sign * clear_row
    right = swap * clear_column
    assert left.det() in (1, -1) and right.det() in (1, -1)
    assert left * block * right == sp.diag(1, PRIME * mu)
    return block, left, right


def main():
    matrices, profiles, natural = construct_data()
    for name in ("B", "C", "j"):
        inverse = to_flint_matrix(matrices[name]).inv()
        orders = order_matrix(inverse)
        assert orders == EXPECTED_ORDER_ROWS[name]
        counts = {page: "".join(orders).count(str(page)) for page in (0, 1, 2)}
        print(f"{name}: Smith={profiles[name]}, basis order counts={counts}")
        print("  complete basis pairing order matrix:")
        for row in orders:
            print(f"  {row}")

        determinant_valuation = sum(profiles[name])
        for vector_name, alpha in natural.items():
            tau = dot_link(RIGHT, inverse, alpha)
            tau_valuation = valuation(tau)
            order = linking_order(tau)
            numerator_valuation = (
                None if tau_valuation is None
                else determinant_valuation + tau_valuation
            )
            expected = EXPECTED_NATURAL[name][vector_name]
            assert (tau_valuation, order, numerator_valuation) == expected
            if numerator_valuation == 0:
                classification = "unit pivot"
            elif order == 0:
                classification = "zero linking class / old-image at this pairing"
            else:
                classification = "later nonunit double border"
            print(
                f"  beta=r, alpha={vector_name}: v(tau)={tau_valuation}, "
                f"order=41^{order}, v(beta adj(T) alpha)={numerator_valuation}, "
                f"first divided page={order if order else 'none'}; {classification}"
            )

    # Exact old-image assertion, stronger than one vanishing scalar pairing.
    b_inverse = to_flint_matrix(matrices["B"]).inv()
    for vector_name in ("packet anti-trace Bv", "packet symmetric trace Bv"):
        alpha = [to_flint(value) for value in natural[vector_name]]
        preimage = [
            sum((b_inverse[i, j] * alpha[j] for j in range(SIZE)), fmpq(0))
            for i in range(SIZE)
        ]
        assert all(valuation(value) is None or valuation(value) >= 0
                   for value in preimage)

    block, left, right = check_formal_nonsplit_block()
    print(f"formal block A(mu)={block.tolist()}")
    print(f"unimodular left={left.tolist()}, right={right.tolist()}")
    print("A(mu) ~ diag(1,41*mu); at mu=41 this is the nonsplit (0,2) block.")
    print("All torsion-linking checks passed; no exponential normal function is asserted.")


if __name__ == "__main__":
    main()
