# Symmetric tensor powers give arbitrarily deep deck grids

Notes 2333--2335 rule out multiplicity from Frobenius towers and ordinary
Legendre-parameter jets.  They do not rule out multiplicity in tensor
degree.

Let
\[
 F(x,y)=xy-q,qquad T=2\pi i,                        \tag{1}
\]
and define the forward deck differences
\[
 \Delta_xP=P(x+T,y)-P(x,y),
 \qquad
 \Delta_yP=P(x,y+T)-P(x,y).                         \tag{2}
\]
For every integer `k>=1`, one has the exact identity
\[
 \boxed{
 \Delta_x^k\Delta_y^kF(x,y)^k=(k!)^2T^{2k}.}        \tag{3}
\]

Indeed,
\[
 F^k=\sum_{j=0}^k{k\choose j}(xy)^{k-j}(-q)^j.      \tag{4}
\]
Every term with `j>0` has degree less than `k` in both `x` and `y`, so one
of the two `k`th differences kills it.  The leading term `x^k y^k` gives
`k!T^k` in each variable, proving (3).

Thus, under the hypothetical relation `xy=q`, propagation to one
`(k+1) by (k+1)` deck grid would force the nonzero Tate anchor
\[
 (k!)^2T^{2k}=0.                                     \tag{5}
\]
The four-corner packet of Note 2331 is exactly the case `k=1`.

This supplies the only surviving scalable multiplicity mechanism found so
far:

* not extension-field levels `p^s` (Note 2333);
* not higher orbit derivatives (Note 2335);
* but symmetric/divided tensor powers of the extended flattening complex.

If the first Hasse layer can be functorially lifted to the `k`th divided
power, its sign-content exponent may scale by `k`, potentially replacing
the `1/24` constant by `k/24`.  The decisive audit is whether this gain
survives primitive normalization or is merely the tensor-power analogue of
the square-basis neutrality in Note 2326.

The next construction target is therefore a divided-power rectangular
complex whose top Bockstein is (3), with integral normalization by `k!` and
with the non-cusp Hasse projector acting on every tensor level.

Checker: `tools/check-note2336-higher-deck-grid.py`.

