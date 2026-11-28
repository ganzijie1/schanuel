#!/usr/bin/env python3
"""Exact finite audit for the high-precision theta/T4 relative cone."""

from itertools import combinations
from math import factorial, gcd
from pathlib import Path
import sys

import sympy as sp


HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
REPORT = ROOT / "T4-HIGH-PRECISION-THETA-T4-TRANSPORT-MAPPING-CONE-AUDIT.md"
sys.path.insert(0, str(HERE))

from check_t4_derivative_topconormal_multiplicity import invariant_derivative_matrix
from check_t4_high_precision_conormal_legality_and_clearing import (
    coefficient_row,
    evaluated_log_covector,
)
from check_t4_stable_return_smith_spectrum import log_powers


def determinantal_divisor(M: sp.Matrix, rank: int) -> int:
    value = 0
    for rows in combinations(range(M.rows), rank):
        for cols in combinations(range(M.cols), rank):
            value = gcd(value, abs(int(M.extract(rows, cols).det())))
    return value


def cleared_log_table(A: int, precision: int) -> sp.Matrix:
    powers = log_powers(A, precision)
    clearing = factorial(precision - 1)
    return sp.Matrix(
        [
            [
                clearing
                * sp.Rational(powers[i][n].numerator, powers[i][n].denominator)
                for n in range(precision)
            ]
            for i in range(A + 1)
        ]
    )


# Relative factorial identity: L=T+2r, and the old cleared table is literally
# the low-degree block of the new one after multiplication by R=F_L/F_T.
A, T, r = 4, 7, 3
L = T + 2 * r
F_T = factorial(T - 1)
F_L = factorial(L - 1)
R = F_L // F_T
C_T = cleared_log_table(A, T)
C_L = cleared_log_table(A, L)
assert C_L[:, :T] == R * C_T
halo_table = C_L[:, T:]
assert halo_table.cols == 2 * r
assert all(x.q == 1 for x in halo_table)
assert R == sp.prod(range(T, L))

# R is only the *relative* clearing after the old F_T lattice has been
# retained.  In the original monomial Z-lattice, R times the rational halo
# need not be integral; F_L=R F_T is still the literal clearing.
powers_L = log_powers(A, L)
relative_halo = [
    R * sp.Rational(powers_L[i][n].numerator, powers_L[i][n].denominator)
    for i in range(A + 1)
    for n in range(T, L)
]
assert any(x.q != 1 for x in relative_halo)


# The high row is genuinely new relative to all old same-node derivative
# rows, but belongs to the complete coefficient-specialization fibre.
A0, B0, T0, L0, node, derivative = 3, 1, 3, 5, 7, 1
D = invariant_derivative_matrix(A0, B0)
old = coefficient_row(
    A0, B0, node + 1, evaluated_log_covector(A0, T0, node)
)
high = coefficient_row(
    A0, B0, node + 1, evaluated_log_covector(A0, L0, node)
) * D**derivative
old_block = sp.Matrix.vstack(*(old * D**h for h in range(A0 + 1)))
assert old_block.rank() == A0 + 1
assert sp.Matrix.vstack(old_block, high).rank() == A0 + 2

raw_fibre = sp.Matrix.vstack(
    *(
        coefficient_row(
            A0,
            B0,
            node + 1,
            [1 if j == i else 0 for j in range(A0 + 1)],
        )
        * D**derivative
        for i in range(A0 + 1)
    )
)
assert sp.Matrix.vstack(raw_fibre, high).rank() == raw_fibre.rank()


# The based cone of Poly_<B -> Poly_<B+2r has free cokernel Z^(2r), not a
# contractible relative block.
B = 4
boundary_inclusion = sp.zeros(B + 2 * r, B)
boundary_inclusion[:B, :] = sp.eye(B)
assert boundary_inclusion.rank() == B
assert determinantal_divisor(boundary_inclusion, B) == 1
assert (B + 2 * r) - boundary_inclusion.rank() == 2 * r


# A concrete node-unfolded relative graph J=(R I_m,H)^t.  Its projection to
# the old lines is R I_m, while its full cone retains the complete halo rank.
nodes = [17, 19, 23]
m = len(nodes)
assert all(p > L for p in nodes)
h = sp.Matrix([int(halo_table[1, j]) for j in range(2 * r)])
H = sp.zeros(2 * r * m, m)
for j in range(m):
    H[2 * r * j : 2 * r * (j + 1), j] = h
J = (R * sp.eye(m)).col_join(H)
assert J.rank() == m
assert J.rows - J.rank() == 2 * r * m
assert abs(int((R * sp.eye(m)).det())) == R**m
delta_J = determinantal_divisor(J, m)
assert R**m % delta_J == 0
assert all(delta_J % p != 0 for p in nodes)


# Nodewise blocks commute with node projectors.  Folding them to one shared
# halo has a large kernel, so the economical folded object is not an identity
# comparison.
fold = sp.zeros(2 * r, 2 * r * m)
for j in range(m):
    fold[:, 2 * r * j : 2 * r * (j + 1)] = sp.eye(2 * r)
assert fold.rank() == 2 * r
assert fold.cols - fold.rank() == 2 * r * (m - 1)
for j in range(m):
    projector = sp.zeros(2 * r * m)
    projector[2 * r * j : 2 * r * (j + 1), 2 * r * j : 2 * r * (j + 1)] = sp.eye(2 * r)
    assert H[:, j] == projector * H[:, j]


# Stacked monomial evaluations are rowwise primitive but not jointly
# primitive.  Their determinantal divisor is the ordinary Vandermonde.
eval_nodes = [5, 7, 11]
degree = B + 2 * r
V = sp.Matrix([[p**k for k in range(degree)] for p in eval_nodes])
assert all(gcd(*[abs(int(x)) for x in V.row(i)]) == 1 for i in range(V.rows))
delta_V = determinantal_divisor(V, len(eval_nodes))
vandermonde = sp.prod(
    eval_nodes[j] - eval_nodes[i]
    for i in range(len(eval_nodes))
    for j in range(i + 1, len(eval_nodes))
)
assert delta_V == abs(vandermonde) == 48


# The metric charge of the halo is its Schur complement, and the graph metric
# depends on the actual halo map H; rank and Smith data do not determine it.
q = 2 * r * m
X = sp.Matrix(
    [[(i + 2) * (j + 1) % 7 - 3 for j in range(m + q)] for i in range(m + q)]
)
G = X.T * X + sp.eye(m + q)
G0 = G[:m, :m]
G0h = G[:m, m:]
Gh = G[m:, m:]
S_h = sp.simplify(Gh - G0h.T * G0.inv() * G0h)
assert sp.simplify(G.det() - G0.det() * S_h.det()) == 0
graph_gram = sp.simplify(J.T * G * J)
assert graph_gram.det() > 0


# Exact-order dependence is real: changing nu changes L and the rational
# conormal direction, so a fixed pre-seed row is not the adaptive row.
y5 = sp.Matrix([evaluated_log_covector(3, 5, 7)])
y6 = sp.Matrix([evaluated_log_covector(3, 6, 7)])
assert sp.Matrix.vstack(y5, y6).rank() == 2


text = REPORT.read_text(encoding="utf-8")
required = [
    "RELATIVE_FACTORIAL_RATIO_R:                         PROVED",
    "INCREMENTAL_r_LOG_R_COST_IS_SUBCRITICAL:            PROVED",
    "OLD_F_T_POWER_r_OWNER_REUSED_AUTOMATICALLY:         FALSE",
    "NODE_UNFOLDED_RELATIVE_CONE_CONSTRUCTED:             PROVED",
    "RELATIVE_CONE_IS_ACYCLIC:                           FALSE",
    "SELECTED_p_POWER_SURVIVES_RELATIVE_PRIMITIVIZATION:  PROVED",
    "ROY_T2_HALO_SCHUR_METRIC_BOUND:                     OPEN",
    "OLD_PRODUCT_FORMULA_RETURN:                         OPEN",
    "SCHANUEL_PROVED:                                    FALSE",
]
for token in required:
    assert token in text

print("high-precision theta/T4 transport relative-cone audit: PASS")
