# The balanced carrier has a positive metric surplus

> **Correction (Note 421).**  This note saturates the Wronskian target line
> but not the source exterior line.  After source saturation, the saving is
> (log(d_k/g_k)), where (g_k) is the gcd of the source Pluecker
> coordinates.  The full proven von Staudt divisor divides (g_k), and exact
> computation gives (d_k=g_k) through weight 78.  The claimed positive
> (m^3\log m/6) surplus is withdrawn.

## 1. Coefficient norms and primitive saturation

For an integral polynomial \(P(\lambda)=\sum_jp_j\lambda^j\), use the
coefficient norm

\[
 \|P\|_1=\sum_j|p_j|.
\]

Let the two weight-\(k\) balanced columns be

\[
 P_k=\widetilde G_k,
 \qquad
 S_k=(2-\lambda)\widetilde G_{k-2},
\]

both of affine degree at most \(r=k/2\).  Write

\[
 P_kS_k'-S_kP_k'=d_kw_k,
 \qquad
 d_k=\operatorname{content}(P_kS_k'-S_kP_k'),            \tag{1.1}
\]

with \(w_k\) primitive.

### LEMMA 1.1 (balanced bracket norm)

\[
 \boxed{
 \log\|w_k\|_1
 \le
 \log\|P_k\|_1+
 \log\|S_k\|_1-
 \log d_k+
 \log k.}                                                \tag{1.2}
\]

### Proof

For a degree-\(r\) polynomial,

\[
 \|P'\|_1\le r\|P\|_1.
\]

The convolution inequality for \(\ell^1\) coefficients gives

\[
 \|P_kS_k'-S_kP_k'\|_1
 \le2r\|P_k\|_1\|S_k\|_1
 =k\|P_k\|_1\|S_k\|_1.
\]

Divide by \(d_k\) and take logarithms. \(\square\)

This is the required product-formula audit.  Scaling a line by \(d_k\) alone
is neutral, but primitive saturation of the image of a bilinear bracket saves
\(\log d_k\) relative to the two input norms; the derivative operator returns
only \(\log k\).

## 2. Convolution over the ordered-word flag

At order \(s\), take \(k=2s+4\) and multiplicity

\[
 q_{m,s}=(m-2s+1)^2.
\]

Notes 410--411 give

\[
 \log d_{2s+4}
 \ge\log\operatorname{den}_{\rm odd}(B_{2s}).             \tag{2.1}
\]

Therefore Lemma 1.1 guarantees the total metrized saving

\[
 \mathcal G_m\ge
 \sum_{1\le s\le m/2}q_{m,s}
 \left(
  \log\operatorname{den}_{\rm odd}(B_{2s})
  -\log(2s+4)
 \right).                                                 \tag{2.2}
\]

### WITHDRAWN CLAIM 2.1 (unsaturated target-line surplus)

\[
 \boxed{
 \mathcal G_m
 \ge\frac16m^3\log m+O(m^3).}                            \tag{2.3}
\]

### Proof

Proposition 3.1 of Note 410 gives

\[
 \sum_sq_{m,s}
 \log\operatorname{den}_{\rm odd}(B_{2s})
 =\frac13m^3\log m+O(m^3).                               \tag{2.4}
\]

On the other hand, comparison with an integral gives

\[
 \sum_sq_{m,s}\log(2s+4)
 =\frac16m^3\log m+O(m^3),                               \tag{2.5}
\]

because

\[
 \sum_{s\le m/2}(m-2s+1)^2=\frac16m^3+O(m^2).
\]

Subtracting (2.5) from (2.4) proves (2.3).  The exact finite sums and their
normalization are checked by `check-theta-simplex-convolution.py`. \(\square\)

## 3. Consequence for the critical wall

The exponent-two deficit in Note 401 is \(O(m^3)\), with no \(\log m\)
factor.  The strict positive surplus (2.3) therefore dominates it.  In
particular, the primitive Eisenstein coefficient heights do **not** consume the
multilevel theta divisor: the elementary derivative norm costs only half of its
leading logarithmic coefficient.

This closes clause 2 of the lift problem in Note 411 at the coefficient-line
level.  It does not make the numerical jet determinant algebraic.

## 4. Remaining determinant theorem

Two independent gates remain.  First, one must construct one separated-weight
jet minor whose columns realize the graded carrier lattice of Note 411 and whose
analytic Taylor collisions realize the quadratic \(H\)-orders of Note 401.

### TARGET 4.1 (strict carrier jet lift)

For all sufficiently large \(m\), choose a full-rank minor of the jet evaluation
map on the carrier-tensored ordered-word space such that:

1. its integral column lattice has the graded Smith index of Note 411;
2. its archimedean operator norm is bounded by the product of the two input
   Eisenstein norms and the derivative costs used in Lemma 1.1; and
3. its Taylor-order sum retains the exact quadratic-relation collision gain.

If this strict lift holds, (2.3) supplies a supercritical
\(m^3\log m\) margin.

Second, the determinant must be placed in a product-formula field.  The
hypothesis \(\log2\log3\in\mathbb Q\) does not make \(\log2\) or \(\log3\)
algebraic, so a fixed-point jet minor generally lies in the transcendental field
\(\mathbb Q(\log2,\log3)\).  One still needs either the rational approximate-
centre determinant of Note 401 or the finite circuit norm specialization of
Note 408, with selected-sheet smallness preserved.

Only the combination

\[
 \text{strict carrier jet lift}
 +\text{algebraic specialization/orbit propagation}       \tag{4.1}
\]

turns the supercritical metric margin into determinant vanishing.  That
vanishing would violate the Noetherian multiplicity bound, producing the
exceptional formal germ excluded by Ax--Schanuel.
