# Note 1711. Cone-constrained Siegel selection needs the last minimum

## 1. Conclusion

In the lowest-frequency chart, all terminal residuals have one oriented
sign.  It would therefore suffice to choose an exact kernel vector whose
free coordinates have one strict sign at the selected real place.
However, ordinary adelic Siegel selection does not provide such a vector
at its usual height.

The obstruction is structural: unconstrained Siegel lemmas control the
first successive minimum (or a geometric mean of successive minima),
whereas forcing a lattice point into a prescribed orthant requires the
covering radius, hence the last successive minimum.  The already proved
\[
 \log\rho_{B_0}=O(T\log T)
\]
controls the selected real chart map, but gives no bound for this
finite-place anisotropy.

## 2. What a cone theorem actually gives

Let \(\Lambda\subset\mathbf R^L\) be a full lattice with Euclidean
covering radius \(\mu(\Lambda)\).  For every \(\varepsilon>0\), choose a
lattice point within \(\mu\) of
\((\mu+\varepsilon)(1,\ldots,1)\).  Every coordinate is positive and

\[
 \|\lambda\|_\infty\leq2\mu(\Lambda)+\varepsilon.              \tag{2.1}
\]

Conversely, a uniform orthant theorem must control a quantity of this
size.  Standard transference estimates give only

\[
 \mu(\Lambda)\ll L\,\lambda_L(\Lambda),                        \tag{2.2}
\]

not a bound in terms of \(\lambda_1\).  Minkowski's second theorem
controls the product \(\prod_i\lambda_i\), so it cannot replace
\(\lambda_L\) by the geometric mean without an additional
well-roundedness hypothesis.

The solid angle \(2^{-L}\) is not the main loss: for a round lattice it
changes the required radius only by a constant factor.  The fatal loss
is arithmetic anisotropy.

## 3. Exact kernel counterexample with perfect real conditioning

Fix integers \(L\ge2\) and \(H>L\), and consider

\[
 Hx_0+u_1+\cdots+u_L=0.                                      \tag{3.1}
\]

The projected integral kernel is

\[
 \Lambda_{H,L}=\{u\in\mathbf Z^L:\ \sum_i u_i\equiv0\pmod H\}.
                                                                    \tag{3.2}
\]

It has index and covolume \(H\).  It contains the constant-size
unconstrained vectors \(e_i-e_j\), so \(\lambda_1\le\sqrt2\).  But if
every \(u_i>0\), then \(\sum_i u_i\) is a positive multiple of \(H\);
hence

\[
 \|u\|_\infty\geq H/L.                                       \tag{3.3}
\]

The selected real chart is exceptionally well conditioned:
\[
 x_0=-H^{-1}\sum_i u_i,
\]
whose row operator norm is at most \(L/H\) in the sup norm.  Thus even a
vanishingly small selected-place chart constant does not control the
positive kernel minimum.

This also displays the height loss.  Unconstrained selection sees a
first minimum independent of \(H\), while cone selection pays
\(\log H-\log L\), the full logarithmic covolume.  In a rank-\(L\)
adelic problem where \(\log\det\Lambda\) is \(O(LB)\), this can restore
an \(O(LB)\) cost instead of the \(O(B)\) geometric-mean cost.  That is
the same generic factor which the short Bezout route was designed to
avoid.

## 4. The always-available positive cofactor vector

Write the exact symbolic chart as
\[
 A_{B_0}c_{B_0}+A_{E_0}u=0.
\]
Taking every free coordinate equal to one and clearing the chart
denominator gives
\[
 u_e=D_0,\qquad
 c_{B_0}=-\operatorname{adj}(A_{B_0})A_{E_0}\mathbf1.         \tag{4.1}
\]

At the selected place all \(u_e\) have the common sign of \(D_0\), so
terminal residuals cannot cancel.  This is a valid exact polynomial
kernel vector.  Its coefficient height, however, is the cofactor height:
generic determinant estimates sum \(N\) row heights and can cost
\(O(NB)\), rather than the required additive short-certificate scale.
Selected-place conditioning bounds values of these ratios, not their
global polynomial coefficients or nonselected valuations.

Allowing general positive \(u_e\) asks for simultaneous cancellation of
cofactor coefficients while retaining one real orthant.  That is exactly
a cone-constrained lattice problem and, without a last-minimum theorem,
does not improve (4.1).

## 5. Adelic formulation

At nonselected places the usual adelic convex bodies are balanced.  At
the selected real place, intersecting with one orthant destroys central
symmetry.  Blichfeldt-type arguments can recover a point only after a
translation/covering-radius enlargement.  Taking differences of two
points restores an exact lattice vector but destroys the sign condition.

Therefore an adelic proof would need a new family-specific assertion:
\[
 \lambda_L(\Lambda_{\rm kernel})\le
 \exp\{O(T\log T)\}
\]
in compatible coordinates, or an equally strong covering-radius bound.
Neither the product formula, ordinary Bombieri--Vaaler Siegel, nor
\(\log\rho_{B_0}=O(T\log T)\) supplies it.

## 6. Comparison with the colon/Bezout route

### Saturated kernel bases do not remove the cone obstruction

One may first replace fixed circuit generators by a saturated PID kernel
basis \(C\).  Determinantal-divisor identities can then remove common
content from the residual row \(vC\); in favorable cases its gcd is only
a power of \(\Theta\).  This is valuable for the colon calculation, but
it does not by itself solve sign selection.

Indeed, write the original free-coordinate projection of the saturated
basis as \(U\).  A parameter vector \(y\) has the required sign exactly
when
\[
 U(\theta)y\in\mathbf R_{>0}^L.                               \tag{6.1}
\]
Changing the saturated basis replaces \(U\) by \(UV\) with unimodular
\(V\), and simultaneously replaces the parameter lattice by
\(V^{-1}\mathbf Z^L\).  Thus the intrinsic lattice--cone intersection
and its minimum height do not improve.

The family (3.1) already has a saturated kernel: the defining row
\((H,1,\ldots,1)\) is primitive, so its integral kernel is saturated.
Nevertheless (3.3) forces every strictly positive free projection to
have size at least \(H/L\), while a signed kernel vector has constant
size.  Hence saturation and removal of augmented determinantal content
do not control either the last successive minimum or the aperture of
(6.1) relative to the arithmetic lattice.

If a special saturated basis simultaneously had short coefficient
vectors at every place and a quantitatively well-conditioned
\(U(\theta)\), that would be a genuine new theorem and could revive the
cone route.  It is stronger than the known selected-place chart
conditioning, which concerns \(A_{B_0}^{-1}A_{E_0}\), not the adelic
successive minima of a saturated kernel basis.

The cone route is useful only under an additional well-roundedness or
last-minimum theorem.  Without it:

* it has a trivial exact solution, but at cofactor height;
* its general geometry-of-numbers bound can lose the full rank factor;
* selected-place conditioning does not repair the finite-place loss.

The short colon/Bezout certificate remains more economical because it
targets one structured residual combination directly and asks for an
additive height bound, rather than controlling every lattice direction.
The checker verifies (3.2)--(3.3), the index \(H\), the short signed
vectors, and the exact positive cofactor construction in finite examples.
