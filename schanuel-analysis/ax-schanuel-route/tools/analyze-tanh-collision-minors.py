#!/usr/bin/env python3
"""Exact Ferrers collision minors in the tanh-amplitude normal form."""

from __future__ import annotations

import argparse
import math

import sympy as sp


S = sp.symbols("S")
RHO = sp.symbols("RHO")


def h_power_coefficients(N: int, maximum: int):
    base = sp.series(
        2 * sp.tanh(sp.sqrt(S) / 2) / sp.sqrt(S), S, 0, maximum + 1
    ).removeO()
    result = []
    for degree in range(N + 1):
        power = sp.series(base**degree, S, 0, maximum + 1).removeO().expand()
        result.append([sp.factor(power.coeff(S, index)) for index in range(maximum + 1)])
    return result


def amplitude_coefficients(e: int, r: int, maximum: int, parameterized: bool = False):
    values = [sp.Integer(0)] * (maximum + 1)
    for first in range(abs(e) + 1):
        for second in range(r + 1):
            order = first + second
            if order <= maximum:
                contribution = sp.Rational(
                    math.comb(abs(e), first) * math.comb(r, second), 2**second
                )
                if parameterized:
                    contribution *= RHO**order
                values[order] += contribution
    return values


def collision_groups(L: int):
    groups = {}
    for e in range(-L, L + 1):
        for r in range(L - abs(e) + 1):
            for k in range(2 * L + 1):
                for ell in range(2 * L + 1):
                    groups.setdefault((r + k + ell, e + k - ell), []).append(
                        (e, r, k, ell)
                    )
    return groups


def collision_minor(
    L: int,
    label,
    columns,
    h_coefficients,
    parameterized: bool = False,
    comparison: bool = False,
):
    k_min = min(column[2] for column in columns)
    ell_min = min(column[3] for column in columns)
    ordered_columns = sorted(columns, key=lambda item: (item[2] + item[3], item[2]))
    row_pairs = sorted(
        {(k - k_min, ell - ell_min) for _e, _r, k, ell in columns},
        key=lambda item: (sum(item), item[0]),
    )
    maximum = 2 * max((sum(pair) for pair in row_pairs), default=0)
    matrix = sp.zeros(len(row_pairs), len(columns))
    for column_index, (e, r, k, ell) in enumerate(ordered_columns):
        amplitude = amplitude_coefficients(e, r, maximum, parameterized)
        for row_index, (a, b) in enumerate(row_pairs):
            radial = 2 * (a + b)
            angular = 2 * (a - b)
            value = sp.Integer(0)
            for first in range(a + b + 1):
                second = first - (a - b)
                if second < 0 or second >= len(h_coefficients[ell]):
                    continue
                amplitude_order = radial - 2 * first - 2 * second
                if 0 <= amplitude_order < len(amplitude):
                    value += (
                        amplitude[amplitude_order]
                        * h_coefficients[k][first]
                        * h_coefficients[ell][second]
                    )
            matrix[row_index, column_index] = sp.factor(value)
    determinant = sp.factor(matrix.det(method="domain-ge"))
    result = {
        "label": label,
        "size": len(columns),
        "k_min": k_min,
        "ell_min": ell_min,
        "determinant": determinant,
    }
    if not parameterized:
        scale = sp.prod((-12) ** (first + second) for first, second in row_pairs)
        scaled = sp.cancel(scale * determinant)
        numerator, denominator = sp.fraction(scaled)
        assert int(denominator) % 3 != 0, (label, scaled)
        result["scaled_det_mod_3"] = (
            int(numerator) * pow(int(denominator), -1, 3)
        ) % 3
    if comparison:
        base = matrix.subs(RHO, 0) if parameterized else matrix
        operator = matrix * base.inv(method="DM")
        cross = []
        for row, row_pair in enumerate(row_pairs):
            for column, column_pair in enumerate(row_pairs):
                if operator[row, column] != 0 and row_pair[0] - row_pair[1] != column_pair[0] - column_pair[1]:
                    cross.append((row_pair, column_pair, operator[row, column]))
        block_determinants = {}
        for difference in sorted({first - second for first, second in row_pairs}):
            indices = [
                index
                for index, (first, second) in enumerate(row_pairs)
                if first - second == difference
            ]
            block_determinants[difference] = sp.factor(
                operator[indices, indices].det(method="domain-ge")
            )
        result["comparison_cross_count"] = len(cross)
        result["comparison_cross"] = cross[:10]
        result["comparison_block_determinants"] = block_determinants
        if parameterized:
            maximum_layer = max(
                sp.Poly(entry, RHO).degree() // 4
                for entry in operator
                if entry != 0
            )
            layer_ranks = {}
            for layer in range(1, maximum_layer + 1):
                coefficient = operator.applyfunc(
                    lambda entry: sp.expand(entry).coeff(RHO, 4 * layer)
                )
                layer_ranks[layer] = coefficient.rank()
            result["comparison_layer_ranks"] = layer_ranks
    return result


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("degrees", nargs="*", type=int, default=[1, 2, 3])
    parser.add_argument("--show", type=int, default=10)
    parser.add_argument("--label", nargs=2, type=int)
    parser.add_argument("--parameterized", action="store_true")
    parser.add_argument("--comparison", action="store_true")
    args = parser.parse_args()
    for L in args.degrees:
        groups = collision_groups(L)
        h_coefficients = h_power_coefficients(2 * L, L)
        selected_groups = groups.items()
        if args.label is not None:
            requested = tuple(args.label)
            selected_groups = [(requested, groups[requested])]
        results = [
            collision_minor(
                L,
                label,
                columns,
                h_coefficients,
                args.parameterized,
                args.comparison,
            )
            for label, columns in selected_groups
        ]
        zeros = [result for result in results if result["determinant"] == 0]
        mod3_exceptions = [
            result
            for result in results
            if not args.parameterized and result["scaled_det_mod_3"] != 1
        ]
        largest = sorted(results, key=lambda item: (-item["size"], item["label"]))
        signs = {}
        for result in results:
            sign = int(sp.sign(result["determinant"])) if not args.parameterized else 0
            signs[sign] = signs.get(sign, 0) + 1
        print(
            {
                "L": L,
                "classes": len(results),
                "max_size": largest[0]["size"],
                "signs": signs,
                "zero_count": len(zeros),
                "mod3_exception_count": len(mod3_exceptions),
                "zeros": zeros[: args.show],
                "largest": largest[: args.show],
            },
            flush=True,
        )
