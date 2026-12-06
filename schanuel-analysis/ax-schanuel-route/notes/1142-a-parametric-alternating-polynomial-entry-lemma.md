# A parametric alternating-polynomial entry lemma

The finite-difference cancellations in Notes 1140--1141 come from a direct
property of the original factorial--Stirling coefficient, and the property
survives the corrected-WI source normalization.

## 1. Eliminate the inner Hermite index

Write a source kind as `kappa=(A,r,v)`, and put

\[
 \eta_A(\beta)=[z^\beta](1+z)^{-A}.
\]

Thus, for `A>=1`,

\[
 \eta_A(\beta)=(-1)^\beta {A+\beta-1\choose A-1}
 \quad(\beta\ge0),                                      \tag{1}
\]

whereas `eta_0(beta)` is the Kronecker delta at zero.  The original endpoint
coefficient is

\[
 c_{A,r,v}(d,k)=
 \sum_{\alpha=0}^r\sum_{\ell\ge v}
 {r\choose\alpha}2^{r-\alpha}\eta_A(\beta)
 {v!S(\ell,v)\over\ell!},                              \tag{2}
\]

with

\[
 \beta=k-r-\alpha-\ell,
 \qquad d=A+r+\alpha+\beta+2\ell.
\]

Substitution in the second equation gives the important cancellation

\[
 \boxed{\ell=d-A-k}.                                    \tag{3}
\]

Therefore (2) is the one-sum formula

\[
 \boxed{
 c_{A,r,v}(d,k)=
 {v!S(\ell,v)\over\ell!}
 \sum_{\alpha=0}^r {r\choose\alpha}2^{r-\alpha}
 \eta_A(k-r-\alpha-\ell),
 \quad \ell=d-A-k.}                                    \tag{4}
\]

The usual convention makes the right side zero when `ell<v` or `ell<0`.

## 2. Alternating-polynomial lemma

Take consecutive diagonal rows

\[
 (q_j,d_j)=(q_0+j,d_0+j),\qquad 0\le j\le m,
\]

and fix a source-chain position `x`.  In (4), set `k_j=q_j-x`.  Then

\[
 \ell_x=d_j-A-k_j=d_0-q_0+x-A                         \tag{5}
\]

is independent of `j`, while

\[
 \beta_{x,\alpha}(j)=\beta_{x,\alpha}(0)+j.             \tag{6}
\]

Assume the packet lies in the stable diagonal chamber: every beta which can
contribute is nonnegative at `j=0`, and all required Taylor degrees remain
nonnegative.  Combining (1), (4), and (6) shows that

\[
 \boxed{(-1)^j c_{A,r,v}(d_j,q_j-x)
        \text{ is a polynomial in }j\text{ of degree at most }A-1.} \tag{7}
\]

This identifies the source parameter controlling the degree.  In the full
source label `(u,A,r,v)`, it is the chart exponent `A`, not the radial index
`r` or Hermite depth `v`.  The latter two change the scalar and translate the
negative-binomial arguments, but do not increase the degree.

The restriction `A>=1` is essential.  For `A=0`, `eta_0` is a point mass,
not a polynomial sequence; these columns must be handled as border anchors.

## 3. Corrected-WI normalization preserves the degree

Let

\[
 m(u,h)=[t^h]\left({e^t-1\over t}\right)^u
       ={u!S(u+h,u)\over(u+h)!},                        \tag{8}
\]

and let `Q_L` be the finite source-change matrix

\[
 (Q_L)_{u+h,u}=m(u,h),\qquad0\le h\le L.                \tag{9}
\]

Before source normalization, a level-`L` page entry is

\[
 P_L(j,u)=\sum_{h=0}^L m(u,h)
 c_{A,r,v}(d_j,q_j-u-h).                                \tag{10}
\]

After normalization at output source `u_0`, it is

\[
 \widehat P_L(j,u_0)=
 \sum_{u=0}^{B-1}P_L(j,u)(Q_L^{-1})_{u,u_0}.            \tag{11}
\]

Every coefficient in (10)--(11) is independent of `j`.  Hence (7) is stable
under both sums:

\[
 \boxed{(-1)^j\widehat P_L(j,u_0)
        \text{ has degree at most }A-1.}                \tag{12}
\]

The adjacent corrected-WI increment

\[
 \widehat\Delta_L=\widehat P_{L+1}-\widehat P_L         \tag{13}
\]

has the same bound.  Thus the finite source wall and the inverse Stirling
normalization do not destroy the confluent-jet structure.

## 4. Exact binomial finite difference

If `m>=A`, the `m`-th difference of the polynomial in (12) is zero.  Undoing
the alternating gauge cancels all difference signs and gives the positive
binomial identity

\[
 \boxed{
 \sum_{j=0}^m {m\choose j}
 \widehat\Delta_L(q_0+j,d_0+j;u_0,A,r,v)=0,
 \qquad m\ge A.}                                       \tag{14}
\]

The same identity holds for a single normalized page.  Formula (14) is the
parameterized entry lemma sought by the bordered recurrence.

## 5. Consequence for a bordered branch

Let `H` be a square branch minor whose `m+1` rows are the consecutive
diagonal packet above.  If every source column of `H` has chart exponent

\[
 1\le A\le m,                                           \tag{15}
\]

then (14) supplies the same nonzero left-null vector

\[
 \left({m\choose0},{m\choose1},\ldots,{m\choose m}\right)
\]

for every column.  Consequently

\[
 \boxed{\det H=0.}                                      \tag{16}
\]

This proves the coefficient-theoretic half of the proposed generalized
continuant mechanism.  A border expansion

\[
 D=\lambda\det H+\mu\det G                             \tag{17}
\]

automatically drops its `H` branch whenever (15) holds.

For the audited packets:

- `(s,n)=(4,3)` and `(5,3)` have `m=2` and killed-branch exponents
  `{2,1,1}`;
- `(s,n)=(5,4)` has `m=1` and killed-branch exponents `{1,1}`.

Thus (15) explains every exact branch cancellation currently observed.

## 6. What remains for the all-page theorem

The analytic coefficient statement is now general.  The remaining gap is
combinatorial: prove that every central DM packet admits a two-attachment
border ordering and that each branch selected for deletion consists of
consecutive diagonal rows with `max A<=m`.  This inequality is visible in the
current source-pivot recursion: the outer high-`A` and `A=0` columns become
border anchors, while the interior confluent branch contains only the low-`A`
columns.  It has been verified through `s=5`, but the uniform DM ordering and
inequality have not yet been proved for all pages.

## Reproduction

```text
python tools/check-parametric-diagonal-entry-lemma.py
```

The checker first verifies (4) against the original double sum, then checks
108 exact rational normalized-page and adjacent-jump packets for `1<=A<=4`.
