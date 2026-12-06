# First exact arm-lift obstruction (the `s=2,v=1` page)

The symbol calculation in Note 1158 gives a uniform `z^2` mismatch, and the
same obstruction appears directly in the evaluated coefficient matrix. Using
the active chart and exact rational matrix from
`tools/check-d2-mixed-popov-signatures.py`, compare a current `v=1` arm column
with the image of all `v=0` columns (all radial shifts `u`) below the finite
wall.

For every current arm with `u=0,1,...,5`, exact rational row reduction gives

\[
 \operatorname{rank}[A_{v=0}\mid c_{u,a,r,1}]
 =\operatorname{rank}(A_{v=0})+1.
\]

So no lower-level packet, even with arbitrary rational coefficients and
arbitrary radial support, lifts that arm on the low-row quotient. Starting at
`u=6` the target enters the lower image; this is a post-wall tail effect and
does not provide a uniform boundary lift.

This is a finite exact certificate, not an all-order impossibility theorem. It
isolates the missing ingredient: a wall correction or arm syzygy must cancel
the one-dimensional residual class before the lower image can be used. The
obstruction occurs before determinant nonvanishing or the arithmetic norm step.

