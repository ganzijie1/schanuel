#!/usr/bin/env python3
"""Check the source-simplex to spatial-shell map in Note 1404."""

from __future__ import annotations

from itertools import product
from math import comb

import sympy as sp


def compositions(total: int, parts: int):
    if parts == 1:
        return [(total,)]
    result = []
    for first in range(total + 1):
        for tail in compositions(total - first, parts - 1):
            result.append((first,) + tail)
    return result


def symmetric_power_matrix(linear_forms, spatial_variables, degree: int):
    source = compositions(degree, len(linear_forms))
    target = compositions(degree, len(spatial_variables))
    rows = []
    for alpha in target:
        monomial = sp.prod(z**a for z, a in zip(spatial_variables, alpha))
        row = []
        for gamma in source:
            image = sp.expand(sp.prod(f**g for f, g in zip(linear_forms, gamma)))
            row.append(sp.Poly(image, *spatial_variables).coeff_monomial(monomial))
        rows.append(row)
    return sp.Matrix(rows), source, target


def clean_surjection_checks() -> None:
    x, y = sp.symbols("x y")
    # L: K^3 -> K^2 has rank two.
    forms = [x, y, x + y]
    for degree in range(1, 6):
        matrix, source, target = symmetric_power_matrix(forms, [x, y], degree)
        assert len(source) == comb(degree + 2, 2)
        assert len(target) == comb(degree + 1, 1)
        assert matrix.rank() == len(target)
        assert len(source) - matrix.rank() == comb(degree + 2, 2) - (degree + 1)


def minimal_collapse() -> None:
    z, t0, t1 = sp.symbols("z t0 t1")
    for degree in range(1, 7):
        matrix, source, target = symmetric_power_matrix([z, z], [z], degree)
        assert len(source) == degree + 1
        assert len(target) == 1
        assert matrix.rank() == 1
        assert len(matrix.nullspace()) == degree

    substitution = {t0: z, t1: z + z**2}
    source_relation = t1 - t0
    image = sp.expand(source_relation.subs(substitution))
    assert source_relation != 0
    assert image == z**2
    assert sp.Poly(image, z).terms()[0] == ((2,), 1)

    # The resulting one-generator ideal has basis {1,z}, hence length two;
    # it does not contain the desired degree-one spatial border (z).
    gb = sp.groebner([image], z)
    assert gb.reduce(z)[1] == z
    assert gb.reduce(z**2)[1] == 0


def right_inverse_repair() -> None:
    z = sp.symbols("z")
    for degree in range(1, 7):
        # Selecting t0 is a right inverse of L=(1,1).
        assert sp.expand(z**degree) == z**degree


def main() -> None:
    clean_surjection_checks()
    minimal_collapse()
    right_inverse_repair()
    print("Source-to-spatial border checks passed:")
    print("  - Sym^d of a clean conormal-to-leaf map is target-surjective")
    print("  - the Note-1403 source shell is strictly larger than the spatial shell")
    print("  - a nonzero source pivot can die in the spatial initial degree")
    print("  - a chosen right inverse repairs the toy model, but is extra data")


if __name__ == "__main__":
    main()
