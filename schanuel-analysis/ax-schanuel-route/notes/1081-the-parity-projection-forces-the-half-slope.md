# The parity projection forces the half-slope

Status: this note derives the exact map from the filtered chart diagram to
the two deficit-parity boards.  It proves the origin of the ceiling in the
second Ferrers staircase.  What remains for `TSK(s)` is the global pivot
bookkeeping across successive `v` blocks.

## 1. Recover the bivariate source symbol

Put `x=tw`.  The normalized source of type `(a,r,v)` is

\[
 t^{-a}f_{a,r}(x)(e^{x^2/t}-1)^v,
\qquad
 f_{a,r}(x)=x^{a+r}(x+2)^r(1+x)^{-a}.          \tag{1}
\]

Write

\[
 f_{a,r}(x)=\sum_{J\ge a+r}c_Jx^J,
\qquad
 (e^y-1)^v=\sum_{\ell\ge v}{v!S(\ell,v)\over\ell!}y^\ell. \tag{2}
\]

A pair `(J,ell)` in (2) contributes

\[
 x^{J+2\ell}t^{-a-\ell}
 =w^{J+2\ell}t^{J+\ell-a}.                    \tag{3}
\]

Thus its deficit and local source degree are

\[
 d=J+2\ell,
 \qquad q=J+\ell-a.                            \tag{4}
\]

## 2. Exact parity projection

Write

\[
 J=2j+\varepsilon,qquad d=2i+\varepsilon,
 \qquad\varepsilon\in\{0,1\}.                 \tag{5}
\]

Equation (4) gives `ell=i-j` and hence

\[
 \boxed{q=i+j+\varepsilon-a}.                  \tag{6}
\]

Since `ell>=v`, the same coefficient exists precisely when

\[
 i\ge j+v.                                     \tag{7}
\]

At its first Hermite occurrence `ell=v`,

\[
 i=j+v,qquad q=J+v-a.                         \tag{8}
\]

For the initial chart term `J=a+r`, this becomes

\[
 q=r+v.                                        \tag{9}
\]

Equations (6)--(9) are identities, not rank predictions.

## 3. Why the second board has half-slope

The map from Taylor order to a deficit board is

\[
 J\longmapsto (j,\varepsilon)
 =\left(\left\lfloor{J\over2}\right\rfloor,J\bmod2\right). \tag{10}
\]

Therefore increasing a Taylor boundary by one alternately keeps `j` fixed
and raises it by one.  Over an outer shell of length `n`, the number of new
half-indices is exactly

\[
 \left\lceil{n\over2}\right\rceil.            \tag{11}
\]

The adjacent horizontal arms of Note 1080 lie at Taylor orders `2q` and
`2q+1`; (10) sends them to the even and odd boards with the same half-index
`q`.  Consequently their unpaired outer-shell contribution has the only
possible size `ceil(n/2)`.  Together with the ordinary diagonal shell of
size `n`, this gives

\[
 n+\left\lceil{n\over2}\right\rceil
 =\left\lceil{3n\over2}\right\rceil.          \tag{12}
\]

This proves the geometric origin of the shell count in Note 1078.  It does
not yet prove that every earlier cell pivots: that is a global statement
about the order of elimination across `v`.

## 4. Remaining no-backflow lemma

The all-page proof is now reduced to:

> **No-backflow lemma.**  Order coefficients first by boundary layer, then by
> `(i,epsilon)`, and eliminate Hermite blocks in increasing `v`.  Under
> (6)--(7), pivots from a later block never enter an already completed outer
> shell.  The unpivoted diagonal cells form `T_n`, and the unpivoted paired-arm
> half-indices form `H_n`.

If this ordering assertion holds, (3) supplies nonzero Stirling factors,
Note 1080 supplies nonzero chart initial factors, and the Newton source jets
of Note 1078 supply nonzero confluent-Vandermonde factors.  The resulting
matrix is triangular, proving `TSK(s)` and hence `SSP(s)`.

