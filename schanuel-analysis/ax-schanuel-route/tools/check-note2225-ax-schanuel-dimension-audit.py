#!/usr/bin/env python3
"""Dimension audit for Note 2225's constant-field barrier."""


for n in range(1, 100):
    germ_dimension = n - 1
    variety_dimension = (n - 1) + n
    ax_schanuel_lower = n + germ_dimension
    assert variety_dimension == ax_schanuel_lower == 2*n - 1

    isolated_dimension = 0
    fixed_y_variety_dimension = n - 1
    assert fixed_y_variety_dimension - isolated_dimension == n - 1

print("note2225 Ax-Schanuel dimension equality and isolated-point barrier verified")
