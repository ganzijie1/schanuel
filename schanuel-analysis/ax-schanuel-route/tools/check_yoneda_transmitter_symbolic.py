"""Symbolic checks for the local Yoneda transmitter used in Note 911."""
import sympy as sp


p, mu, c = sp.symbols("p mu c")
a = sp.symbols("a", integer=True, positive=True)

# The determinant and the first determinantal ideal are the invariants needed
# for the two-step extension.  A unit upper-right class is represented by c.
Q = sp.Matrix([[p**a, c], [0, mu]])
assert sp.factor(Q.det() - p**a * mu) == 0
assert sp.gcd(Q[0, 0], Q[0, 1], Q[1, 0], Q[1, 1]) == 1

# After specializing p=7, mu=7^b and c=1, Smith factors are (1,7^(a+b)).
from sympy.matrices.normalforms import smith_normal_form
from sympy.polys.domains import ZZ

for aa in range(1, 5):
    for bb in range(1, 5):
        S = smith_normal_form(sp.Matrix([[7**aa, 1], [0, 7**bb]]), domain=ZZ)
        diag = sorted(abs(int(S[i, i])) for i in range(2))
        assert diag == [1, 7 ** (aa + bb)]

print("local Yoneda transmitter determinant, primitive minor, and Smith transfer: passed")
