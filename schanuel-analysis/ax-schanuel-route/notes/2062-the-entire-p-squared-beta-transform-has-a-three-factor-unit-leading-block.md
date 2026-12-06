# Note 2062. The entire (p^2)-scale beta transform has a three-factor unit leading block

## 1. Result

Note 2061 treated the first (p) Pascal columns.  At scale (N=p^2),
all (n=48p^2) columns admit one uniform three-digit decomposition.  Write

\[
 a=Bp^2+Ap+a_0,qquad
 0\le B<48,quad0\le A,a_0<p,                         \tag{1.1}
\]

and

\[
 j=sp^2+up+r,qquad
 0\le s<59,quad0\le u,r<p.                          \tag{1.2}
\]

For every prime (p>118), the deepest beta layer satisfies

\[
 v_p(h'_{j,a})=-2
 \Longleftrightarrow
 u\ge p-A-1,qquad r\ge p-a_0-1.                     \tag{1.3}
\]

Put

\[
 u=p-A-1+K,quad r=p-a_0-1+k.
\]

Then

\[
 \boxed{
 p^2h'_{j,a}\equiv
 W_{s,B}(-1)^{A-K+a_0-k}
 {A\choose K}{a_0\choose k}\pmod p,}                \tag{1.4}
\]

where

\[
 W_{s,B}={ (B+4)!\over(s+8)_{B+5}}
 ={(s+7)!(B+4)!\over(s+B+12)!}
 =\mathrm B(s+8,B+5).                                \tag{1.5}
\]

Consequently, after terminal ordering, the complete deepest beta matrix
on macro rows (s=0,\ldots,47) is exactly

\[
 \boxed{W_{48}\otimes\mathcal P_p\otimes\mathcal P_p,} \tag{1.6}
\]

with

\[
 \mathcal P_p(x,A)=(-1)^x{A\choose x},qquad x\le A. \tag{1.7}
\]

All three factors are invertible modulo every (p>118).  Thus the beta
side exposes all (48p^2) column directions at the same minimal
valuation.  There is no remaining beta outer-rank obstruction.

This does not by itself prove that the mixed determinant is nonzero:
the beta map is rectangular before selecting macro rows, and its product
with the (P/D) moment rows can still have compound cancellation.  The
remaining finite-place problem is now entirely on the row side and in the
core/tail Schur complement.

## 2. The two terminal Pascal factors

Let

\[
 X=j+7p^2,qquad Y=4p^2+a.
\]

As before,

\[
 h'_{j,a}={1\over(X+Y+1){X+Y\choose X}}.             \tag{2.1}
\]

The last digit produces a carry or terminal zero exactly on the last
(a_0+1) values of (r); the middle digit does the same on the last
(A+1) values of (u).  Since (p>118), the highest digits
(s+7), (B+4), and the possible carry never cross (p).  Hence the
valuation has depth at most two, and depth two is exactly the terminal
rectangle (1.3).

The recursive unit-factorial formula separates the two low digits.  Their
unit is

\[
 (-1)^{A-K}{A\choose K}
 (-1)^{a_0-k}{a_0\choose k},                         \tag{2.2}
\]

while the highest digit gives (1.5).  In terminal coordinates

\[
 x=p-1-u=A-K,qquad y=p-1-r=a_0-k,
\]

the low part is precisely

\[
 \mathcal P_p(x,A)\mathcal P_p(y,a_0).               \tag{2.3}
\]

The matrix (mathcal P_p) is upper triangular with diagonal
((-1)^A), and therefore is a unit over (mathbf F_p).  This also
explains the Lucas zeros seen if the two terminal digits are flattened
into one interval: they are zeros inside a tensor-Pascal matrix, not a
rank loss.

## 3. The fixed (48\times48) factor is a beta Gram determinant

For (0\le s,B<48),

\[
 W_{s,B}=\int_0^1t^{s+7}(1-t)^{B+4}\,dt.             \tag{3.1}
\]

Expanding ((1-t)^B) is a triangular column transformation with diagonal
((-1)^B).  It transforms (W_{48}) into the Hankel Gram matrix

\[
 H_{s,k}=\int_0^1t^{s+k+7}(1-t)^4\,dt.               \tag{3.2}
\]

For every nonzero vector (c),

\[
 \sum_{s,k}c_sc_kH_{s,k}
 =\int_0^1\left(\sum_sc_st^s\right)^2t^7(1-t)^4dt>0. \tag{3.3}
\]

Thus (H), and hence (W_{48}), is nonsingular.  More precisely, the
Selberg/Gram product for size (m) is

\[
 \det H_m={1\over m!}\prod_{q=0}^{m-1}
 { (q+7)!(q+4)!(q+1)!\over(m+q+11)!}.                \tag{3.4}
\]

For (m=48), every factorial in (3.4) has argument at most (106).
Therefore (det W_{48}) is a (p)-adic unit for every (p>106), and
the safer carry hypothesis (p>118) proves all of (1.6) without a fixed
exceptional prime.

## 4. Adjacent beta channel and the carry corner

For the adjacent (b=7p^2+1) channel,

\[
 h'^{(1)}_{j,a}=h'^{(0)}_{j+1,a}.                    \tag{4.1}
\]

On the three-digit grid this is a one-step row shift.  It is not another
literal copy of (1.6): the corner ((u,r)=(p-1,p-1)) carries into the next
macro block.  There are 59 macro blocks for only 48 outer columns, so the
carry has room, and each fixed-window beta matrix remains invertible, but
the corner row must be retained in any joint (P/D) formula.  Ignoring it
would give a false pure-Kronecker statement for the second channel.

## 5. New exact boundary

The column-side progression is now complete:

\[
 \text{all }48p^2\text{ Pascal columns}
 \xrightarrow{\ p^2h'\bmod p\ }
 W_{48}\otimes\mathcal P_p\otimes\mathcal P_p,
\]

an isomorphism.  What remains is:

1. a row-side two-digit theorem for the monomialized (P/D) moments on
   these selected Taylor positions;
2. proof that the full rectangular Cauchy--Binet compound does not cancel;
3. valuation separation or direct nonvanishing for the tail Schur
   complement;
4. the negative real-energy and paired-content estimates.

The next calculation should therefore be performed on the row moment
matrix after applying the inverse of the three factors in (1.6), not by
introducing further beta windows.
