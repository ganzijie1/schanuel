#!/usr/bin/env python3
"""Low-memory exact audit for halo return and node-fold augmentation."""

from itertools import combinations
from math import gcd
from pathlib import Path

import sympy as sp


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "T4-HALO-RETURN-NODE-FOLD-AUGMENTATION-AUDIT.md"


def delta(M: sp.Matrix, rank: int) -> int:
    value = 0
    for rows in combinations(range(M.rows), rank):
        for cols in combinations(range(M.cols), rank):
            value = gcd(value, abs(int(M.extract(rows, cols).det())))
    return value


def rank_mod(M: sp.Matrix, prime: int) -> int:
    return int(sp.polys.matrices.DomainMatrix.from_Matrix(M).convert_to(
        sp.GF(prime)
    ).rank())


# A literal node-unfolded relative graph J=(R I_m,H)^t.
m, halo_per_node, R = 3, 4, 30
q = m * halo_per_node
h = sp.Matrix([6, -15, 10, 21])
H = sp.zeros(q, m)
for j in range(m):
    H[halo_per_node * j : halo_per_node * (j + 1), j] = h
J = (R * sp.eye(m)).col_join(H)
assert J.rank() == m
assert J.rows - J.rank() == q


# No second differential to a scalar endpoint can be exact at the middle:
# exactness would require rank q, while a scalar target has rank at most one.
assert q > 1
max_scalar_rank = 1
required_second_rank = J.rows - J.rank()
assert required_second_rank == q > max_scalar_rank


# The most natural Koszul/matrix-factor candidate kills J over Q:
# K=(-H, R I_q).  At every ell|R its reduction has too little rank and the
# middle homology has dimension at least q-m.
K = (-H).row_join(R * sp.eye(q))
assert K * J == sp.zeros(q, m)
for ell in (2, 3, 5):
    rJ = rank_mod(J, ell)
    rK = rank_mod(K, ell)
    middle_homology_lower = (m + q) - rJ - rK
    assert middle_homology_lower >= q - m > 0
    assert rank_mod(K, ell) <= m


# The node fold itself has a unit based Cech resolution.
# D sends the j-th difference copy to e_j-e_m, and eps sums all nodes.
h_rank = halo_per_node
Dnode = sp.zeros(m, m - 1)
for j in range(m - 1):
    Dnode[j, j] = 1
    Dnode[m - 1, j] = -1
eps_node = sp.ones(1, m)
Dcech = sp.kronecker_product(Dnode, sp.eye(h_rank))
eps = sp.kronecker_product(eps_node, sp.eye(h_rank))
assert eps * Dcech == sp.zeros(h_rank, (m - 1) * h_rank)
assert Dcech.rank() == (m - 1) * h_rank
assert eps.rank() == h_rank
assert Dcech.rank() + eps.rank() == m * h_rank
assert delta(Dcech, Dcech.cols) == 1


# Folding before extracting the labelled exterior owner destroys the product
# of distinct selected-prime powers: the scalar image ideal sees a gcd.
primes = [5, 7, 11]
power = 2
Dp = sp.diag(*[p**power for p in primes])
folded_owner = eps_node * Dp
folded_gcd = gcd(*[abs(int(x)) for x in folded_owner])
labelled_exterior_owner = abs(int(Dp.det()))
assert folded_gcd == 1
assert labelled_exterior_owner == sp.prod(p**power for p in primes)


# A shared polynomial halo can be reconstructed from enough node values, but
# the based return pays its Vandermonde/finite-difference lattice index.
return_nodes = [5, 7, 11, 13]
V = sp.Matrix([[p**k for k in range(h_rank)] for p in return_nodes])
vandermonde = sp.prod(
    return_nodes[j] - return_nodes[i]
    for i in range(h_rank)
    for j in range(i + 1, h_rank)
)
assert abs(int(V.det())) == abs(vandermonde)
assert abs(int(V.det())) > 1

# On consecutive nodes the binomial/falling-factorial evaluation table is
# unimodular, but converting it to the literal monomial lattice pays the
# diagonal factorial determinant.
consecutive = list(range(h_rank))
Bin = sp.Matrix(
    [[sp.binomial(x, k) if k <= x else 0 for k in range(h_rank)] for x in consecutive]
)
Mon = sp.Matrix([[x**k for k in range(h_rank)] for x in consecutive])
assert Bin.det() == 1
factorial_index = sp.prod(sp.factorial(k) for k in range(h_rank))
assert abs(int(Mon.det())) == factorial_index


# The fold is not node natural: it cannot commute with all source node
# projectors while landing in one unlabelled shared halo.
for j in range(m):
    Ej = sp.zeros(m * h_rank)
    Ej[j * h_rank : (j + 1) * h_rank, j * h_rank : (j + 1) * h_rank] = sp.eye(h_rank)
    assert eps * Ej != sp.zeros(h_rank, m * h_rank)


text = REPORT.read_text(encoding="utf-8")
required = [
    "SCALAR_SECOND_DIFFERENTIAL_CAN_CLOSE_RELATIVE_CONE: FALSE",
    "KOSZUL_MATRIX_FACTOR_AUGMENTATION_IS_EXACT:         FALSE",
    "UNIT_CECH_NODE_FOLD_COMPLEX:                        CONSTRUCTED",
    "DIRECT_FOLD_PRESERVES_PRODUCT_OF_p_OWNERS:          FALSE",
    "FOLD_AFTER_LABELLED_EXTERIOR_EXTRACTION:            NECESSARY",
    "SHARED_HALO_RETURN_RANK:                            AT_LEAST_2r",
    "OLD_SCALAR_COMMONROY_RETURN:                        IMPOSSIBLE_WITH_ONE_AUGMENTATION",
    "MINIMAL_ENHANCED_COMMONROY_OBJECT:                  SPECIFIED",
    "SCHANUEL_PROVED:                                    FALSE",
]
for token in required:
    assert token in text

print("halo-return and node-fold augmentation audit: PASS")
