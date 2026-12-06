# A bounded-shift Minkowski grid avoids the zero Plucker packet

## Status

THEOREM for the finite packet avoidance; REDUCTION for its use on the
cofactor-etale cover.

## 1. Direction selection

Let G_1,...,G_r be the nonzero algebraic Plucker generators on a fixed etale
chart, with degrees at most D. Choose an integral direction w in the
cofactor coordinates such that at least one restriction

    g_j(t) = G_j(p + t w)

is not identically zero. Such a direction exists because the common zero set
of all directional restrictions is a proper algebraic subset; a bounded
integer search supplies one with height O(log D).

For the chosen j, g_j is a nonzero one-variable polynomial of degree at most
D, and hence has at most D roots.

## 2. Bounded shifts

Take a Minkowski grid denominator Q and use the D+1 nearby shifts

    xi_(Q,r) = xi_Q + (r/Q) w,
    0 <= r <= D.                                      (2.1)

All shifts remain in the same fixed etale compact neighbourhood once Q is
large compared with D. At least one r has g_j(r/Q) nonzero, because a
nonzero polynomial of degree at most D cannot vanish at D+1 distinct points.

The selected algebraic inverse-branch lifts z_(Q,r) have bounded conjugates
and height

    h(z_(Q,r)) = O(log Q + log D).                       (2.2)

For Q=L^kappa and D=O(L), this is O(log L), so the section height estimate of
Note 917 remains O(L log L).

## 3. Preservation of the analytic estimates

The shifts are O(D/Q) in every archimedean embedding. Taking Q to be a
sufficiently large fixed polynomial power of L keeps all selected points in
the same compact chart. The Pade remainder and all fixed-order derivatives
change by only a polynomial factor in L, which is absorbed in the existing
O(L log L) ledger.

Thus one can choose a grid point at which the ideal-valued Plucker packet is
nonzero without sacrificing etaleness, bounded conjugates, or the Airy
separated-scale margin.

## 4. Consequence for the final dichotomy

At the selected shift there are two cases:

1. a generator G_j(z_(Q,r)) is nonzero, so the ideal-valued adelic morphism
   is a genuine nonzero section and the degree inequality of Note 923 applies;
2. every generator vanishes for every bounded shift and every sufficiently
   large Q. The directional polynomial argument then forces all G_j to
   vanish identically on the etale chart, contradicting the primitive
   three-channel frame and Note 842.

Therefore the zero-packet alternative can be removed by a bounded-shift
choice. The remaining issue is the construction of the ideal-valued
companion morphism, not nonvanishing of the selected grid specialization.

The exact one-variable root-counting model is checked in
tools/check_bounded_shift_grid_avoidance.py.
