# Endpoint holonomy needs a filtered arithmetic saving

## 1. Why the pi determinant stops exactly at two

The OpenAI proof that the irrationality exponent of \(\pi\) is \(2\)
assumes rational approximations of exponent \(\nu>2\).  Its parameter
selection requires

\[
\nu(A-\theta)>1-\theta
\]

and, independently, the collision construction requires

\[
A^2<\theta,
\qquad 0<\theta<A<1.
\]

At the endpoint \(\nu=2\), these inequalities are incompatible.

**LEMMA 1 (endpoint incompatibility).**  There are no
\(0<\theta<A<1\) satisfying

\[
2(A-\theta)>1-\theta,\qquad A^2<\theta.
\]

**Proof.**  The first inequality gives \(A>(1+\theta)/2\).  Hence

\[
A^2>\frac{(1+\theta)^2}{4}
=\theta+\frac{(1-\theta)^2}{4}
>\theta,
\]

contrary to the second inequality.  \(\square\)

This is not an artifact of the chosen numerical constants.  The proof
uses arbitrarily many approximation pairs and arbitrarily large collision
dimension, but its strict determinant margin is proportional to the excess
over the Dirichlet endpoint.

## 2. Application to the counterexample curve

The rank-three counterexample curve gives a local parameter
\(\theta=t(y)\).  Gaussian continued fractions supply

\[
|r-\theta|\ll H(r)^{-2}.
\]

Equivalently, for every \(\nu<2\), sufficiently good convergents satisfy
\(|r-\theta|\le H(r)^{-\nu}\); they do not provide any fixed
\(\nu>2\).  This is exactly the critical endpoint allowed for every
irrational complex number.

Therefore even a perfect transfer of the OpenAI interpolation geometry,
with all moving-base denominator issues temporarily ignored, would only
recover the already compatible assertion that the approximation exponent
does not exceed \(2\).  It cannot exclude the Dirichlet sequence forced by
the existence of the hypothetical intersection point.

## 3. Ordinary collision cannot cross the endpoint

For \(n\) analytic rows in one Taylor group, determinant alternation forces
their nonzero Taylor degrees to be distinct.  The minimum possible total is

\[
0+1+\cdots+(n-1)=\frac{n(n-1)}2.
\]

This quadratic collision saving is sharp, as witnessed by
\(1,z,\ldots,z^{n-1}\).  Consequently no reorganization of ordinary
one-variable Taylor collision can replace the condition \(A^2<\theta\) by
a strictly stronger collision power.  A superquadratic gain would require
systematic lacunarity or an additional arithmetic divisibility, not merely
determinant antisymmetry.

## 4. A proportional arithmetic saving opens the endpoint

Suppose instead that the normalized arithmetic cost \(1-\theta\) in the
determinant lower bound can be replaced by

\[
\kappa(1-\theta)
\]

for some fixed \(\kappa<1\), while the quadratic collision condition remains
\(A^2<\theta\).  The approximation condition at \(\nu=2\) becomes

\[
2(A-\theta)>\kappa(1-\theta).
\]

**LEMMA 2 (any strict saving suffices).**  For every \(\kappa<1\), there
exist \(0<\theta<A<1\) such that

\[
A^2<\theta,\qquad
2(A-\theta)>\kappa(1-\theta).
\]

**Proof.**  At the upper endpoint \(A=\sqrt\theta\), the ratio of the two
sides is

\[
\frac{2(\sqrt\theta-\theta)}{1-\theta}
=\frac{2\sqrt\theta}{1+\sqrt\theta},
\]

which tends to \(1\) from below as \(\theta\to1\).  Choose \(\theta\)
so that this ratio exceeds \(\kappa\), then take \(A<\sqrt\theta\)
sufficiently close to \(\sqrt\theta\).  \(\square\)

Thus the curve route does not need a superquadratic analytic collision.
It needs any uniform positive-proportion reduction of the arithmetic
height cost.

## 5. The filtered-minor identity

Let \(V\) be a finite-dimensional auxiliary-function space with an
increasing integer **arithmetic-denominator** weight filtration

\[
0=V_{-1}\subset V_0\subset\cdots\subset V_H=V,
\]

and let \(E:V\to K^M\) be a surjective evaluation/jet map.  Put

\[
r(k)=\operatorname{rank}E(V_k).
\]

Choose a minimum-total-weight set of columns whose images form a basis of
\(K^M\).  The greedy algorithm for the associated linear matroid selects
exactly \(r(k)-r(k-1)\) columns of weight \(k\).  Therefore its total weight
is

\[
\sum_{k=0}^H k\bigl(r(k)-r(k-1)\bigr)
=HM-\sum_{k=0}^{H-1}r(k).
\]

**THEOREM 3 (filtered arithmetic saving).**  If, uniformly in the auxiliary
parameters,

\[
\sum_{k=0}^{H-1}r(k)\ge\delta HM
\]

for some \(\delta>0\), then there is a full-rank minor whose total column
weight is at most

\[
(1-\delta)HM.
\]

When denominator clearing charges a column proportionally to its actual
weight, rather than the worst upper bound \(H\), this gives the endpoint
column saving \(\delta\).

After the row denominator content \(\bar b MH\) is returned, the normalized
arithmetic cost is

\[
(1-\bar b)-\delta,
\]

not \((1-\delta)(1-\bar b)\).  Thus it has the form required by Lemma 2
whenever

\[
\delta\ge\delta_0(1-\bar b)
\]

for some fixed \(\delta_0>0\).  A uniform fixed \(\delta>0\) is stronger
than necessary.

The theorem is elementary, but it isolates information not used in the
coarse height estimate of note 299.  Knowing only that a typical section
has degree \(\Theta(H)\) loses the leading coefficient; at the Dirichlet
endpoint that coefficient is decisive.

The word “arithmetic” is indispensable.  In the OpenAI matrix a column has
total auxiliary weight \(w_0h+w\alpha\), but only \(w\alpha\) measures the
denominators \(q^\alpha\); lowering the exponent \(h\) of the denominator-
free \(Y\)-coordinate creates no arithmetic saving.  A rank profile for
the total Hilbert filtration can therefore be large while the relevant
denominator-weight rank profile remains too small.  Confusing these two
filtrations would falsely suggest an improvement of the optimal exponent
two for \(\pi\), contradicting Dirichlet approximation.

For calibration, take \(V_H=K[z]_{\le H}\) and all jets of orders
\(0,\ldots,H\) at one point.  Then \(r(k)=k+1\), and

\[
\sum_{k=0}^{H-1}r(k)=\frac{H(H+1)}2.
\]

The minimum column weight is \(H(H+1)/2\), exactly equal to the total row
derivative weight.  The net moving-point denominator is zero: this is the
constant Wronskian model.  It also shows why both column and row weights
must be retained in the cylinder calculation.

## 6. Why this is not already a proof

Three compatibility checks remain.

1. The rank profile \(r(k)\) must be computed for the exact logarithmic
   evaluation/jet rows using the denominator-weight filtration, not the
   total auxiliary degree and not unrestricted intrinsic jets on the curve.
2. The denominator of a selected column must be bounded by its filtered
   weight in the same integral lattice used by the analytic translation.
   Projective Plucker height can hide a common normalization scalar.
3. The row rescalings that return denominator content, represented by
   \(\bar b\) in the OpenAI ledger, must be retained.  A column saving that
   is exactly cancelled by lost row content gives no net \(\kappa<1\).

The genus-zero constant Wronskian of note 301 verifies these issues only
for complete intrinsic rational jets.  The Schanuel problem uses transverse
radial jets and logarithmic primitives, where residues and normal
directions intervene.

## 7. Revised determinant target

**TARGET (filtered curve minor).**  For the exact rank-three cylinder
evaluation matrix restricted to the coordinate ring of the fixed
counterexample curve, equip columns with their actual denominator weight
after integral normalization, and prove a rank-profile estimate

\[
\sum_{k<H}r(k)\ge\delta_0(1-\bar b)HM
\]

for some fixed \(\delta_0>0\), and an integral normalization estimate
preserving a positive fraction of that saving after row rescaling.

By Lemma 2, any positive fraction of the baseline cost that survives the
full arithmetic ledger is enough in principle to cross the critical
exponent \(2\).  This is a strictly more precise and potentially weaker
requirement than the direct sublinear-distance target of note 314.

**BARRIER.**  The OpenAI holonomy method by itself does not provide this
saving: its universal arithmetic estimate charges every selected column at
the maximal weight and is intentionally sharp enough to coexist with
Dirichlet approximation.  The new input must come from the fixed curve's
filtered coordinate ring and must survive the logarithmic normal-jet
normalization.

**Subsequent audit.**  Note 316 proves that the complete intrinsic
curve-jet model does not provide this input: its minimum filtered column
weight and its analytic collision saving are the same confluent
Vandermonde energy at exponent two.  Any surviving saving must occur only
after that universal factor is removed, in the residual logarithmic normal
determinant.
