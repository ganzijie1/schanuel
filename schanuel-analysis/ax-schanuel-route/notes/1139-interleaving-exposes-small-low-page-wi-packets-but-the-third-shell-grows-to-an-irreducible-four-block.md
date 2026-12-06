# Interleaving exposes small low-page `WI` packets, but the third shell grows to an irreducible four-block

## 1. Matching audit

Take the corrected-`WI` relative minors of Note 1138.  Keep the closed
Ferrers endpoint rows, but forget the triangle/half block cut and use the
actual bipartite zero graph between endpoint rows and source-jet columns.
For every perfect matching, orient the graph relative to that matching.
Its strongly connected components are the intrinsic Dulmage--Mendelsohn
packets: after suitable interleaving they are the irreducible diagonal
blocks of the zero pattern.

This construction depends only on the zero graph.  The graphs, matching
counts, and packet sizes below are identical modulo `1000003` and
`1000033`.

## 2. The first two shells

At distance one there is a unique matching and two singleton packets:

\[
(J,3)\leftrightarrow(1,2,0,0),\qquad
(J,2)\leftrightarrow(1,1,0,0).                  \tag{1}
\]

For `s>=3`, distance two has one singleton and one irreducible two-block.
The singleton is

\[
(J-1,2)\leftrightarrow(1,1,0,0),                \tag{2}
\]

and the two-block uses

\[
\{(J,4),(J-1,3)\}
\quad\hbox{against}\quad
\{(1,2,0,0),(1,1,0,1)\}.                       \tag{3}
\]

There are exactly two perfect matchings, of opposite permutation sign, so
the local factor is the genuine `2 by 2` determinant.  On page `s=3`, its
values are `653801` and `220505` over the two audit primes; on page `s=4`
they are `283443` and `413797`.  The singleton factor is nonzero in every
case.  Page `s=2,n=2` degenerates further to three singleton packets.

Thus the endpoint/deficit interleaving explains the coupled Schur factor
of Note 1138 without forcing a false triangle/half diagonal.

## 3. Page three, distance three

For `(s,n)=(3,3)`, three edges are forced:

\[
\begin{array}{c|c}
(J-1,4)&(1,0,0,1)\\
(J-2,2)&(1,1,0,0)\\
(J-3,3)&(1,3,0,0).
\end{array}                                                 \tag{4}
\]

After deleting them, the remaining two-block is

\[
\{(J,5),(J-2,3)\}
\quad\hbox{against}\quad
\{(1,2,0,0),(1,1,0,1)\}.                       \tag{5}
\]

The two full matchings have opposite signs.  Hence the full determinant is,
up to the sign of the interleaving permutation, the product of the three
entries in (4) and the `2 by 2` determinant in (5).  This proves the
specific low-page factorization suggested by the observed zero pattern.

The packet sizes are

\[
1,1,1,2.                                             \tag{6}
\]

## 4. The proposed uniform `1 by 1 / 2 by 2` zero-graph theorem is false

At `(s,n)=(4,3)`, using the same closed Ferrers row labels and the same
source-jet labels, only one edge remains forced:

\[
(J-3,3)\leftrightarrow(1,3,0,0).                 \tag{7}
\]

The other four rows and columns form one irreducible `4 by 4` DM packet:

\[
\begin{aligned}
&\{(J,5),(J-1,4),(J-2,3),(J-2,2)\},\\
&\{(1,2,0,0),(1,1,0,0),(1,1,0,1),(1,0,0,1)\}.
\end{aligned}                                               \tag{8}
\]

It has eight perfect matchings.  Four have positive permutation sign and
four have negative sign.  Its determinant is nonzero over both primes, but
nonvanishing is not explained by a unique matching, a fixed-sign matching
sum, or a product of `1 by 1 / 2 by 2` local minors.

There is nevertheless a more useful ordering.  Interleave the four central
columns so that their positions are `(1,3,2,4)` relative to the order in
(8).  The row supports become the intervals

\[
[1,3],\quad[1,4],\quad[1,3],\quad[3,4].          \tag{8a}
\]

Thus the central zero graph is a convex bipartite ladder.  Write its matrix
as

\[
M=\begin{pmatrix}
a&b&c&0\\ d&e&f&g\\ h&i&j&0\\0&0&k&\ell
\end{pmatrix}.                                  \tag{8b}
\]

Expansion along the last row gives the exact bordered-Ferrers recurrence

\[
\boxed{
\det M=\ell\det\begin{pmatrix}a&b&c\\d&e&f\\h&i&j\end{pmatrix}
+gk\det\begin{pmatrix}a&b\\h&i\end{pmatrix}.}  \tag{8c}
\]

The two terms partition the eight matchings according to the last-row
choice.  The checker verifies (8c) symbolically and on both actual finite
matrices.

Crucially, on the actual `s=4,n=3` matrices the `3 by 3` branch in (8c)
vanishes modulo **both** audit primes, while the second branch is nonzero:

\[
\ell\det A_3=0,
\qquad gk\det A_2\ne0.                         \tag{8d}
\]

Thus the observed determinant does collapse to two scalar factors and one
`2 by 2` minor, despite the irreducible `4 by 4` zero graph.  This is
finite two-prime evidence for an additional confluent row identity; it is
not yet an exact rational or all-page proof of that identity.

Therefore, at the level of support alone,

\[
\boxed{\text{the uniform small-DM-packet conjecture fails at }s=4,n=3.}
                                                               \tag{9}
\]

The zero graph remains Ferrers-like in the weaker sense that forced outer
endpoints peel off and leave a central interval block.  The central block,
however, grows with the page.  A viable all-page theorem must evaluate or
control that growing determinant.

Purely combinatorially, the audit proves the following finite statements:

* every displayed graph has a perfect matching;
* forced edges split off singleton determinant factors;
* the remaining DM components are the unique irreducible factors permitted
  by the zero pattern;
* on the first growing component, the interval presentation (8a) gives the
  two-branch recurrence (8c).

None of these facts determines cancellation between the two branches of
(8c).  In the first growing example cancellation is maximal inside the
`3 by 3` branch, as (8d) shows.  The missing analytic condition is now
sharper: prove the observed branch-vanishing identity exactly, and prove
the surviving scalar factors and `2 by 2` minor are nonzero with controlled
sign.  More generally one must determine which recurrence branches vanish
identically and control the survivors.

## 5. The fourth shell and a coordinate warning

For `s=4,n=4`, the closed Ferrers coordinate list used in Notes 1089 and
1138 is not a full coordinate chart for the actual quotient.  The checker
therefore falls back explicitly to the actual quotient pivot rows.  In
that chart the DM sizes are

\[
1,1,1,1,2,                                           \tag{10}
\]

with two perfect matchings.  This is useful finite information but cannot
be advertised as a closed-Ferrers factorization: the row change itself
depends on elimination.  The failure of the proposed closed coordinate
minor at `n=4` is an additional part of the remaining `CWI` problem.

## 6. Consequence for LGV and sign control

The low-page `2 by 2` packets are compatible with a two-path LGV picture.
The `4 by 4` packet (8) does not disprove an algebraic reduction to one-
and two-path factors: (8d) supplies finite evidence for precisely such a
reduction.  It does rule out deriving that reduction from the zero graph
or unique matchings alone.  Because its raw determinant expansion contains
both permutation signs, sign control must use the confluent coefficient
identities, a sign-reversing involution, or a direct determinant formula.

A plausible general matching candidate is therefore:

1. interleave rows by endpoint depth and deficit;
2. peel forced outer endpoint/source pairs;
3. retain the central DM component as one coupled Ferrers packet;
4. derive its bordered recurrence and prove all identically vanishing
   branches;
5. factor or sign-control the surviving local minors.

The audited data support the peeling pattern, but not yet a formula for
the central packet.

## 7. Verification

Run

```text
python tools/check-wi-interleaved-matchings.py --max-s 4
```

The checker enumerates all perfect matchings, their permutation signs and
signed terms, computes the DM packets and every local determinant, compares
the zero graph over two primes, and audits all `s<=4`.  For `s=4,n=4` it
labels the deliberate fallback from closed Ferrers rows to actual quotient
pivots.
