# The base terminal Schur map has only two-by-two feedback blocks

Note 1256 gives a closed rational source set for the missing terminal
packet.  Exact elimination shows that its Schur map is not entrywise
triangular.  The obstruction is nevertheless completely local: every
strongly connected support component has size at most two.

Put

\[
 s=q+1,\qquad B=s^2+3s+1,\qquad A=s^2+2s.
\]

## 1. A perfect matching

The two spine flags match without crossing:

\[
 (B-2,a,0,0)\mapsto(B-2,a),\qquad
 (B-1,a,0,0)\mapsto(B-1,a)
\]

for `2 <= a <= 2s-1`.  The next-arm source at `u` matches

\[
 (u,s+1,s-1,0)\mapsto(B-2,s^2+4s-u),
\]

with the prescribed upper-arm replacement at `u=A-1`.  The deepest lower
arm matches the two remaining high rows on the first fibre and the high
part of the second fibre as recorded by
`expected_matching` in the checker.  This is a bijection onto

\[
 \mathcal E_q=\{(B-2+\epsilon,d):\epsilon=0,1,\ 2\le d\le4s-1\}.
\]

## 2. Exact support decomposition

Normalize the terminal common-image basis to be the identity on the source
pivots of Note 1256.  Direct exact elimination gives the following stable
support law.

For every

\[
                    s^2+3\le u\le A,
\]

the next-arm source at `u` and the deepest lower-arm source

\[
                    (u-1,s,s,0)
\]

form one strongly connected `2 x 2` block.  These are all nontrivial
components.  Hence there are

\[
 2s-2\quad\hbox{two-dimensional blocks},\qquad
 4s\quad\hbox{singleton blocks}.
\]

Their vertices total

\[
 2(2s-2)+4s=8s-4=4(2q+1),
\]

as required.  The entire normalized Schur matrix has only `14s-7`
nonzero entries.

This law was checked modulo `1000003` for `q=1,2,3,4`, including equality
of every labelled component, not just its size.  It was also reconstructed
directly over `Q` for the same four pages.

## 3. Exact rational blocks

The nontrivial determinants over `Q` begin:

```text
q=1:  -4, 12
q=2:  -1/3, 15, -16, 48
q=3:  -4/87, -63/95, -4/3, 60, -64, 192
q=4:  -4/279, -1020/8441, -16/87, -252/95,
      -16/3, 240, -256, 768
q=5:  -2/321, -4092/96269, -16/279, -4080/8441,
      -64/87, -1008/95, -64/3, 960, -1024, 3072
```

All common block families through `q=5` expose the same suspension
recurrence: when the same distance from the upper replacement persists
from page `s` to page `s+1`, its determinant is multiplied by `4`.  Two
new blocks are born at the left edge.  In particular the last four
families are

\[
 -\frac{4^{s-3}}3,\qquad
 15\,4^{s-3},\qquad
 -4^{s-1},\qquad
 3\,4^{s-1}.
\]

The earlier blocks are nonzero in every computed page, but their general
closed numerator/denominator formula has not yet been proved.  Thus this is
not yet the all-order terminal injection theorem.

## 4. Remaining lemma

It is enough to prove the following two statements directly from the
Hermite coefficient formula.

1. After the low-row Schur elimination, the only backward support edges are
   the pairs `(next arm at u, deepest arm at u-1)` above.  The condensation
   graph is acyclic.
2. Every resulting `2 x 2` arm determinant is nonzero over `Q`.

The first is a support inequality.  The second should be derived from the
two-sided Popov block of Note 1210 and the consecutive monic chain cofactors
of Notes 1197--1199.  This corrected block statement, rather than an
entrywise triangular statement, is the exact missing terminal lemma.

## 5. Verification

```text
python tools/check-base-terminal-source-pivots.py 1 2 3 4 --prime 1000003
python tools/check-base-terminal-schur-exact.py 1 2 3 4 5
```

The first command checks the labelled support components and the count
`14s-7`.  The second constructs the tail matrix over `Q`, performs the
actual common-image and low-row Schur elimination, prints every nontrivial
block and determinant, and checks the exact factor-four recurrence on all
blocks shared by consecutive pages.
