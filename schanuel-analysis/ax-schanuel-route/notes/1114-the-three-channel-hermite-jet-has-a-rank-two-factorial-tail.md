# The three-channel Hermite jet has a rank-two factorial tail

Status: after the correction of Note 1113, every positive Hermite lift of
an endpoint block has only two nonzero canonical quotient channels.  The
complete depth jet on the three surviving endpoint classes is

\[
 1,\qquad A(y)^{N-1},\qquad A(y)^N,
 \qquad A(y)={e^y-1\over y},\quad N=2b.        \tag{1}
\]

Its positive-depth part has rank two.  Including depth zero, the first
three depths give a `3 x 3` block of determinant `N(N-1)/16`.  The last two
channels have a common unit Toeplitz factor `A^(N-1)`; after removing it
they become `1,A`, so the reciprocal-factorial sequence occurs exactly,
but only after this two-channel convolution.  This is not yet an
identification of an arbitrary shell Ferrers minor with the factorial
Hankel minor.

## 1. All Hermite lifts

Retain the endpoint type

\[
 (a,r,v)=(N-v,0,v),\qquad0\le v\le N.
\]

In the coefficient formula, the term `ell=v+h` has coefficient

\[
 c_{v,h}={v!S(v+h,v)\over(v+h)!},              \tag{2}
\]

where `S(-,-)` is a Stirling number of the second kind.  Equivalently,

\[
 c_{v,h}=[y^h]A(y)^v.                          \tag{3}
\]

The shift `ell-v=h` raises both the component filtration threshold and the
common denominator from `N` to

\[
 M=N+h.
\]

After multiplying by `(1+x)^M`, the lifted endpoint polynomial is

\[
 \begin{aligned}
 P^{(h)}_v
 &=c_{v,h}x^{2h}(1+x)^h p^{(N)}_{N,v}\\
 &=c_{v,h}x^{N+v+2h}(1+x)^{v+h}\\
 &=c_{v,h}p^{(M)}_{M,v+h}.                    \tag{4}
 \end{aligned}
\]

Thus a Hermite lift remains an endpoint column, but its endpoint index is
translated from `v` to `v+h`.

## 2. Projection to the canonical quotient

Note 1113 gives the quotient coordinates at threshold `M`:

\[
 p^{(M)}_{M,w}\longmapsto
 \begin{cases}
 e_A,&w=0,\\
 e_B,&w=M-1,\\
 e_C,&w=M,\\
 0,&1\le w\le M-2.
 \end{cases}                                  \tag{5}
\]

Since `w=v+h` and `M=N+h`, equation (5) yields

\[
 P^{(h)}_v\longmapsto
 \begin{cases}
 e_A,&h=0, v=0,\\
 c_{N-1,h}e_B,&v=N-1,\\
 c_{N,h}e_C,&v=N,\\
 0,&\text{otherwise}.
 \end{cases}                                  \tag{6}
\]

For `h>=1` the induced map from the old endpoint columns to the new
canonical quotient is therefore the `3 x (N+1)` matrix

\[
 D_{N,h}=
 \begin{pmatrix}
 0&\cdots&0&0&0\\
 0&\cdots&0&c_{N-1,h}&0\\
 0&\cdots&0&0&c_{N,h}
 \end{pmatrix}.                               \tag{7}
\]

Both displayed coefficients are positive, so

\[
 \boxed{\operatorname {rank}D_{N,h}=2
 \quad(N\ge2, h\ge1).}                      \tag{8}
\]

In particular, at the first higher grade

\[
 c_{N-1,1}={N-1\over2},\qquad c_{N,1}={N\over2}.             \tag{9}
\]

There is no invertible positive-depth `3 x 3` Schur block: the anchor
channel is killed by every positive Hermite lift.

More generally, let a weighted-Pascal half vector have endpoint expansion

\[
 V=\sum_{v=0}^N\alpha_v p^{(N)}_{N,v}.
\]

Linearity of (6) gives its complete projected Hermite jet:

\[
 [V^{(h)}]=
 \begin{cases}
  \alpha_0e_A+\alpha_{N-1}e_B+\alpha_Ne_C,&h=0,\\
  \alpha_{N-1}c_{N-1,h}e_B+
  \alpha_Nc_{N,h}e_C,&h>0.
 \end{cases}                                  \tag{9a}
\]

Thus all interior weighted-Pascal coefficients disappear in the canonical
quotient.  To use a particular shell normalization one only has to compute
its three boundary coefficients `alpha_0,alpha_(N-1),alpha_N`; no inverse
of the full negative-binomial matrix is needed.

## 3. The finite `3 x 3` jet block

Restrict the original endpoint space to its three surviving classes
`v=0,N-1,N`, and use depths `h=0,1,2`.  The resulting block is

\[
 J_N=
 \begin{pmatrix}
 1&0&0\\
 1&\dfrac{N-1}{2}&\dfrac{(N-1)(3N-4)}{24}\\
 1&\dfrac N2&\dfrac{N(3N-1)}{24}
 \end{pmatrix}.                               \tag{10}
\]

Consequently

\[
 \boxed{\det J_N={N(N-1)\over16}\ne0.}        \tag{11}
\]

For the first cases this gives

\[
\begin{array}{c|c|c}
b&N&\det J_N\\ \hline
1&2&1/8\\
2&4&3/4\\
3&6&15/8\\
4&8&7/2.
\end{array}                                   \tag{12}
\]

Thus three consecutive Hermite depths recover a nonsingular finite jet,
although each individual positive-depth transition has rank only two.

## 4. Exact factorial-tail factorization

Let `T(F)` denote the upper unitriangular Toeplitz convolution matrix of a
series `F` with constant coefficient one.  On any depth prefix, the last
two rows of (1) have coefficient matrix

\[
 \bigl(A^{N-1},A^N\bigr)
 =\bigl(1,A\bigr)T(A^{N-1}).                  \tag{13}
\]

The factor `T(A^(N-1))` is invertible and has determinant one.  Therefore
the two-channel positive tail is unitriangularly equivalent to

\[
 1,\qquad A(y)=\sum_{h\ge0}{y^h\over(h+1)!}.  \tag{14}
\]

This is the precise point at which the reciprocal-factorial kernel of
Notes 1105--1106 reappears.  It also states the remaining compatibility
condition sharply: the actual shell/Ferrers row and column sets must be
closed under the Toeplitz convolution (13).  Without that order-ideal
closure, (13) does not by itself identify the actual Schur minor with a
reciprocal-factorial Ferrers minor.

The anchor row `1,0,0,...` prevents removing the same common factor from
all three rows simultaneously without changing that row.  Hence the
correct structure is a one-dimensional depth-zero anchor plus a
two-channel factorial tail, not three independent factorial tails.

## 5. Verification

Run

```text
python tools/check-three-channel-hermite-jet.py --max-b 8 --max-depth 10
```

The checker verifies the polynomial lift identity (4), its canonical
projection (6), ranks (8), determinant (11), and the truncated Toeplitz
factorization (13) over the rationals.
