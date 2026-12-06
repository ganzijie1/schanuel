# Simple zeta poles have low displacement rank but full Smith rank

## Status

`THEOREM` in the Kellner simple-zero local model.  `BARRIER` for scalar
resultants, fixed-order subresultants, and sublinear-rank stabilization.

## 1. The branch block is Cauchy, not rank one

On a nonsingular irregular branch write

\[
 F_\beta(q)=p(q-\chi_\beta)u_\beta(q),
 \qquad u_\beta(q)\in\mathbb Z_p^\times.
\]

After fixing row and column residue classes, the principal normalized
block is, up to units,

\[
 C_{xy}=\frac1{q_0+x+y-\chi_\beta}.
\]

For distinct \(x_i,y_j\), the Cauchy determinant is

\[
 \det(C_{x_i y_j})
 =\frac{
 \prod_{i<j}(x_j-x_i)
 \prod_{i<j}(y_j-y_i)}
 {\prod_{i,j}(q_0+x_i+y_j-\chi_\beta)}.
\]

Thus the block has full ordinary rank.  The two Vandermonde numerators
are exactly the row and column Kummer factors, while every pole denominator
remains.  Double Kummer divisibility and full-rank irregular loss coexist.

The matrix satisfies a rank-one displacement equation of Sylvester type,
but solving that equation divides by all \(x_i+y_j-\chi_\beta\) again.
Low displacement rank compresses the description, not the Smith
denominator.

## 2. Negative Smith slopes

If one high valuation layer occupies a central antidiagonal, then

\[
 A=p^{-D}UP+R,
\]

where \(P\) is the reverse permutation, \(U\) is a diagonal unit matrix,
and \(R\) is integral.  Hence

\[
 p^D A\bmod p=UP
\]

is invertible.  The matrix has \(n\) negative Smith slopes of depth \(D\)
and

\[
 v_p(\det A)=-nD.
\]

A rank-\(r\) correction can remove at most \(r\) of these leading
directions.  If \(r<n\), at least \(n-r\) negative slopes remain.

For \(r=n\), an integral unimodular stabilization leaves the Fitting ideal
unchanged.  Auxiliary columns carrying \(p^{-D}\) merely transfer the
same denominator, while nonintegral elimination changes the primitive
source/target lattice and invalidates the Kummer comparison.

## 3. Sharp worst-case reservoir size

For \(B_p\) branches, the high layers may forbid \(B_p\) disjoint column
intervals of length \(n\).  To retain \(n\) columns containing no high
layer then requires

\[
 N\ge(B_p+1)n.
\]

Consequently the \(B_pn\) deletion term in Note 456 is worst-case sharp
under simple-zero data alone.  A uniform bound on \(B_p\) would make
linear width sufficient, but the known bound \(B_p=O(n)\) permits the
quadratic wall.

`BARRIER.` A scalar resultant, fixed-order subresultant, or
\(o(n)\)-rank auxiliary block cannot remove the irregular denominator
while preserving the same saturated Fitting module.  Any improvement
over Note 456 must use arithmetic information correlating the branches,
actual numerator cancellation beyond the two Vandermondes, or a different
global realization rather than a compressed description of the same
Cauchy poles.

