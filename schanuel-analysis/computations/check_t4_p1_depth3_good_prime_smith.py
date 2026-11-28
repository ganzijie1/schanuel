#!/usr/bin/env python3
"""Exact word-coordinate check of the depth-three Smith packet."""

from itertools import product

from sympy import Matrix
from sympy.matrices.normalforms import smith_normal_form
from sympy.polys.domains import ZZ


def words(depth: int = 3):
    out = [()]
    for n in range(1, depth + 1):
        out.extend(product((0, 1), repeat=n))
    return out


def left_translation(path, ws):
    """Pullback by left concatenation in ordered word coordinates."""
    pos = {w: i for i, w in enumerate(ws)}
    matrix = Matrix.zeros(len(ws))
    for row, w in enumerate(ws):
        for cut in range(len(w) + 1):
            prefix, suffix = w[:cut], w[cut:]
            matrix[row, pos[suffix]] += path[prefix]
    return matrix


def right_translation(path, ws):
    """Pullback by right concatenation in ordered word coordinates."""
    pos = {w: i for i, w in enumerate(ws)}
    matrix = Matrix.zeros(len(ws))
    for row, w in enumerate(ws):
        for cut in range(len(w) + 1):
            prefix, suffix = w[:cut], w[cut:]
            matrix[row, pos[prefix]] += path[suffix]
    return matrix


def smith_diagonal(matrix):
    smith = smith_normal_form(matrix, domain=ZZ)
    return [abs(int(smith[i, i])) for i in range(smith.rows)]


def main() -> None:
    ws = words()
    assert len(ws) == 15

    # Arbitrary integral word coefficients with constant coefficient one.
    left_path = {w: (1 if not w else 1 + sum((i + 1) * (x + 1) for i, x in enumerate(w))) for w in ws}
    right_path = {w: (1 if not w else (-1) ** len(w) * (2 + sum(w))) for w in ws}

    ul = left_translation(left_path, ws)
    ur = right_translation(right_path, ws)
    assert ul.det() == 1
    assert ur.det() == 1

    for p in (5, 7, 11):
        dilation = Matrix.diag(*[p ** len(w) for w in ws])
        actual = ul * dilation * ur
        expected = sorted(p ** len(w) for w in ws)
        assert smith_diagonal(actual) == expected

    multiplicities = tuple(sum(len(w) == n for w in ws) for n in range(4))
    assert multiplicities == (1, 2, 4, 8)

    print("PASS: depth-three word translations are integral unimodular")
    print("PASS: good-prime Smith multiplicities =", multiplicities)
    print("T4_P1_DEPTH3_GOOD_PRIME_SMITH=PASS")
    print("DEPTH3_POST_RETURN_STRICT_GAIN=OPEN")
    print("SCHANUEL_PROVED=FALSE")


if __name__ == "__main__":
    main()
