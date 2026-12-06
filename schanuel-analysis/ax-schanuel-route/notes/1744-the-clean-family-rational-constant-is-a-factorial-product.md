# Note 1744. The clean-family rational constant is a factorial product

## 1. Closed formula

In the exact factorization of Note 1740,

\[
 \Phi_m(q,b)=c_m b^{m(m-1)(2m-1)/6}
 (b-1)^{m(m^2-1)/3}\Delta_m(q),
\]

the rational constant is

\[
 \boxed{
 c_m=(-1)^{\binom m2}
 {\displaystyle\prod_{j=1}^{m-2}(j!)^{3(m-j-1)}
  \over
  \displaystyle\prod_{h=2}^{m}(h!)^{h-1}}.}             \tag{1.1}
\]

Empty products are one.  This proves the complete product formula for
`Phi_m`, not only its zero set.

Equivalently, in Barnes--Vandermonde notation `V_s=prod_(j<s)j!`,

\[
 c_m=(-1)^{\binom m2}V_{m-1}
 \prod_{k=1}^{m-1}{V_k^2V_{m-k+1}V_{m-k-1}\over V_{m+1}}. \tag{1.2}
\]

## 2. The constant is the double leading coefficient

The collision polynomial `Delta_m(q)` is monic.  The polynomial
`b^A(b-1)^B` also has leading `b` coefficient one.  Therefore

\[
 c_m=[q^{N_m}b^{A_m+B_m}]\Phi_m(q,b).                   \tag{2.1}
\]

Write `A(z,u)=sum_(k=0)^(m-1) A_k(z)u^k`.  Note 1739 proves that the top
`q` coefficient of `A_k` has `z` degree at most `m-1-k`.  Hence the top
`q,b` coefficient matrix is anti-triangular, and `c_m` is the
anti-diagonal sign times the product of

\[
 \lambda_{m,k}=
 [q^{e_k}b^{d_k}z^{m-1-k}]A_k(z;q,b),                  \tag{2.2}
\]

where

\[
 e_k=k(2m+1-2k),
 \qquad d_k={m(m-1)\over2}+k(m-k).                      \tag{2.3}
\]

## 3. The unique extreme subsets

In the high-node expansion (2.3) of Note 1739, the exponent `d_k` is
attained uniquely by

\[
 K=\{1,...,k\},\qquad H=\{m-k+1,...,m\}.                \tag{3.1}
\]

Put

\[
 V_s=\prod_{j=1}^{s-1}j!,\qquad V_0=V_1=1.             \tag{3.2}
\]

The leading `q` coefficient of the cardinal minor for (3.1) is

\[
 (-1)^{k(m-k+1)}
 {V_k\over\prod_{h=m-k+1}^{m}h!}.                       \tag{3.3}
\]

Here is the exact alternant calculation.  Write

\[
 L_h(a;q)={P_h(a-q)\over P_h(h)},
 \qquad P_h(x)=\prod_{0\le l\le m, l\ne h}(x-l).
\]

In the Cauchy--Binet expansion, the maximal common-shift degree uses the
monomial exponents `m-k+1,...,m`.  Their evaluation determinant at
`a=1,...,k` has leading coefficient
`(-1)^(k(m-k+1))V_k`.  The corresponding coefficient determinant of the
`P_h` equals `(-1)^binom(k,2)V_k`: after reversing its rows, its entries are
monic polynomials of degrees `0,...,k-1` in `h`.

Finally,

\[
 \prod_{h=m-k+1}^{m}P_h(h)
 =(-1)^{\binom k2}
  \left(\prod_{h=m-k+1}^{m}h!\right)V_k.                \tag{3.4}
\]

Combining these three factors proves (3.3).

## 4. The remaining Vandermonde

The vector determinant has its high nodes first, then the fixed bottom
nodes `k+1,...,m-1`, and finally `z`.  Its coefficient of
`q^(k(m-k))z^(m-1-k)` is

\[
 (-1)^{k(m-k)}V_kV_{m-1-k}.                             \tag{4.1}
\]

Indeed, the high--bottom differences contribute `(-q)^(k(m-1-k))`, the
`z`--high differences contribute `(-q)^k`, and the internal high and
bottom Vandermondes are `V_k` and `V_(m-1-k)`.

Selecting `k` copies of `-uR` contributes `(-1)^k`.  Multiplying this sign,
(3.3), and (4.1) gives an even total sign:

\[
 k+k(m-k+1)+k(m-k)=2k(m-k+1).
\]

Therefore

\[
 \boxed{\lambda_{m,k}=
 {V_k^2V_{m-1-k}\over
  \prod_{h=m-k+1}^{m}h!}.}                              \tag{4.2}
\]

## 5. Multiplying the anti-diagonal

Reversing `m` columns has sign `(-1)^binom(m,2)`.  Thus

\[
 c_m=(-1)^{\binom m2}
 \prod_{k=0}^{m-1}
 {V_k^2V_{m-1-k}\over\prod_{h=m-k+1}^{m}h!}.            \tag{5.1}
\]

Now

\[
 \prod_{k=0}^{m-1}V_k^2V_{m-1-k}
 =\prod_{j=1}^{m-2}(j!)^{3(m-j-1)},
\]

while each `h!` occurs `h-1` times in the denominator of (5.1).  This is
exactly (1.1).

The first constants are

\[
 1, -{1\over2}, -{1\over72}, {1\over124416},
 {1\over14929920000},\ldots,
\]

agreeing with the independent packets of Note 1738.

## 6. Consequences and limitation

The moving-cofactor factor is now completely explicit for every `m`.
Together with Note 1737 this proves nonvanishing of both clean-family
factors for irrational real `q` and real `b != 0,1`.

Formula (1.1) also gives an exact denominator ledger for normalization.
It does not by itself bound the inverse of the full coefficient matrix:
the adjugate minors and cancellations still have to be controlled.

## 7. Exact checker

`tools/check-clean-constant-factorial-product.py` verifies the alternant
leading coefficients, the row factors (4.2), the product simplification,
and agreement with direct symbolic packets.  The proof for arbitrary `m`
is the determinant calculation above.
