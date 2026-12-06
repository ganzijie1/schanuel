#!/usr/bin/env python3
"""Smith audit of the five-term presentation and the target Bloch cycle."""

from math import prod

import sympy as sp
from sympy.matrices.normalforms import smith_normal_form
from sympy.polys.domains import ZZ


def relation_matrix(prime):
    values = list(range(2, prime))
    index = {value: position for position, value in enumerate(values)}
    rows = []

    def add(row, argument, coefficient):
        argument %= prime
        if argument not in (0, 1):
            row[index[argument]] += coefficient

    for x in values:
        for y in values:
            if x == y:
                continue
            row = [0]*len(values)
            add(row, x, 1)
            add(row, y, -1)
            add(row, y*pow(x, -1, prime), 1)
            numerator = (1-pow(x, -1, prime)) % prime
            denominator = (1-pow(y, -1, prime)) % prime
            add(row, numerator*pow(denominator, -1, prime), -1)
            add(row, (1-x)*pow((1-y) % prime, -1, prime), 1)
            rows.append(row)
    return sp.Matrix(rows), index


def smith_index(matrix):
    diagonal = smith_normal_form(matrix, domain=ZZ)
    entries = [abs(int(diagonal[i, i]))
               for i in range(min(diagonal.shape)) if diagonal[i, i]]
    return prod(entries), entries


for prime in (5, 7, 11, 13, 17, 19, 23, 31):
    relations, index = relation_matrix(prime)
    group_order, factors = smith_index(relations)
    assert group_order == prime+1
    assert factors[:-1] == [1]*(prime-3)
    assert factors[-1] == prime+1

    target = [0]*len(index)
    for numerator, denominator, coefficient in (
            (1, 3, 1), (2, 3, -1), (-1, 2, 2), (1, 2, -2)):
        argument = numerator*pow(denominator, -1, prime) % prime
        target[index[argument]] += coefficient
    enlarged_order, _ = smith_index(relations.col_join(sp.Matrix([target])))
    target_order = group_order//enlarged_order
    expected = 1 if prime % 6 == 1 else 3
    assert target_order == expected
    assert target_order % prime != 0

print("note2328 finite pre-Bloch Smith groups and target orders verified")

