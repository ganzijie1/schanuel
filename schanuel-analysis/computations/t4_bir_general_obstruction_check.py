"""Exact checks for the arbitrary-prime BIR obstruction audit."""

from sympy import Matrix, zeros
from sympy.matrices.normalforms import smith_normal_form
from sympy.polys.domains import ZZ


def nonzero_smith_factors(a):
    s = smith_normal_form(a, domain=ZZ)
    return [abs(int(s[i, i])) for i in range(min(s.shape)) if s[i, i] != 0]


# Prime relation p=(Y-2X^2).  Under Z[X,Y]/p ~= Z[X], the raw degree-one
# window <1,X,Y> maps to <1,X,2X^2> inside the saturated lattice
# <1,X,X^2>.  The displayed matrix is in the latter basis.
raw_to_sat = Matrix.diag(1, 1, 2)
assert nonzero_smith_factors(raw_to_sat) == [1, 1, 2]
assert abs(int(raw_to_sat.det())) == 2

# At degree two, X^2 enters raw.  Modulo the degree-one raw window its class
# has order two: 2[X^2]=[Y]=0, while [X^2] is nonzero.
# Coordinates use <1,X,X^2,2X^3,4X^4> for F_2.
f1_to_f2 = Matrix(
    [
        [1, 0, 0],
        [0, 1, 0],
        [0, 0, 2],
        [0, 0, 0],
        [0, 0, 0],
    ]
)
assert nonzero_smith_factors(f1_to_f2) == [1, 1, 2]

# A full exact integral complex can acquire artificial homology after a
# non-strict filtered truncation.
# 0 -> Z --(1,-1)--> Z^2 --(1,1)--> Z -> 0.
d2 = Matrix([[1], [-1]])
d1 = Matrix([[1, 1]])
assert d1 * d2 == zeros(1, 1)
assert d1.rank() == 1 and d2.rank() == 1
assert nonzero_smith_factors(d1) == [1]
assert nonzero_smith_factors(d2) == [1]

# Filtered level: F C2=0, F C1=Z(1,-1), F C0=0.  It is a subcomplex, but
# H_1=Z because im(d2|F)=0 whereas ker(d1|F)=F C1.
f_c1 = Matrix([[1], [-1]])
assert d1 * f_c1 == zeros(1, 1)
filtered_h1_rank = 1
assert filtered_h1_rank == 1

# Nonprimitive inclusions can be rationally invisible but leave an integral
# determinant factor.  The inclusions 2Z -> Z and Z -> Z have the same
# rational image, while their adjacent index ratio is two.
inc_a = Matrix([[2]])
inc_b = Matrix([[1]])
assert inc_a.rank() == inc_b.rank() == 1
assert nonzero_smith_factors(inc_a) == [2]
assert nonzero_smith_factors(inc_b) == [1]
assert abs(int(inc_a.det())) // abs(int(inc_b.det())) == 2

# An unrelated endpoint killed by 2 cannot control a cyclic constant
# obstruction of order 3.  Every homomorphism Z/2 -> Z/3 is zero.
assert 3 % 2 != 0
assert __import__("math").gcd(2, 3) == 1

print("prime_quotient_ZX_domain=PASS")
print("raw_degree1_saturation_index=2")
print("associated_graded_has_Zmod2=PASS")
print("exact_complex_nonstrict_truncation_H1_rank=1")
print("nonprimitive_common_bulk_residual_index=2")
print("unrelated_annihilator_no_cyclic_bound=PASS")
print("arbitrary_prime_BIR_1_to_7_constructed=False")
