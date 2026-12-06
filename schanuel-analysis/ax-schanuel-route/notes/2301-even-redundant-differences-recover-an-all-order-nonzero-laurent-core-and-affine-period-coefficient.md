# Even redundant differences recover an all-order nonzero Laurent core and affine period coefficient

The general endpoint-order result of Note 2300 becomes much stronger for
an even number of redundant differences.  It closes the all-order
nonvanishing of the rational cofactor in the two-sheet `e+pi` packet.

## 1. The even filter has a one-term factorization

For every integer `a` and `ell >= 1`,
\[
 \boxed{
 \sum_{j=0}^{2\ell}(-1)^j{2\ell\choose j}T_{a-j}(u)
 =2^\ell(u-1)^\ell T_{a-\ell}(u).}                    \tag{1}
\]
This follows immediately from the two Laurent modes in Note 2300, or by
induction from the Chebyshev recurrence.  In particular the exact endpoint
order `ell` does not leave a sum of several flags: after removing the zero,
one shifted Chebyshev flag remains.

## 2. The filtered rational core is again Laurent--Toeplitz

Use Note 2299's envelope
\[
 E(x)=(1-x)^h x^{C-1}
\]
and the rational real-place weight
\[
 I(x)^2\rho(x)=4x^2(1-x^4)^2.
\]
After `2 ell` column differences, the pure rational core is
\[
 K_{rk}=\int_0^1T_{r-k-\ell}(1/x)\,d\sigma_\ell(x),    \tag{2}
\]
where
\[
 d\sigma_\ell(x)=2^\ell(1/x-1)^\ell
 4x^2(1-x^4)^2E(x)^2\,dx                              \tag{3}
\]
is a positive measure.  The power `C` is chosen large enough that every
entry is a rational beta integral.

Put `1/x=cosh t` and `z=e^t`.  Replace each mass of (3) by half its mass at
`z` and half at `z^{-1}`.  This gives a positive measure `mu` on the
positive real axis and
\[
 T_d(1/x)=\frac{z^d+z^{-d}}2.
\]
After absorbing the positive factor `z^{-ell}` into the measure,
\[
 \boxed{K_{rk}=\int z^{r-k}\,d\nu_\ell(z)}             \tag{4}
\]
for a positive measure `nu_ell` with infinite support.

Andreief's identity now gives, for every consecutive block of order `m`,
\[
 (-1)^{\binom m2}\det(K_{rk})>0.                       \tag{5}
\]
Thus the filtered core is nonzero in every order, with a proved sign.  No
prime subsequence or numerical rank test is needed.

## 3. Isolating the period in one corner

There is an even simpler boundary choice than Note 2300's binomial label.
Take the raw row and column period labels
\[
 \alpha_r=[r=0],\qquad \beta_k=[k=0].                 \tag{6}
\]
The one-sided convolution uses raw columns `k,...,k+2ell`; hence the
filtered label is still
\[
 \sum_{j=0}^{2\ell}(-1)^j{2\ell\choose j}\beta_{k+j}
 =[k=0].                                               \tag{7}
\]
Consequently the filtered matrix has the exact form
\[
 M_n(S)=
 \begin{pmatrix}aS+c& *\\ *&K_{n-1}\end{pmatrix},
 \qquad S=e+\pi,\quad a=1,                             \tag{8}
\]
where its lower-right block is precisely a consecutive block from (2).
It follows that
\[
 \boxed{[S]\det M_n(S)=\det K_{n-1}\ne0}              \tag{9}
\]
with the sign supplied by (5).  The determinant is an honest nonconstant
affine rational polynomial in `e+pi` at every order.

This closes two earlier gaps simultaneously: the signed second sheet does
not lose rank, and the affine period coefficient cannot vanish at large
order.

## 4. What is and is not closed

Equation (9) proves nonvanishing of the **coefficient** of `e+pi`, not yet
nonvanishing or smallness of the evaluated linear form
\[
 A_n(e+\pi)+B_n.
\]
The remaining tasks are now quantitative:

* compute the primitive denominator/content of the rational beta moments
  in (2), including their prime blocks;
* prove an upper bound for the full bordered determinant at the actual real
  value, rather than only for its cofactor;
* decide whether the endpoint factor in (3) leaves a strict all-place
  surplus after evaluated-moment Smith normalization.

This is substantially narrower than the previous nonvanishing problem:
the core sign, infinite-order rank, period rank, and free convolution
lattice are all exact.

Checker: `tools/check-note2301-even-filter-laurent-core.py`.
