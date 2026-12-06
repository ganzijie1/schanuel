# The Artinian discrete Tate target is now an explicit integer

Let `V` be an `r`-dimensional space of homogeneous degree-`d` equations on
`P^m`, obtained by homogenizing the specialized relation equations on a Tate
fibre. Put
\[
 N=\binom{m+d}{d}.
\]
In the range proved by Lin,
\[
 r>N-\binom{d+2}{2},
\]
the maximum length of a zero-dimensional common zero scheme is
\[
 u_r(d,m)=H'_{r-(m-1)}(d,m).
\]
Consequently, producing
\[
 H'_{r-(m-1)}(d,m)+1
\]
distinct branch-labelled Tate translates in the common zero locus forces
that locus to be positive-dimensional. This conclusion alone is not yet a
Schanuel contradiction: `W` already has dimension `n-1`. To close by
minimality, the points must additionally force a rational affine direction,
as in Note 2275, or the resulting positive-dimensional fibre must be shown
to contain such a direction.

The quantity is completely combinatorial. List in descending lexicographic
order the tuples
\[
 \Omega'(d,m)=\{\alpha\in\mathbb N_0^{m+1}:
 \sum\alpha_i=d,\ d\notin\{\alpha_2,\ldots,\alpha_m\}\}.
\]
If the requested tuple is `(alpha_1,...,alpha_{m+1})`, then
\[
 H'=\alpha_1d^{m-1}+\alpha_2d^{m-2}+\cdots+\alpha_m.
\]

The script `tools/artinian_tate_orbit_bound.py` evaluates this threshold.
For example,
\[
 (m,d,r)=(2,2,2)quad\Longrightarrow\quad u_r=4,
\]
so five distinct Tate points suffice, while `(2,2,6)` has `u_r=0` and one
point already prevents a zero-dimensional empty intersection.

In the uppermost range `r>N-3d+1`, the formula simplifies to
\[
 u_r=N-r.
\]
Thus a very large relation space may reduce the arithmetic target from an
exponential tensor grid to only its codimension plus one points.

This does not create those points; it turns part of the missing period theorem into
a quantitative finite statement. Before applying it to a minimal
counterexample one must verify that homogenization preserves `r` independent
forms and that the relevant projective common zero scheme is
zero-dimensional. The combinatorial implementation and the top-range
formula are checked by `tools/check-note2274-artinian-orbit-bound.py`.
