# Even the ideal Bost numerator cannot close the rank-four packet

## An absolute floor for the analytic numerator

For a holomorphic map \(\varphi\) with \(\varphi(0)=0\), Jensen's formula
gives

\[
\int_{\mathbb T}\log|\varphi(z)|\,d\mu(z)
\geq\log|\varphi'(0)|.
\]

The Bost--Charles intersections used in the full-convexity theorem are

\[
\mathcal L_r\cdot\mathcal L_1
=\iint_{\mathbb T^2}
\log|\varphi(rz)-\varphi(w)|\,d\mu(z)d\mu(w).
\]

They are increasing from the \(r=0\) Jensen value.  Hence

\[
\mathcal L_r\cdot\mathcal L_1
\geq L:=\log|\varphi'(0)|
\qquad(0\leq r\leq1).
\]

The optimized full-convexity numerator is a convex combination

\[
N_m=\sum_hs_h^*
(\mathcal L_{r_h}\cdot\mathcal L_1),
\qquad
s_h^*\geq0,\quad\sum_hs_h^*=1.
\]

Therefore every admissible full-convexity choice satisfies the absolute
floor

\[
N_m\geq L.
\]

This also represents the unattainable best case of a univalent analytic
map; no Bost--Charles numerator can improve below it.

## Rank four already fails against the ideal floor

A holonomy contradiction for \(m=4\) would require

\[
\frac{N_4}{L-\tau_4}<4.
\]

Since \(N_4\geq L\), a necessary condition is

\[
\frac{L}{L-\tau_4}<4,
\qquad\text{or equivalently}\qquad
\tau_4<\frac34L.
\]

Even grant the optimistic lower profile from note 338,

\[
\tau_4=\frac{59}{48}.
\]

The exact universal-cover maximum is

\[
L\leq L_{\max}
=1.47633596597362\ldots,
\]

whereas

\[
\frac34L_{\max}
=1.10725197448021\ldots
<\frac{59}{48}
=1.2291666\ldots .
\]

At the absolute analytic optimum, the dimension upper bound can be no
smaller than

\[
\frac{L_{\max}}{L_{\max}-59/48}
=5.973\ldots>4.
\]

Using the direct three-column cost \(125/96\) makes the lower bound still
larger.

## Consequence

**THEOREM.**  No Bost--Charles bound whose numerator is an intersection
or a convex combination of intersections can contradict the
four-dimensional packet \(1,L_2,L_3,J_q\).  This includes the standard,
discrete-convexity, continuous-convexity, and full-convexity variants,
independently of the choice of subradii.

**BARRIER.**  The failure no longer comes from a nonoptimal contour,
metric, or numerical evaluation.  Even the ideal Jensen numerator is too
large relative to the mandatory prime-layer cost.

**TARGET.**  The remaining possibility is to use the full monodromy orbit
of \(J_q\).  Its conjugate differences generate additional independent
iterated integrals.  A larger actual dimension may improve the
dimension-to-denominator ratio even though the rank-four subpacket cannot
succeed.

