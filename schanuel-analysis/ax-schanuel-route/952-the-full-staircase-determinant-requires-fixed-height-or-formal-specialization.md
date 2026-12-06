# The full staircase determinant requires fixed-height or formal specialization

Status: BARRIER for reusing the polynomial-denominator Minkowski grid;
TARGET for a specialization-sensitive formal comparison.

The paired determinant of Note 951 has horizontal degree

    deg_x Delta_n = n^2/2.

If it is evaluated at an algebraic grid point of height log Q, the standard
height functoriality cost is

    (n^2/2) log Q.

For every polynomially growing grid Q=n^kappa this is

    (kappa/2)n^2 log n,

which dominates the O(n^2) p=7 Airy window. The scale comparison is checked
in `tools/check_paired_determinant_grid_height_barrier.py`.

The exact monomial formula shows that nonvanishing itself needs no growing
avoidance grid: any fixed algebraic center with x nonzero works. But a fixed
algebraic center does not automatically carry the specialization-sensitive
period/Yoneda class attached to the selected transcendental circuit point.
Using it without such a comparison would detach the auxiliary determinant
from the assumed Schanuel counterexample.

Therefore the next chain map must use one of two routes:

1. a fixed-height algebraic center together with a proved horizontal period
   transport from the selected circuit germ; or
2. a coefficient/Hasse construction directly over the completed local ring
   at the selected circuit, so no degree-times-grid-height evaluation occurs.

This is the same specialization-sensitive interface isolated in Notes 812,
813, and 944, now with an exact quantitative reason that the old growing
grid cannot be reused at full staircase rank.
