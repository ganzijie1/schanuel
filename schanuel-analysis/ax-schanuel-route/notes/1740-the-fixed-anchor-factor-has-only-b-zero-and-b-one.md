# Note 1740. The fixed-anchor factor has only `b=0` and `b=1`

## 1. Exact factor theorem

Let `Phi_m(q,b)` and `Delta_m(q)` be as in Notes 1738--1739.  Then

\[
 \boxed{
 \Phi_m(q,b)=c_m
 b^{m(m-1)(2m-1)/6}
 (b-1)^{m(m^2-1)/3}\Delta_m(q),
 \qquad c_m\in\mathbf Q^*.}                             \tag{1.1}
\]

Consequently `Phi_m(q,b)` is nonzero for every irrational real `q` and
every real `b != 0,1`.  This closes the fixed-anchor specialization gap in
the clean `T=r-1` coefficient-rank theorem.  It does not prove the inverse
height estimate.

The proof combines a `b`-degree upper bound, a direct `b=0` filtration, and
an interpolation-error filtration at `b=1`.

## 2. Global `b`-degree bound

Use the expansion (2.3) of Note 1739.  In `[u^k]A`, a term indexed by
`K subset {1,...,m-1}`, `|K|=k`, and a `k`-set
`H subset {0,...,m}` has `b` exponent

\[
 d(K,H)=\sum_{a\notin K}a+\sum_{h\in H}h.               \tag{2.1}
\]

It is at most

\[
 d_k={m(m-1)\over2}+k(m-k),                              \tag{2.2}
\]

obtained by choosing the largest `k` high indices and leaving the largest
`m-1-k` bottom indices outside `K`.  Therefore

\[
 \deg_b\Phi_m\le\sum_{k=0}^{m-1}d_k
 ={m(m-1)(4m+1)\over6}.                                 \tag{2.3}
\]

## 3. The valuation at `b=0`

The smallest exponent in (2.1) is

\[
 v_k={k(k-1)+(m-k-1)(m-k)\over2}:                       \tag{3.1}
\]

choose the smallest `k` high indices and leave the smallest `m-1-k`
bottom indices outside `K`.  Thus every coefficient in the `k`-th
`u`-coefficient row is divisible by `b^v_k`.  Taking the determinant gives

\[
 \nu_b(\Phi_m)\ge\sum_{k=0}^{m-1}v_k
 ={m(m-1)(2m-1)\over6}.                                 \tag{3.2}
\]

## 4. Interpolation error at `b=1`

Put `t=b-1` and use the falling-factorial row basis

\[
 f_r(z)=\binom zr,\qquad 0\le r<m.                       \tag{4.1}
\]

This basis change has nonzero rational determinant independent of `b,q`.
Work in the formal local ring `Q(q)[[t]]` and put

\[
 \widetilde R=b^qR,\qquad u'=ub^{-q}.                    \tag{4.2}
\]

Then `uR=u'\widetilde R`.  The high data of `\widetilde R` at `q+h` are
`b^{q+h}f_r(q+h)`.  Passing between the `u` and `u'` coefficient rows only
uses powers of the `t`-adic unit `b^q`, so it does not change the
determinant valuation.

Let `I_q` denote interpolation of degree at most `m` on
`q,q+1,...,q+m`, and put

\[
 D_{r,a}=b^af_r(a)-I_q(b^zf_r(z))(a),\qquad1\le a<m.    \tag{4.3}
\]

The binomial theorem gives

\[
 b^zf_r(z)=\sum_{n\ge0}t^n\binom zn f_r(z).              \tag{4.4}
\]

The polynomial in the `n`-th summand has degree `n+r`.  Interpolation is
exact while `n+r<=m`.  For `n=m-r+1+s`, its interpolation error is divisible
by the nodal polynomial

\[
 P_q(a)=\prod_{h=0}^m(a-q-h),
\]

and the quotient has degree at most `s` in `a`.  Hence

\[
 D_{r,a}=P_q(a)t^{m-r+1}
          \sum_{s\ge0}t^sQ_{r,s}(a),\qquad
 \deg_aQ_{r,s}\le s.                                   \tag{4.5}
\]

This is a formal-power-series identity over `Q(q)`, which is sufficient for
the local valuation.  The original determinant remains polynomial in
`b,q`.

## 5. Determinantal error lemma

Every `j` by `j` minor of the rectangular matrix `D=(D_{r,a})` is divisible
by

\[
 t^{j(j+1)}.                                             \tag{5.1}
\]

Indeed, after removing the column factors `P_q(a)`, chosen rows contribute
weights `m-r+1`.  The `j` smallest possible distinct row weights are
`2,3,...,j+1`, with sum `j(j+3)/2`.

There is an additional `binomial(j,2)` contribution.  In a coefficient of
total extra order `s_1+...+s_j`, the determinant has rows which are
evaluations of polynomials of degrees at most `s_1,...,s_j`.  Such rows can
be independent only if, after sorting, their degree bounds dominate
`0,1,...,j-1`.  Hence their sum is at least `binomial(j,2)`.  Adding the two
contributions proves (5.1).

Now write each fixed Schur column as

\[
 b^av(a)-u'\widetilde R_b(a)
 =D_a+(1-u')\widetilde R_b(a).                           \tag{5.2}
\]

In the coefficient of `(1-u')^(m-1-j)`, exactly `j` columns are selected
from `D`.  Laplace expansion and (5.1) show that its entire `z`-coefficient
row is divisible by `t^(j(j+1))`.  Changing from powers of `1-u'` to powers
of `u'` is a constant unimodular triangular transformation; returning to
`u` uses only `t`-adic units.  Thus

\[
 \nu_{b-1}(\Phi_m)\ge
 \sum_{j=0}^{m-1}j(j+1)
 ={m(m^2-1)\over3}.                                     \tag{5.3}
\]

## 6. Degree saturation

The two forced exponents sum to

\[
 {m(m-1)(2m-1)\over6}+{m(m^2-1)\over3}
 ={m(m-1)(4m+1)\over6},                                 \tag{6.1}
\]

which is exactly the upper bound (2.3).  Note 1739 proves `Phi_m` is not
zero, while Notes 1738--1739 give
`Phi_m=C_m(b)Delta_m(q)` with `C_m(b) != 0`.  Equations (2.3), (3.2), and
(5.3) leave no degree for another `b` factor.  Therefore `C_m(b)` is the
nonzero rational constant times the two displayed powers in (1.1).

This also repairs the specialization caveat left in Note 1739: no extra
positive or complex fixed-anchor roots exist.

## 7. Exact checker

`tools/check-fixed-anchor-b-factor.py` audits the exponent identities, the
extreme subset bounds, the interpolation-error minor valuations, and the
exact factorization in small symbolic packets.  The all-`m` proof is the
degree-and-valuation argument above.
