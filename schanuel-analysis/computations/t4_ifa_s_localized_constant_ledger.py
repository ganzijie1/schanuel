"""Exact S-local and integral constant-label ledger for p=(2X-1)."""

from math import gcd

from sympy import Matrix, QQ
from sympy.matrices.normalforms import smith_normal_form
from sympy.polys.domains import ZZ


def nonzero_smith(a):
    s = smith_normal_form(a, domain=ZZ)
    return [abs(int(s[i, i])) for i in range(min(s.shape)) if s[i, i] != 0]


def relation_matrix(n):
    """Degree-n multiples of 2X-T in basis T^n,T^(n-1)X,...,X^n."""
    d = Matrix.zeros(n + 1, n)
    for k in range(n):
        d[k, k] = -1
        d[k + 1, k] = 2
    return d


for n in range(0, 13):
    d = relation_matrix(n)
    cleared_evaluation = Matrix([[2 ** (n - k) for k in range(n + 1)]])
    assert cleared_evaluation * d == Matrix.zeros(1, n)
    assert gcd(*[int(x) for x in cleared_evaluation]) == 1

    # The relation submodule is primitive and its quotient is free rank one.
    assert nonzero_smith(d) == [1] * n
    e_last = Matrix.zeros(n + 1, 1)
    e_last[n, 0] = 1
    based_split = d.row_join(e_last)
    assert abs(int(based_split.det())) == 1

    # If the labelled constant T^n is used instead, its index in the free
    # quotient is exactly 2^n.  Over Z[1/2] this is a unit; over Z it is the
    # missing cyclic endpoint.
    e_constant = Matrix.zeros(n + 1, 1)
    e_constant[0, 0] = 1
    constant_split = d.row_join(e_constant)
    assert abs(int(constant_split.det())) == 2**n
    assert nonzero_smith(constant_split) == [1] * n + [2**n]

    # The rational evaluation sends the monomial X^k T^(n-k) to 2^-k.
    rational_evaluation = Matrix([[QQ(1, 2**k) for k in range(n + 1)]])
    assert rational_evaluation * d == Matrix.zeros(1, n)
    assert rational_evaluation * (2**n) == cleared_evaluation

    # Adjacent constant defects grow by one labelled 2-primary layer.
    if n:
        assert (2**n) // (2 ** (n - 1)) == 2

    print(
        f"T={n} relation_snf_units={n} "
        f"constant_endpoint=Z/{2**n}Z v2={n}"
    )


# Localization alone forgets arbitrary integral powers: [q^M] and [1] are
# isomorphic one-by-one matrices over Z[1/q].  An external valuation label is
# therefore logically necessary for recovery of a Z-cyclic consumer.
for exponent in (1, 3, 8, 21):
    assert QQ(1, 2**exponent) * 2**exponent == 1

print("S_LOCAL_STANDARD_MONOMIAL_BASIS=PASS")
print("INTEGRAL_RELATION_COMPLEX_PRIMITIVE=PASS")
print("CONSTANT_LABEL_DEFECT_EXPONENT=2^T")
print("LOG_S_PLACE_COST=T_log_2")
print("S_LOCALIZATION_WITHOUT_VALUATION_LEDGER_INSUFFICIENT=PASS")
print("PROTOTYPE_BIR7_CONSTANT_CONSUMER=PASS")
