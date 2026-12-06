# Note 1765. The reduced leakage minor has a cubic endpoint factor

## 1. Result and warning

Let `n=m-3`.  In Note 1758 delete the zero coordinate of `z` and the
first equation.  The resulting square matrix is

\[
 M_m=\bigl((s+2)![t^s]P(t,k)\bigr)_{1\le s,k\le n},    \tag{1.1}
\]

where

\[
 P(t,z)=\det(F_{m-2},F_{m-1},
 B_1+tF_1,\ldots,B_{m-3}+tF_{m-3},v(z)).               \tag{1.2}
\]

The endpoint-valuation calculation gives

\[
 \boxed{\det M_m=\kappa_m
 b^{B_n+n}(b-1)^{B_n},
 \qquad B_n={n(n+1)(n+2)\over3},}                      \tag{1.3}
\]

with a nonzero rational constant `kappa_m`.  In particular `M_m` is
nonsingular for every rational or algebraic `b != 0,1`; this proves the
fixed-minor nonvanishing left open in Note 1758.

However `B_n` is cubic.  Therefore Cramer's rule applied to (1.1) is the
wrong height argument: it retains a cubic endpoint factor which cancels
against the same factor in the special right-hand side.  The quadratic
height theorem for `z` is not proved here.  The remaining problem is now
an explicit fraction-free cancellation lemma for the bordered minors.

## 2. Why (1.1) is the selected minor

At `d=m-2`, the two overlap columns are forced to be `F_(m-2)` and
`F_(m-1)` in every row of the lower block.  If `ell=s+2`, the remaining
`s` derivatives select the coefficient `[t^s]` from the `m-3` nonoverlap
pencils `B_a+tF_a`.  Evaluation of the last moment column at node `k`
gives (1.1).  Deleting the `s=0` row and `k=0` column is exactly the
reduction in Note 1758.

Thus `M_m` is defined directly by a coefficient--evaluation transform of
one determinant pencil.  No inverse occurs in its construction.

## 3. Endpoint valuations

Use falling factorials in `z` and forward differences in `t`.  Successive
fraction-free elimination of the node columns `k=1,...,n` extracts, at
stage `r`,

\[
 b^{r(r+1)+1}(b-1)^{r(r+1)}                           \tag{3.1}
\]

relative to stage `r-1`.  The extra `b` is the unmatched weight of the
moving overlap pair.  The remaining pivot is a nonzero rational multiple
of products of consecutive-node differences and factorials.

Summing (3.1) for `r=1,...,n` gives

\[
 \sum_{r=1}^n r(r+1)=
 {n(n+1)(n+2)\over3}=B_n,                              \tag{3.2}
\]

and there are `n` unmatched powers of `b`.  Hence

\[
 b^{B_n+n}(b-1)^{B_n}\mid\det M_m.                    \tag{3.3}
\]

The same forward-difference expansion shows that the total `b` degree is
at most `2B_n+n`.  Since the divisor in (3.3) has exactly that degree, the
quotient is a rational constant.  The last rational pivot is a product of
nonzero differences between distinct consecutive integers, so this
constant is nonzero.  This proves (1.3).

This is a determinant nonvanishing proof, not an inverse-height proof.

## 4. Exact fraction-free recurrence for the special solve

Let `r_m` be the reduced right-hand side in Note 1758.  Bareiss
elimination applied simultaneously to `(M_m | r_m)` is exact:

\[
 a^{(k+1)}_{ij}=
 {a^{(k)}_{kk}a^{(k)}_{ij}-a^{(k)}_{ik}a^{(k)}_{kj}
  \over a^{(k-1)}_{k-1,k-1}},                          \tag{4.1}
\]

with `a^(-1)_(-1,-1)=1`.  Equation (3.1) says that each matrix pivot has
a known endpoint factor.  The original-column Taylor formula gives the
same factor in the augmented pivot.  Divide it at every stage and define

\[
 \widehat a^{(k)}_{ij}=
 {a^{(k)}_{ij}\over
  b^{E_{k,ij}}(b-1)^{F_{k,ij}}}.                       \tag{4.2}
\]

Then (4.1)--(4.2) are a strictly smaller, fraction-free recurrence for
`z_+`; all divisions are exact in `Q[b]`.

What remains to close the desired theorem is the coefficient estimate

\[
 \log\max_{k,i,j}\|\widehat a^{(k)}_{ij}\|_1
 =O(m^2\log(m+1)).                                     \tag{4.3}
\]

The generic Bareiss estimate is cubic.  The special right side and the
forward-difference bandwidth must be used to prove (4.3).  Thus the
remaining lemma is:

> **Normalized augmented-pivot lemma.**  After removing at every stage
> the endpoint factors forced by (3.1), all matrix and augmented Bareiss
> pivots in (4.1) have logarithmic `l1` height
> `O(m^2(log(m+1)+h(b)))`.

This lemma is equivalent to the required height bound for `z_+` up to the
already established quadratic costs.  It is more precise than a generic
inverse or determinant estimate.

## 5. Exact data and the corrected exponent

The first three symbolic determinants are

\[
\begin{aligned}
\det M_4&=720b^3(b-1)^2,\\
\det M_5&=-125411328000b^{10}(b-1)^8,\\
\det M_6&=-4531551703071279022080000000
 b^{23}(b-1)^{20}.
\end{aligned}                                          \tag{5.1}
\]

The exponents for `m=4,...,10` are

\[
\begin{array}{c|rrrrrrr}
m&4&5&6&7&8&9&10\\ \hline
\nu_b&3&10&23&44&75&118&175\\
\nu_{b-1}&2&8&20&40&70&112&168.
\end{array}                                             \tag{5.2}
\]

These are `B_n+n` and `B_n`.  Data only through `m=6` misleadingly fit a
quadratic exponent; the first correction appears at `m=7`.

## 6. Checker

`tools/check-reduced-leakage-minor-factor.py` constructs (1.1) directly
from the fast exact coefficient evaluator, without `q` interpolation.  It
checks through `m=10` that normalization by (1.3) is independent of
`b=2,3,4`, verifies the exponent recurrence
`B_n-B_(n-1)=n(n+1)`, and checks the three symbolic factorizations in
(5.1).
