# The `s=5` central DM branches follow a bordered finite-difference recurrence

The exact second-difference certificate of Note 1140 persists on the next
page.  Moreover the other irreducible four-packet at `s=5` has a first-
difference certificate.  Thus the coefficient cancellations are organized by
confluent finite differences inside a bordered-continuant expansion.

## Scan of all `s=5` pages

The modular zero-graph/DM scan gives:

| `n` | DM packet sizes | central conclusion |
|---:|:---|:---|
| 1 | `(1,1)` | scalar anchors only |
| 2 | `(1,2)` | the `2x2` anchor is nonzero |
| 3 | `(1,4)` | one `3x3` recurrence branch vanishes |
| 4 | `(1,1,4)` | one `2x2` recurrence branch vanishes |
| 5 | `(1,1,1,1,2,2)` | all final `2x2` anchors are nonzero |

Consequently `n=3,4` are the only `s=5` pages on which a nontrivial branch
vanishes.  The assertions below are exact over `Q`; the finite-field scan is
used only to locate the relevant packets and their border order.

## The `n=3` branch: difference order two

For rows

\[
(46,5),\quad(45,4),\quad(44,3)
\]

and interleaved source kinds

\[
(2,0,0),\quad(1,0,1),\quad(1,0,0),
\]

exact evaluation of the level `2 -> 3` increment gives

\[
A_3=\begin{pmatrix}
4X&-X&-W\\
-3X&X&W\\
2X&-X&-W
\end{pmatrix}
\]

for explicit nonzero rationals `X,W`.  Hence

\[
R_0+2R_1+R_2=0.
\]

After the alternating row gauge this is
`Delta^2(tilde R)=0`.  The four-packet has the structural form

\[
M_3=\begin{pmatrix}
a&b&c&0\\ d&e&f&g\\ h&i&j&0\\0&0&k&\ell
\end{pmatrix},
\]

and its universal border expansion is

\[
\det M_3=\ell\det A_3+gk\det A_2.
\]

The exact second difference kills the first branch, leaving the bordered
`2x2` anchor.

## The `n=4` branch: difference order one

The actual quotient-pivot chart is required here because the proposed closed
Ferrers minor is singular.  In that chart the central packet uses rows
`(43,2),(44,4),(45,5),(46,6)` and source columns `1,2,3,4`.  In natural packet
order it has the form

\[
M_4=\begin{pmatrix}
0&a&0&b\\ c&d&e&f\\ g&h&i&0\\j&d&e&0
\end{pmatrix}.
\]

The two quotient rows `(44,4)` and `(45,5)` are literal unit boundary
covectors.  On source kinds `(1,0,0),(1,0,1)`, exact evaluation of the level
`1 -> 2` increment gives

\[
R_{(44,4)}=(-A,-B),\qquad R_{(45,5)}=(A,B),
\]

where

\[
A=\frac{423448216056026315085851953237218380277756787109375}
        {570630428688384},
\]

\[
B=\frac{27066955402317540946971289557960293908837890625}
        {5135673858195456}.
\]

Thus `R_(44,4)+R_(45,5)=0`, or after alternating gauge
`Delta(tilde R)=0`.  Symbolic Laplace expansion gives the exact two-branch
recurrence

\[
\det M_4=
-b(c-j)\det\begin{pmatrix}h&i\\d&e\end{pmatrix}
-af\det\begin{pmatrix}g&i\\j&e\end{pmatrix}.
\]

The first finite difference kills the first determinant.  The second branch
is nonzero in the audited characteristics.

## General bordered-continuant candidate

These examples suggest the following precise target.

1. Interleave every central DM packet so that its last border row/column has
   at most two attachments.
2. Laplace expansion along that border has the generalized continuant form
   \[
   D_m=\lambda_m H_m+\mu_m\nu_m H_{m-1},
   \]
   up to the permutation signs, where `H_m,H_(m-1)` are consecutive diagonal
   confluent minors.
3. After the canonical alternating row gauge, a branch minor of length `r+2`
   is sampled from a jet of degree at most `r`.  It therefore has the exact
   null vector
   \[
   \sum_{j=0}^{r+1}(-1)^j\binom{r+1}{j}\widetilde R_j=0,
   \]
   or, before the gauge,
   \[
   \sum_{j=0}^{r+1}\binom{r+1}{j}R_j=0.
   \]
4. The recurrence discards that branch and descends to the next `2x2` or
   scalar anchor.

Items 1--4 are now verified for the growing four-packets at `(4,3)`, `(5,3)`
and `(5,4)`.  They are a candidate all-page recurrence, not yet an all-page
theorem.  The next real task is to derive the jet-degree bound and the
two-attachment border ordering uniformly from the original coefficient
formula.

## Reproduction

```text
python tools/check-s5-exact-vanishing-branches.py
python tools/check-wi-interleaved-matchings.py --max-s 5 --primes 1000003
```

The first command is entirely rational and checks both symbolic recurrence
identities and both finite-difference null vectors.
