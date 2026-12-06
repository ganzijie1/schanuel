# Note 1979. Two-layer defect pairing breaks exactly at `N=6`

## 1. Positive defect-layer magnitudes

On the actual quartic ray put

\[
 n=4N,\qquad K=66N,\qquad B=118N,
\]

and write

\[
 m=n-3=4N-3,\qquad D=B-n=114N,\qquad C=K-n+4=62N+4.
\]

Note 1978 gives the endpoint-normalized determinant as

\[
 \sum_{\lambda\subseteq m^4}(-1)^{|\lambda|}W_\lambda,
 \qquad
 W_\lambda=
 {(-m)_\lambda^2(D+4)_\lambda\over
  (D+3)_\lambda(C)_\lambda h_\lambda^2}>0.       \tag{1.1}
\]

Let

\[
 L_q=\sum_{|\lambda|=q}W_\lambda .              \tag{1.2}
\]

The proposed adjacent-layer proof would show

\[
 L_{2j}>L_{2j+1}                                  \tag{1.3}
\]

for every `j`.  This is true in the small cases through `N=5`, but it is
not an all-parameter statement.

## 2. The first layer gives the exact obstruction

There is only one partition of size one.  Therefore

\[
 {L_1\over L_0}
 ={m^2(D+4)\over(D+3)C}
 ={(4N-3)^2(114N+4)\over(114N+3)(62N+4)}.         \tag{2.1}
\]

After clearing the positive denominator, the difference from one has
numerator

\[
 4(456N^3-2435N^2+72N+6).                        \tag{2.2}
\]

It is negative for `1<=N<=5`.  On writing `N=j+6`, it becomes

\[
 1824j^3+23092j^2+80400j+45096,                  \tag{2.3}
\]

which is positive for every `j>=0`.  Hence

\[
 \boxed{L_0>L_1\ \text{for }N\le5,
 \qquad L_0<L_1\ \text{for every }N\ge6.}       \tag{2.4}
\]

At the first failure,

\[
 {L_1\over L_0}\bigg|_{N=6}
 ={303408\over258312}>1.                         \tag{2.5}
\]

Thus no proof based on all even layers dominating their following odd
layers can reach the full arithmetic range.

## 3. Even pointwise monotonicity under adding a box fails there

A stronger possible argument would require `W_(lambda+box)<W_lambda` for
every addable box.  Take

\[
 \lambda=(m,m,m,0),\qquad \lambda+\square=(m,m,m,1).
\]

The hook-content quotient is exact:

\[
 {W_{(m,m,m,1)}\over W_{(m,m,m,0)}}
 ={m^2(D+1)\over D(C-3)}
 ={(4N-3)^2(114N+1)\over114N(62N+1)}.             \tag{3.1}
\]

Its numerator after subtraction of one is

\[
 1824N^3-9788N^2+888N+9.                         \tag{3.2}
\]

This is again negative for `N<=5`, while substitution `N=j+6` gives

\[
 1824j^3+23044j^2+80424j+46953>0.                \tag{3.3}
\]

So the failure at `N=6` is not merely caused by summing many partitions:
one explicit covering edge in Young's lattice already reverses the desired
weight inequality.

## 4. What survives

The full alternating sum is nevertheless positive in exact integer
arithmetic for every `1<=N<=100`.  In particular it remains positive at
`N=6`, although its first two layers have negative subtotal.  The
cancellation is therefore genuinely multilayer.

This leaves two precise viable targets:

1. a block pairing whose block length is allowed to grow past the moving
   peak of `L_q`; or
2. a matrix-hypergeometric/Sekiguchi transformation that treats the entire
   terminating `3F3^(1)(-I_4)` rather than two consecutive Schur degrees.

The large ratios `K/n=16.5` and `B/n=29.5` do not imply local endpoint
dominance.  Their useful role must be global: a beta-integral concentration,
a compound multiplier theorem, or a quantitative bound for the central
layer window.

Run

    python tools/check-note1979-defect-layer-no-go.py

