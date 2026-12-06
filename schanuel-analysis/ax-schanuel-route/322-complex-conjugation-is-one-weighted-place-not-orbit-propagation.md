# Complex conjugation is one weighted place, not orbit propagation

## 1. The automatic conjugate zero

Let

\[
y=\exp(\alpha a)\in C(\mathbb C),
\qquad
a=(a_1,a_2,a_3)\in\overline{\mathbb Q}^3.
\]

Complex conjugation is continuous and commutes with the analytic
exponential, so

\[
\overline y=\exp(\overline\alpha\,\overline a)
\in\overline C(\mathbb C).                                \tag{1.1}
\]

Thus the selected numerical intersection always has a conjugate
intersection.  Any analytic determinant estimate at the selected
embedding has the same absolute value at its complex conjugate.

This is genuine matching, but it is not a second inequivalent
archimedean place.

## 2. Product-formula bookkeeping

Let \(E\) be a number field containing the coefficients of \(C\) and the
coordinates of \(a\).  There are two equivalent conventions.

1. Count all embeddings \(E\hookrightarrow\mathbb C\).  A nonreal
   embedding and its conjugate count separately, so (1.1) gives automatic
   matching count \(s=2\).
2. Count archimedean places.  The conjugate pair is one complex place with
   local weight \(2\), so it is one matched place of weight \(2\).

The product formula gives the same norm ledger in both conventions.
Calling the pair two embeddings does not double the analytic gain without
also counting both embeddings in

\[
d=[E:\mathbb Q].
\]

If one instead works over \(\mathbb Q(i)\), as in a Gaussian determinant,
complex conjugation does not fix the base field.  The conjugate pair is
absorbed by taking half of the absolute norm, and the arithmetic degree is

\[
d_i=[E:\mathbb Q(i)].
\]

Again there is no free second matching place.

## 3. The rank-three degree lower bound

Because \(a_1,a_2,a_3\) are linearly independent over \(\mathbb Q\), every
field containing them satisfies

\[
[E:\mathbb Q]\geq3.                                      \tag{3.1}
\]

Therefore the matching supplied automatically by one nonreal place has

\[
\frac{s}{d}\leq\frac23.                                  \tag{3.2}
\]

At a real place the automatic weight is only one and the ratio is at most
\(1/3\).

In the Gaussian convention, \(a_1,a_2,a_3\) cannot all lie in
\(\mathbb Q(i)\), whose \(\mathbb Q\)-dimension is two.  Hence

\[
[E:\mathbb Q(i)]\geq2.                                   \tag{3.3}
\]

The relative embeddings fix \(i\), while complex conjugation sends
\(i\) to \(-i\); it does not give a second relative matching embedding.

## 4. Calibration by the matched-logarithm theorem

The partial-matching theorem audited in note 298 gives, for one normalized
logarithm,

\[
\mu(x)\leq\frac{2d}{s}.                                   \tag{4.1}
\]

Only full matching \(s=d\) recovers the optimal exponent \(2\).  With only
the automatic conjugate pair, (3.1)--(3.2) give

\[
\frac{2d}{s}\geq3.                                       \tag{4.2}
\]

In the Gaussian convention, (3.3) gives the still weaker automatic bound
\(2d_i\geq4\).  For the two-logarithm quotient calibration, the
corresponding factor \(3d/s\) is at least \(9/2\).

Thus complex conjugation improves a one-embedding absolute count by the
expected local multiplicity, but it does not cross the exponent-two
endpoint needed by the rank-three approximation route.

## 5. Consequence for the residual determinant

The residual Pluecker coordinate of note 320 is automatically small at a
selected complex place and its conjugate.  In the product formula these
are the two weights of one complex place.  The unmatched archimedean
places still contribute their full growth bounds.

Accordingly, the orbit-propagation target should be stated using
**inequivalent weighted archimedean places**:

> propagate the selected logarithmic identity to enough other
> archimedean places that the total matched weight reaches the threshold
> required by the determinant ledger.

The automatic conjugate pair is the baseline contribution, not the
missing propagation theorem.  Neither coefficient conjugation nor
restriction of scalars supplies the remaining places.

## Reference

- Gregory V. Chudnovsky, *Irrationality exponents of logarithmic numbers:
  Values, quotients, and graded approximation*, arXiv:2610.28079v1 (2026),
  especially the partial-matching bound \(\mu(x)\leq2d/s\).

