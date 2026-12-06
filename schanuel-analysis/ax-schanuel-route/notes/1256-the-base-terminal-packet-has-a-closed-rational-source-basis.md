# The base terminal packet has a closed rational source basis

The base Ferrers board of Note 1254 requires a `4(2q+1)`-dimensional
terminal common-image packet.  Its source basis is not arbitrary: in the
natural tail order it has a closed formula using only rational `v=0`
columns.

Put

\[
                         s=q+1,
 \qquad                  B=s^2+3s+1.                 \tag{1}
\]

Use source labels `(u,a,r,v)`.

## 1. The three source families

### Deepest lower arm

Take

\[
 (u,s,s,0),
 \qquad s^2-1\le u\le s^2+2s.                       \tag{2}
\]

This contributes `2s+2` columns.

### Next arm flag

For

\[
                         s^2+3\le u\le s^2+2s,       \tag{3}
\]

take `(u,s+1,s-1,0)`, except at

\[
                         u=s^2+2s-1,                 \tag{4}
\]

where it is replaced by the deepest upper arm `(u,s+1,s,0)`.  This
contributes `2s-2` columns.

### Final two spine flags

Take

\[
 (u,a,0,0),
 \qquad u\in\{B-2,B-1\},
 \qquad 2\le a\le2s-1.                              \tag{5}
\]

This contributes `4s-4` columns.

The three families are disjoint and their total is

\[
 (2s+2)+(2s-2)+(4s-4)
 =8s-4=4(2q+1).                                     \tag{6}
\]

## 2. Target packet

The terminal common image vanishes on every row `Q<B-2`.  Its prescribed
target is

\[
 \mathcal E_{q}=
 \{(B-2+\varepsilon,d):
   \varepsilon\in\{0,1\},\ 2\le d\le4q+3\}.         \tag{7}
\]

There are two radial fibres and `4q+2=2(2q+1)` deficit rows on each, so

\[
                         |\mathcal E_q|=4(2q+1),     \tag{8}
\]

matching (6).

After solving the common-image equations and killing `Q<B-2`, natural
row reduction selects exactly the source set (2)--(5).  This holds for
`q=1,2,3`, with no extra or missing label.

## 3. Why this is proof-sized

Each family is already covered by a proved primitive factor.

1. The deepest lower-arm interval is a two-sided rational Popov block of
   Note 1210.
2. The next-arm flag and its single upper replacement are consecutive
   monic chain cofactors from Notes 1197--1199.
3. The final spine rectangle is a unit Bernstein triangle.

Order the target rows (7) first by radial fibre and then by deficit, and
order (2)--(5) by increasing source/arm depth.  The first computation in
this note suggested an ordinary triangular map.  That statement is too
strong: the exact Schur matrix has `2s-2` unavoidable two-cycles.  Note
1257 gives the corrected reduction.  The required terminal packet theorem
is reduced to:

> after eliminating `Q<B-2`, the square Schur map from (2)--(5) to (7) is
> block triangular with `2s-2` explicit `2 x 2` arm blocks and `4s`
> singleton blocks.

The singleton factors are the unit spine/endpoint terms.  Every nontrivial
block pairs one next-arm source at `u` with the deepest lower-arm source at
`u-1`.  The remaining work is an all-order support statement together with
nonvanishing of these explicit `2 x 2` determinants.  This is the same type
of support inequality used in the Pascal-network proof of Notes 1243--1249,
but the two-cycles must not be discarded.

Proving this block support gives the all-order terminal injection missing
from Note 1196.  Together with the total-overlap theorem of Note 1249 it
proves the base `g=2` case of Note 1254.

## 4. Verification

Run

```text
python tools/check-base-terminal-source-pivots.py 1 2 3 --prime 1000003
```

The checker constructs the actual relation kernel, kills all low rows,
chooses a terminal output basis, and compares every source pivot label with
(2)--(5).  `lean_checks/BaseTerminalSourcePivotCountCheck.lean` verifies
all interval counts and (6).
