"""Padé levels converge to the residual ideal, while p-power factors vanish over Q."""
import sympy as sp
from check_three_channel_pade_frame import pair, x


for L in range(1, 7):
    P, Q = pair(L, L)
    residual_series = sp.series(P - sp.exp(x) * Q, x, 0, 2 * L + 1).removeO()
    assert sp.expand(residual_series) == 0
    P2, Q2 = pair(L + 1, L + 1)
    cross = sp.series(P * Q2 - P2 * Q, x, 0, 2 * L + 1).removeO()
    assert sp.expand(cross) == 0

# Over characteristic zero, multiplying a horizontal parameter by p^T
# does not change its ideal: the reduced Groebner basis is still [z].
z = sp.symbols("z")
for T in range(1, 6):
    basis = sp.groebner([7**T * z], z, domain=sp.QQ)
    assert basis.polys[0].as_expr() == z

print("Pade horizontal limit is compatible, but vertical p-depth disappears over C: passed")
