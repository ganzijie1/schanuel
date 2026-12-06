# Rectangular checkerboard Pluecker norm keeps the square leading exponent

## Status

`THEOREM` for the archimedean Pluecker norm of the rectangular moment
matrix.  This proves only the analytic half of the proposed rectangular
redesign; it does not authorize prime-dependent choices of a minor.

## 1. Rectangular moment matrix

Let

\[
 a_j=\sum_{\nu\ge1}c_\nu\alpha_\nu^{K+6j},
 \qquad x_\nu=\alpha_\nu^6,
\]

under the hypotheses of Note 436, and assume additionally that
\(\rho=\sup_\nu|x_\nu|<1\), as at the fixed checkerboard target after the
harmless global spectral scaling.  For any \(m\ge n\), put

\[
 M_{n,m}=(a_{i+j})_{0\le i<n,,0\le j<m}.
\]

Write \(P_J=\det M_{[:,J]}\) for its maximal minors and define the
Euclidean Pluecker norm

\[
 \|\wedge^nM_{n,m}\|_2
 =\left(\sum_{|J|=n}|P_J|^2\right)^{1/2}.
\]

## 2. Infinite-column Cauchy identity

For a spectral subset \(I=\{\nu_1,\ldots,\nu_n\}\), the first
Vandermonde factor is

\[
 V_I=\det(x_{\nu_a}^{,i})_{0\le i<n,,1\le a\le n}.
\]

The square sum of the second, column-exponent Vandermonde over *all*
\(J\subset\mathbb Z_{\ge0}\) is, by Cauchy--Binet,

\[
 \sum_{|J|=n}
 \left|\det(x_{\nu_a}^{,j})_{a,j\in J}\right|^2
 =\det\left(\frac1{1-x_{\nu_a}\overline{x_{\nu_b}}}\right)_{a,b}.
\]

The Cauchy determinant formula gives

\[
 \det\left(\frac1{1-x_a\overline{x_b}}\right)
 =\frac{|V_I|^2}{\prod_{a,b}(1-x_a\overline{x_b})}.
\]

Since \(|x_a|\le\rho<1\), its square root is at most

\[
 |V_I|(1-\rho^2)^{-n^2/2}
 =|V_I|\exp(O(n^2)).
\]

The same upper bound holds for every finite width \(m\).

## 3. The rectangular upper bound

Expanding every minor spectrally and applying the triangle inequality in
the Pluecker \(\ell^2\)-space yields

\[
 \|\wedge^nM_{n,m}\|_2
 \le \exp(O(n^2))
 \sum_{|I|=n}
 \left|\prod_{\nu\in I}c_\nu\alpha_\nu^K\right||V_I|^2.
\]

The sum on the right is exactly the absolute Cauchy--Binet majorant used
in Note 436.  Therefore, uniformly for every finite \(m\ge n\), and even
for the infinite-column limit,

\[
 \boxed{
 \log\|\wedge^nM_{n,m}\|_2
 \le-\left(3+\frac\kappa2\right)n^2\log n+O(n^2)
 }
\]

when \(K=\kappa n+O(1)\).  The constant is independent of \(m\).

Thus adding a polynomial or infinite reserve of later moment columns is
archimedeanly free at the leading \(n^2\log n\) scale.  The later columns
are absorbed by the Hardy/Cauchy kernel rather than counted separately.

This statement is for the contractively normalized spectral metric.  If
the original rational sequence differs by a node dilation \(x\mapsto Rx\),
then a minor with column set \(J\) acquires

\[
 R^{\sum_{i=0}^{n-1}i+\sum_{j\in J}j}.
\]

Over all columns below \(m\), reversing that normalization can cost

\[
 n(m-n)\log R+O(n^2).
\]

Hence width \(m=n+O(n)\) preserves the leading theorem even in the raw
Euler-restored metric, while \(m=n+O(n^2)\) can incur \(O(n^3)\) unless
the contractive scaling is part of the same source-saturated adelic
metric and its finite-place comparison index is charged.  The maximum
moment weight is \(O(K+m)\), giving the same linear-versus-quadratic
degree distinction.

## 4. Arithmetic qualification

The vector \((P_J)_J\) is one rational Pluecker vector.  Its standard
p-adic sup norm is governed by its worst-denominator coordinate, not by
the best minor.  A prime-dependent minor can be used only if an integral
image, quotient, Fitting ideal, or slope construction proves that the
corresponding local saturated lattice is the correct realization of the
same global determinant line, including all comparison indices.

Consequently the analytic theorem removes the width objection but not the
adelic gluing objection.  The next required statement is an integral
rectangular evaluation map whose primitive Fitting determinant is
controlled by a low-loss minor at every prime without reintroducing the
discarded Bernoulli denominators in the source or archimedean metric.
