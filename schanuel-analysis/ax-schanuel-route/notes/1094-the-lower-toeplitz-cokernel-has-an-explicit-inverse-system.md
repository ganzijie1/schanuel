# The lower Toeplitz cokernel has an explicit inverse system

Status: an all-page algebraic description of the dual of the lower-row
cokernel is proved.  The generators are explicit principal parts of the
inverse chart symbol, equivalently explicit adjugate/cofactor series built
from the `coefficient` formula.  They turn wall independence into one
concrete evaluation minor and isolate its correction term as precisely the
old-row backflow in `WI`.  The note does not claim that this correction is
triangular for every `s`; doing so requires initial terms of the relevant
adjugate columns, information not contained in the Smith exponents alone.

## 1. Recovering the exact symbol from `coefficient`

For a chart type `c=(a,r,v)`, set

\[
 g_c(t,w)=t^r w^{a+r}(2+tw)^r(1+tw)^{-a}
                  (e^{tw^2}-1)^v.               \tag{1}
\]

Expanding the four factors gives

\[
 [t^jw^d]g_c=
 \sum_{\alpha,\beta,\ell}
 {r\choose\alpha}2^{r-\alpha}
 (-1)^\beta{a+\beta-1\choose\beta}
 {v!S(\ell,v)\over\ell!},                       \tag{2}
\]

where

\[
 j=r+\alpha+\beta+\ell,qquad
 d=a+r+\alpha+\beta+2\ell,                     \tag{3}
\]

with the usual convention for `a=0`.  This is exactly the implementation
of `coefficient(c,d,j)`.

Let `C_s` be the decreasing-`a` chart, of size

\[
 R=2(s+1)^2,
\]

and define its square power-series symbol

\[
 G_{d,c}(t)=[w^d]g_c(t,w),qquad0\le d<R,quad c\in C_s.           \tag{4}
\]

After the source transport of Note 1084, a lower-row entry is

\[
 \boxed{P_{(q,d),(u,c)}=[t^{q-u}]G_{d,c}(t)},
 \qquad0\le q,u<B.                              \tag{5}
\]

Thus `P` is not merely similar to a Toeplitz matrix: it is multiplication
by `G(t)` on

\[
 M_B=(k[t]/t^B)^R.                               \tag{6}
\]

## 2. The inverse-system generators

Write

\[
 H(t)=G(t)^{-1}\in\operatorname {Mat}_R(k((t))).                  \tag{7}
\]

The established maximum Smith exponent is `B`, so `t^B H(t)` has no
negative powers.  Let `pi_B` retain powers `0,...,B-1`.  For
`1<=i<=R` and `k>=0`, define

\[
 \boxed{X_{i,k}(t)=\pi_B\left(t^{B+k}H(t)e_i\right).}             \tag{8}
\]

Only `0<=k<B` can contribute.

### Inverse-system theorem

The vectors (8) span the complete right kernel of `P`.  Hence they are the
complete dual family of linear functionals on the lower-row cokernel

\[
 k^{BR}/\operatorname {row}P.                    \tag{9}
\]

### Proof

Split

\[
 t^{B+k}H(t)e_i=X_{i,k}(t)+t^B Z_{i,k}(t).       \tag{10}
\]

Multiplication by `G` gives

\[
 G X_{i,k}=t^{B+k}e_i-t^B GZ_{i,k},              \tag{11}
\]

which vanishes modulo `t^B`; therefore `PX_(i,k)=0`.

Conversely, if a polynomial vector `X`, of degree below `B`, satisfies
`PX=0`, then

\[
 GX=t^B Z
\]

for a power-series vector `Z`.  Thus

\[
 X=\pi_B(t^BHZ),                                 \tag{12}
\]

and expanding `Z=sum_(i,k)z_(i,k)t^k e_i` expresses `X` as a linear
combination of (8).  This proves the theorem.

Smith normal form now gives, without another rank computation,

\[
 \dim\ker P=\sum_i e_i=F_s
 ={s(s+1)(3s^2+8s+7)\over3}.                    \tag{13}
\]

## 3. A formula using only cofactors

Put

\[
 \det G(t)=t^{F_s}\delta(t),\qquad\delta(0)\ne0.                  \tag{14}
\]

Then (8) becomes

\[
 \boxed{
 X_{i,k}=\pi_B\left(
 t^{B+k-F_s}\delta(t)^{-1}
 \operatorname {adj}(G(t))e_i\right).}           \tag{15}
\]

Every coefficient in (15) is a rational expression obtained recursively
from (2).  Formula (15) is consequently an explicit all-`s` dual
functional, not an existence assertion from a numerical nullspace.

The transpose construction

\[
 \pi_B(t^{B+k}G(t)^{-T}e_i)                      \tag{16}
\]

gives the corresponding left-cokernel inverse system, with the standard
reversal of finite Toeplitz coefficient order.

## 4. Exact evaluation on wall rows

For a boundary row `(q,d)`, `q>=B`, define

\[
 \Lambda_{i,k}(q,d)
 =[t^q]e_d^TG(t)X_{i,k}(t).                      \tag{17}
\]

By (11),

\[
 \boxed{
 \Lambda_{i,k}(B+j,d)
 =\mathbf1_{j=k}\mathbf1_{d=i}
 -[t^j]e_d^TG(t)Z_{i,k}(t).}                    \tag{18}
\]

The first term is the desired unit wall pivot.  The second term is the
only possible backflow correction.  It comes from the part of
`t^(B+k)H e_i` lying beyond the finite source window.

For wall rows `b_1,...,b_m`, the following are equivalent:

1. their classes are independent modulo `row(P)`;
2. some `m` inverse-system probes give an invertible matrix
   `(Lambda_(i,k)(b_j))`;
3. the full evaluation matrix in (17) has row rank `m`.

This is just the perfect pairing between the row quotient and `ker P`, but
(15) and (18) make both sides explicit.  In particular, the wall-injection
problem `WI` is now the assertion that the correction term in (18) is
strictly triangular in the `Q,P,rho` wall order of Note 1089.

## 5. What the Smith profile cannot prove

The exponents and determinant do not determine the coordinate leading
terms in (15).  Already for `B=2`, compare

\[
 G_1=\begin{pmatrix}1&0\\0&t^2\end{pmatrix},
 \qquad
 G_2=G_1\begin{pmatrix}1&1\\0&1\end{pmatrix}.   \tag{19}
\]

Both have Smith exponents `(0,2)` and determinant `t^2`.  Modulo `t^2`,
however,

\[
 \ker G_1=\langle(0,1),(0,t)\rangle,             \tag{20}
\]

whereas

\[
 \ker G_2=\langle(-1,1),(-t,t)\rangle.           \tag{21}
\]

Thus the coordinate pivot support changes under a unimodular right factor
which leaves all Smith data unchanged.  The total defect theorem and even
the largest-exponent theorem cannot by themselves prove wall separation.
One needs chart-specific initial coefficients of the adjugate columns in
(15).

## 6. The remaining initial-module lemma

The strongest useful next statement is:

> **Adjugate wall triangularity `AWT(s)`.**  Order the nonzero principal
> parts (15) by pole order and then by the `Q,P,rho` monomial order.  There
> is a subset of `F_s` independent principal parts whose wall evaluations
> have initial matrix equal to the Pascal/weighted-Pascal matrix of Note
> 1089.  Equivalently, every `Z_(i,k)` correction in (18) begins strictly
> after its selected wall pivot.

`AWT(s)` immediately proves that old lower rows cannot enter the selected
wall pivots, hence proves `WI`.  Unlike a rank statement, it specifies the
needed initial module of the lower rectangle.  Formula (15) reduces it to
cofactor leading terms of the explicit symbol (4).

## 7. Verification

Run

```text
python tools/check-lower-cokernel-dual.py 1 2 3
```

The checker independently rebuilds `P` from (2)--(5), verifies equality
with the transported actual lower rectangle, constructs its complete right
kernel, checks dimension `F_s`, and verifies that evaluation on this dual
kernel detects exactly the rank contributed by the actual old/current wall
rows.  These finite checks audit the orientation and pairing conventions;
the inverse-system theorem itself is the all-parameter argument
(10)--(12).
