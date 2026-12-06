# The curve-distance target must be sublinear or slope-sharp

## 1. Correction to the rank-three approximation ledger

In note 296, write \(h_r=h(x(r))\).  The finite-map height estimate and
Gaussian rational approximation give

\[
h_r\le A\log H+B,
\qquad
\log\operatorname{dist}(\log x(r),\overline{\mathbb Q}a)
\le-2\log H+O(1).
\]

Suppose one had only

\[
\log\operatorname{dist}(\log x,L)\ge-C h(x)+o(h(x)).
\]

Along the approximants this gives

\[
\log\operatorname{dist}\ge-CA\log H+o(\log H).
\]

This contradicts the analytic upper bound only when \(CA<2\).  With an
unspecified constant \(C\), there is no contradiction.  Therefore the
earlier statement that an arbitrary linear-height lower bound would suffice
was incorrect.

Two genuinely sufficient alternatives are:

1. a sublinear estimate
   \[
   \log\operatorname{dist}(\log x,L)\ge-O(h(x)^{1-\delta})
   \]
   for some \(\delta>0\);
2. a linear estimate with an explicit slope strictly smaller than the
   approximation slope after the finite-map height comparison.

This correction strengthens rather than weakens the diagnosed barrier.
Gaudron gives a height power \(3/2\), while the required universal
improvement must cross all the way below power \(1\), unless its leading
linear constant is sharp enough.

## 2. Allowing the algebraic degree to grow

One may try to approximate the parameter \(\theta=t(y)\) by algebraic
numbers of degree \(d\), hoping that the approximation exponent grows with
\(d\).  Let \(D\) be the degree of the number field containing the lifted
point; then \(D=O_C(d)\).

Gaudron's explicit theorem has, for \(n=3\), \(t=s=2\), the parameters

\[
\mathfrak a
=\left[
\frac{D}{\log\mathfrak e}
\log\left(e+\frac{D}{\log\mathfrak e}+\log a\right)
\right]+1
\]

and the lower-bound cost

\[
\mathfrak a^{1/2}
(\log b+\mathfrak a\log\mathfrak e+D\log\log\mathfrak e)
\prod_{i=1}^3
\left(1+\frac{D\log a_i}{\log\mathfrak e}\right)^{1/2}.
\]

Here \(\log a_i\asymp h\), coefficient heights are fixed, and the
archimedean constraint forces \(\mathfrak e=O(Dh)\).  Taking
\(\mathfrak e\asymp Dh\), which is the favorable endpoint, gives

\[
\mathfrak a\asymp D
\]

and hence a lower bound whose main scale is

\[
\log\max_i|\Lambda_i|
\ge
-\,C\,D^3\frac{h^{3/2}}{\sqrt{\log(Dh)}}
\]

up to fixed powers and logarithmic factors.

This agrees with Gaudron's stated degree dependence
\(D^{1+\varepsilon+(n+1)/s}=D^{3+\varepsilon}\).

## 3. Degree growth cannot repair the exponent

Even grant the optimistic approximation scale

\[
-\log|\theta-r|\gg d\,h(r),
\]

which is linear in the allowed algebraic degree.  After lifting to \(C\),
the analytic smallness is at best of scale \(D h\).  The available lower
bound permits smallness at scale

\[
D^{3+o(1)}h^{3/2}.
\]

For every \(D,h\ge1\),

\[
Dh\ll D^3h^{3/2}.
\]

Thus slowly increasing the approximation degree worsens rather than closes
the quantitative ledger.  To beat Gaudron by approximation alone would
require superlinear-in-height approximation far beyond the universal
degree-\(d\) Dirichlet scale, with enough uniformity for an arbitrary
counterexample parameter \(\theta\).  No such mechanism is available.

## 4. Revised main target

**TARGET (sublinear fixed-curve logarithmic distance).**  For bounded-degree
algebraic points \(x\) on the fixed counterexample curve and the fixed
non-rational algebraic line \(L=\overline{\mathbb Q}a\), prove a lower
bound with height power strictly below one, or compute a linear leading
constant beating the exact approximation/height slope.

**BARRIER.**  Restricting to a curve, improving generic Baker constants, or
allowing approximation degree to grow does not yield this estimate.
The missing gain must cancel a positive proportion of the moving-base
height itself.  In determinant language, this is exactly the
sublinear-base-cost requirement isolated in notes 297--299.

This corrected target also clarifies the role of conjugate matching.  If
smallness were available at every embedding, the product formula could
cancel the full linear base-height cost.  Without that orbit propagation,
one selected complex sheet cannot produce a sublinear global determinant
cost.

