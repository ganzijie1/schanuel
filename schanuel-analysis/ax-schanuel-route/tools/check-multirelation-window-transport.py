#!/usr/bin/env python3
"""Exact audits for Note 1576's multirelation window theorem."""

from itertools import combinations
from math import gcd

import sympy as sp


def maximal_minors(matrix: sp.Matrix) -> list[sp.Integer]:
    rows, cols = matrix.shape
    assert rows <= cols
    return [sp.expand(matrix[:, js].det()) for js in combinations(range(cols), rows)]


def content(values) -> int:
    answer = 0
    for value in values:
        answer = gcd(answer, abs(int(value)))
    return answer


def compound(matrix: sp.Matrix, degree: int) -> sp.Matrix:
    subsets = list(combinations(range(matrix.rows), degree))
    assert matrix.rows == matrix.cols
    return sp.Matrix(
        [[matrix.extract(ii, jj).det() for jj in subsets] for ii in subsets]
    )


def unit_in_z_localized_at_factorial(value: int, D: int) -> bool:
    value = abs(value)
    if value == 0:
        return False
    for prime in sp.factorint(value):
        if prime > D:
            return False
    return True


# Weak two-relation transport.  No individual relation has units at both
# endpoints: endpoint rows are (1,0) and (0,1).
H = sp.Matrix(
    [
        [1, 0],
        [2, 1],
        [1, -1],
        [0, 3],
        [0, 1],
    ]
)
U = sp.Matrix(
    [
        [-2, 1, 0, 0, -1],
        [-1, 0, 1, 0, 1],
        [0, 0, 0, 1, -3],
    ]
)
assert U * H == sp.zeros(3, 2)

left = U[:, :4]
right = U[:, 1:]

# Relations normalized at the two different endpoints.
P_plus = sp.Matrix.hstack(
    sp.eye(4)[:, 1],
    sp.eye(4)[:, 2],
    sp.eye(4)[:, 3],
    sp.Matrix([0, -1, 1, -3]),
)
P_minus = sp.Matrix.hstack(
    sp.Matrix([-2, -1, 0, 0]),
    sp.eye(4)[:, 0],
    sp.eye(4)[:, 1],
    sp.eye(4)[:, 2],
)
assert right == left * P_plus
assert left == right * P_minus
assert P_plus.det() == 0 and P_minus.det() == 0
assert left * (sp.eye(4) - P_plus * P_minus) == sp.zeros(3, 4)
assert right * (sp.eye(4) - P_minus * P_plus) == sp.zeros(3, 4)

left_minors = maximal_minors(left)
right_minors = maximal_minors(right)
assert content(left_minors) == content(right_minors) == 1

# Cauchy--Binet transports an explicit maximal-minor certificate even though
# P_minus is singular.
C_minus = compound(P_minus, 3)
assert sp.Matrix(left_minors) == C_minus.T * sp.Matrix(right_minors)
anchor_index = next(i for i, value in enumerate(left_minors) if abs(value) == 1)
anchor_sign = int(left_minors[anchor_index])
z_left = sp.zeros(len(left_minors), 1)
z_left[anchor_index] = anchor_sign
z_right = C_minus * z_left
assert (z_left.T * sp.Matrix(left_minors))[0] == 1
assert (z_right.T * sp.Matrix(right_minors))[0] == 1

# Strong frame/Plücker criterion for s=3,t=2.
H0 = sp.Matrix([[1, 2], [0, 1]])
Hm = sp.Matrix([[3, -1]])
H1 = sp.Matrix([[1, 0], [2, 1]])
P = sp.Matrix.vstack(
    sp.Matrix.hstack(sp.zeros(2, 1), -H0 * H1.inv()),
    sp.Matrix.hstack(sp.eye(1), -Hm * H1.inv()),
)
predicted = (-1) ** (2 * (3 - 2 + 1)) * H0.det() / H1.det()
assert P.det() == predicted == 1
assert P.inv() * P == sp.eye(3)

# A failed endpoint row over A=Z[1/3!]: 5 is not a localized unit.  The
# omitted right window drops from Z to 5Z, so its maximal-minor ideal changes.
H_bad = sp.Matrix([[5, 0], [1, 0], [0, 1]])
U_bad = sp.Matrix([[1, -5, 0]])
assert U_bad * H_bad == sp.zeros(1, 2)
bad_left = maximal_minors(U_bad[:, :2])
bad_right = maximal_minors(U_bad[:, 1:])
assert content(bad_left) == 1
assert content(bad_right) == 5
assert not unit_in_z_localized_at_factorial(content(list(H_bad[0, :])), 3)
assert unit_in_z_localized_at_factorial(content(list(H_bad[-1, :])), 3)

print("weak singular transport: endpoint rows unimodular, maximal-minor content 1")
print("strong frame transport: det(P)=1 agrees with extreme determinant ratio")
print("localized failure: endpoint content 5 changes the window ideal by 5")
print("PASS: multirelation window transport and necessity checks")
