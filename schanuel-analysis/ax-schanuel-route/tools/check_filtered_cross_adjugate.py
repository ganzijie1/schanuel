"""Exact checks for the filtered Katz/Pade cross-adjugate."""
import itertools
import sympy as sp


# Symbolic block-adjugate identity in rank two.
a, b, c, d = sp.symbols("a b c d")
u, v, w, z = sp.symbols("u v w z")
K = sp.Matrix([[a, b], [c, d]])
R = sp.Matrix([[u, v], [w, z]])
zero = sp.zeros(2)
T = K.row_join(zero).col_join(R.row_join(K))
expected = (K.det()*K.adjugate()).row_join(zero).col_join(
    (-K.adjugate()*R*K.adjugate()).row_join(K.det()*K.adjugate())
)
assert sp.simplify(T.adjugate() - expected) == sp.zeros(4)


def vp(number, prime):
    number = abs(int(number))
    if number == 0:
        return 10**9
    result = 0
    while number % prime == 0:
        result += 1
        number //= prime
    return result


# In Smith coordinates a unit high-high coefficient gives exactly J^2.
p = 7
for exponents in ((0, 1), (1, 3), (0, 2, 5), (1, 2, 4, 6)):
    rank = len(exponents)
    smith = sp.diag(*[p**value for value in exponents])
    adj = smith.adjugate()
    total = sum(exponents)
    j_order = total - max(exponents)

    for high_entry in (1, 2, 6):
        remainder = sp.eye(rank)
        remainder[rank - 1, rank - 1] = high_entry
        cross = adj*remainder*adj
        minimum = min(vp(entry, p) for entry in cross)
        assert minimum == 2*j_order

    remainder = sp.eye(rank)
    remainder[rank - 1, rank - 1] = p
    cross = adj*remainder*adj
    assert min(vp(entry, p) for entry in cross) > 2*j_order

# Frobenius norm is submultiplicative and avoids symbolic singular-value roots.
for values in ((2, 3), (1, 4, 7), (2, 5, 8, 11)):
    K_num = sp.diag(*values)
    R_num = sp.ones(len(values)) + sp.eye(len(values))
    left = float((K_num.adjugate()*R_num*K_num.adjugate()).norm())
    right = float(K_num.adjugate().norm()**2 * R_num.norm())
    assert left <= right + 1e-9

print("filtered cross-adjugate Katz/Pade coupling: passed")
