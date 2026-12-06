# The full filtered overlap has a Ferrers pivot minor

## 1. The general linear-algebra theorem

Let `A:X->Y` and `C:Z->Y` be linear maps over a field, and let

\[
 T:X\oplus Z\longrightarrow Y,
 \qquad T(x,z)=Ax+Cz.
\]

There is a canonical short exact sequence

\[
 0\longrightarrow\ker A\oplus\ker C
 \longrightarrow\ker T
 \xrightarrow{\ \omega\ }
 \operatorname {im}A\cap\operatorname {im}C
 \longrightarrow0,                                    \tag{1}
\]

where

\[
 \omega(x,z)=Ax=-Cz.                                  \tag{2}
\]

Indeed (2) lies in the intersection; its kernel is exactly the direct sum
of the two kernels; and every `y=Ax=-Cz` in the intersection has a
preimage `(x,z)`.  Hence

\[
 \boxed{
 {\ker[A\ C]\over\ker A\oplus\ker C}
 \simeq\operatorname {im}A\cap\operatorname {im}C.}   \tag{3}
\]

In particular

\[
 \boxed{
 \dim(\operatorname {im}A\cap\operatorname {im}C)
 =\operatorname {rank}A+\operatorname {rank}C
  -\operatorname {rank}[A\ C].}                       \tag{4}
\]

For the complete finite filtered matrices put

\[
 A_{<v}=[A_0\ \cdots\ A_{v-1}],\qquad
 K_{\le v}=\ker[A_{<v}\ A_v].
\]

Applying (3) gives the exact layer theorem

\[
 \boxed{
 {K_{\le v}\over K_{\le v-1}+K_v}
 \simeq\operatorname {im}A_{<v}\cap\operatorname {im}A_v.} \tag{5}
\]

Here every `A_v` is the **full filtered finite operator**, including all
Hermite excesses allowed by the window.

## 2. Raw Hermite leading matrices are not enough

Let `L_v` denote the matrix obtained by retaining only Hermite excess zero.
Its image intersections are too large:

\[
\begin{array}{c|c|c}
s&v&\dim(\operatorname {im}L_{<v}\cap\operatorname {im}L_v)\\ \hline
1&1&7\\
2&1&52\\
2&2&18
\end{array}                                            \tag{6}
\]

The actual mixed layers have dimensions `4`, `24`, and `12`.  Thus the
program “prove a leading-overlap minor, then add excess corrections” is
false as stated.  Positive excess terms kill many raw leading
intersections rather than merely lifting every one of them.

A leading-symbol proof would first need a spectral sequence and an
explicit differential whose ranks remove the excess dimensions in (6).
No such differential has yet been constructed.  Everything below concerns
the complete filtered matrices in (5), not the raw leading symbols.

## 3. An explicit Ferrers row set for the full overlap

Write

\[
 q=s-v,qquad T_j={j(j+1)\over2},qquad
 g_{s,q}=T_s-\binom q2,qquad h_q=2q+1.                \tag{7}
\]

Define the following set of actual output rows:

\[
\boxed{
\begin{aligned}
 \mathcal F_{s,v}=\{(Q,d):
 &Q=B-2g_{s,q}+2(k-1)+\epsilon,\\
 &d=2v+j,\\
 &1\le k\le g_{s,q},\quad\epsilon\in\{0,1\},\\
 &0\le j<2\min(k,h_q)\}.
\end{aligned}}                                        \tag{8}
\]

This is a doubled Ferrers staircase: successive pairs of radial rows have
heights

\[
 2,4,6,\ldots,2h_q,2h_q,\ldots,2h_q.                  \tag{9}
\]

Since `q<=s-1`, one has `g_{s,q}>=h_q`.  Therefore

\[
\begin{aligned}
 |\mathcal F_{s,v}|
 &=4\sum_{k=1}^{g_{s,q}}\min(k,h_q)\\
 &=4h_q(g_{s,q}-q)\\
 &=\boxed{4(2q+1)(T_s-T_q)}.                           \tag{10}
\end{aligned}
\]

For the computed pages this gives

\[
 s=1:\quad4,
 \qquad
 s=2:\quad24+12,
 \qquad
 s=3:\quad60+60+24.                                   \tag{11}
\]

The elementary identity

\[
 \sum_{q=0}^{s-1}4(2q+1)(T_s-T_q)
 =s^2(s+1)^2                                           \tag{12}
\]

recovers the complete mixed dimension.

## 4. A genuine overlap minor

For each layer, take the first exact pivot-column bases `U_{<v}` and `U_v`
of the two full image spaces.  Compute an ordered basis of

\[
 \ker[U_{<v}\ -U_v].                                  \tag{13}
\]

Because both `U` matrices have independent columns, (13) is already a
basis of their intersection, with no pure-kernel ambiguity.  If `X` is
its `U_{<v}` coordinate block, put

\[
 Y_{s,v}=U_{<v}X.                                      \tag{14}
\]

The square matrix

\[
 \boxed{Y_{s,v}[\mathcal F_{s,v},:]}                   \tag{15}
\]

is an actual overlap minor: its columns are concrete common image vectors
and its rows are the explicit Ferrers set (8).  Exact elimination proves
that (15) is nonsingular for every layer through `s=3`.  In particular,
the row pivots chosen independently by exact RREF agree **exactly**, not
just in cardinality, with (8).

Some determinants in the canonical elimination normalization are

\[
\begin{array}{c|c|c}
(s,v)&|\mathcal F_{s,v}|&\det(15)\\ \hline
(1,1)&4&1\\
(2,1)&24&450/73\\
(2,2)&12&1.
\end{array}                                            \tag{16}
\]

The rational values depend on the chosen image bases; their nonvanishing
does not.

This construction is not an arbitrary numbering of quotient dimensions.
It selects actual source-column bases, solves the actual common-image
equations, and evaluates the resulting vectors on the explicit output-row
Ferrers shape (8).

## 5. The remaining all-page proposition

The computational evidence suggests the following precise proposition:

> For every `s>=1` and `1<=v<=s`, the full filtered common-image matrix
> `Y_{s,v}` has a nonsingular row minor on `F_{s,v}`.

Together with (5), this proposition gives an actual Ferrers basis of every
mixed layer and the dimension formula (10).  What is still missing is a
closed elimination of the full Stirling--binomial entries proving the
minor nonzero for arbitrary `s`.

It must not be replaced by the stronger and false assertion about the raw
Hermite-leading intersections.  A proof through raw symbols would require
the additional spectral-sequence differential mentioned after (6).

## 6. Verification

Run

```text
python tools/check-d2-leading-overlap-minors.py 1 2 3
```

The calculation constructs both raw and full intersections, verifies the
dimension discrepancy (6), constructs the actual minors (15), and checks
the exact Ferrers row formula (8) over `Q`.

The exact rational audit through `s=3` now gives full filtered intersection
dimensions

```text
(s,v)=(1,1): 4
(s,v)=(2,1),(2,2): 24,12
(s,v)=(3,1),(3,2),(3,3): 60,60,24,
```

and every displayed Ferrers minor is nonsingular. The raw leading
intersections remain strictly larger, so the result genuinely uses the
Hermite shear rather than an associated-graded dimension count.
