# A genuine multilevel theta difference gives explicit terminal relations

The local-surjectivity recursion cannot be reduced to a two-level
intersection.  A full finite difference across all Hermite levels
`0,...,v` gives an explicit all-order family in the finite relation kernel.
The separate finite audit shows that the first obstruction block likewise
disappears if any one of these levels is removed; identifying the complete
first block with the family below still requires the Koszul propagation in
Section 4.

## 1. Exact finite difference

For either top collision chain of Note 1086, normalize the level-`j`
column as

\[
 C_j=B_{d,m}R^j,
 \qquad
 R={2(1+x)\over2+x}{e^y-1\over y},
 \qquad Q=1-R,                                      \tag{1}
\]

where `x=tw`, `y=tw^2`.  Then for every `v<=m`,

\[
 \boxed{
  \sum_{j=0}^v(-1)^j{v\choose j}C_j
  =B_{d,m}Q^v.}                                    \tag{2}
\]

This is the binomial identity `(1-R)^v=Q^v`.  In terms of the unnormalized
actual chart columns, the source coefficients are

\[
                         (-1)^j{v\choose j}2^j,     \tag{3}
\]

because `C_j=2^jg_j/(t^mw^d)` on the chain.

The first jet is

\[
 Q(tw,tw^2)=-{t\over2}w(1+w)+O(t^2),              \tag{4}
\]

and consequently

\[
 B_{d,m}Q^v
 =(-2)^{-v}t^vB_{d,m}(0,w)w^v(1+w)^v+O(t^{v+1}). \tag{5}
\]

Thus this multilevel lift crosses a multiplicity `v` with a nonzero Pascal
leading row.  This is a precise theta-lift mechanism of the kind suggested
by the GRH analogy: every lower level participates in the divided
difference.

## 2. Every level is necessary

If the term at level `j` is deleted from (2), substituting `R=1-Q` leaves
constant term

\[
                         -(-1)^j{v\choose j}\ne0.  \tag{6}
\]

Hence the order-`v` cancellation collapses all the way back to order zero;
it does not merely lose one order.  In the separate finite-matrix audit,
the same all-level necessity is observed on the first obstruction map: on
pages `s=3,4`, deleting any one lower level makes its rank `0` instead of
`4`.  Keeping only the rational level or only the adjacent level also gives
rank `0`.  This agreement is structural evidence, not yet an identification
of the two matrices.

The audit is in
`tools/check-local-surjectivity-layer-necessity.py`.  It uses the actual
finite common-image relation, not the symbolic chain alone.

## 3. Explicit terminal kernel vectors

The unnormalized right side of (2) contains the common factor
`t^mw^dQ^v`, of `t`-order `m+v`.  Therefore every translated combination

\[
 t^u\sum_{j=0}^v(-1)^j{v\choose j}2^jg_j,
 \qquad B-m-v\le u<B,                            \tag{7}
\]

vanishes on all finite lower fibres `q<B`.  It is an explicit element of
the complete finite relation kernel, and its first wall value is the
Pascal vector (5).  Unlike the shifted smaller-page kernels excluded by
Note 1269, (7) begins with a chart-level vector which is not a relation on
any smaller page; the full multilevel difference creates the large-page
relation.

## 4. What remains

Equations (2)--(7) construct the two top-chain families of corrected
finite relations at every order and prove their leading coefficients do
not cancel.  They do not yet span the entire obstruction board of Note
1271.  The missing vectors come from propagating these terminal Pascal
states through the split `S,R,H` Hermite--Koszul contraction of Note 1121.
At the source endpoint that contraction leaves only the pure-`a` axis of
Note 1123.  The next theorem must show that the translated two-sided
rational Ferrers sections absorb that axis without violating the prefix
demands (4) of Note 1271.

## 5. Verification

```text
python tools/check-hermite-level-finite-difference.py --maximum 12
python tools/check-terminal-multilevel-kernel-vectors.py 1 2 3 4
python tools/check-local-surjectivity-layer-necessity.py 3 4
```

The first command checks (2), (4), and the nonzero deletion constants in
(6).  The second checks (7), all lower-row zeros, and the first Pascal wall
vector using the exact rational coefficient formula.  The third checks the
complete-level necessity in the actual finite matrices modulo `1000003`.
