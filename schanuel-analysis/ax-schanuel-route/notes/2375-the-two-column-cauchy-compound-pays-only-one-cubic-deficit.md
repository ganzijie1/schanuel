# The two-column Cauchy compound pays only one cubic deficit

Leaving two flattening columns uncontracted does not double the
archimedean cubic cost.  Every complementary coordinate is one
`(M-2) by (M-2)` Cauchy minor.

Let
\[
 C_{mn}={1\over2^m3^n-1},\qquad1\leq m,n\leq M.   \tag{1}
\]
For subsets `I,J` of equal size, the Cauchy double alternant gives
\[
 |\det C_{I,J}|=
 {\displaystyle
  \prod_{i<i'\in I}(2^{i'}-2^i)
  \prod_{j<j'\in J}(3^{j'}-3^j)
  \over\displaystyle
  \prod_{i\in I,j\in J}(2^i3^j-1)}.               \tag{2}
\]

Take `|I|=|J|=M-2`.  Uniformly over the two omitted rows and columns,
\[
 \sum_{i\in I,j\in J}\log(2^i3^j-1)
 ={\log6\over2}M^3+O(M^2),                       \tag{3}
\]
while
\[
 \sum_{i<i'\in I}\log(2^{i'}-2^i)
 +\sum_{j<j'\in J}\log(3^{j'}-3^j)
 ={\log6\over3}M^3+O(M^2).                       \tag{4}
\]
Deleting two indices changes each full-grid sum by only `O(M^2)`.
Consequently
\[
 \boxed{-\log|\det C_{I,J}|
 ={\log6\over6}M^3+O(M^2)}                       \tag{5}
\]
uniformly over the entire complementary two-column compound.

## 1. Ferrers combinations do not change the cubic term

There are only
\[
 {M\choose2}^2
\]
coordinates in the compound.  The unit Ferrers transitions of Note 2372
and the diagonal Legendre comparison of Note 2373 have total logarithmic
height `O(M^2)`.  Summing all compound coordinates adds only
`O(log M)` at the raw coordinate level (or `O(M log M)` under the full
filtered bookkeeping).  Therefore every two-column Hermite--Ferrers
combination has the same upper smallness rate
\[
 \exp\left(-{\log6\over6}M^3+O(M^2+M\log M)\right). \tag{6}
\]
Nonvanishing and the sorted sign of each reciprocal-factorial Ferrers
coordinate are supplied by Note 1106.

## 2. Updated arithmetic target

The arithmetic content retained by the same compound is `d_(M-1)d_M`
(Note 2371).  Since the analytic side pays only one deficit, the needed
asymptotic statement is
\[
 \boxed{
 \liminf_{M\to\infty}{\log(d_{M-1}d_M)\over M^3}
 >{\log6\over6}.}                                  \tag{7}
\]
This is much weaker than the conservative double-deficit target in Note
2371.  Exact values through `M=20` lie near `.77`, leaving a large observed
margin over `.298626...`.

Thus the analytic and chain-comparison sides of the two-column machine now
have the correct cubic ledger.  The remaining quantitative gap is purely
arithmetic: prove (7), or the sufficient simple-resonance bound 2370(8).

Checker: `tools/check-note2375-two-column-cauchy-compound.py`.
