# The naive Pascal-component chart breaks at distance four

Status: a two-prime modular computation in the actual boundary-relation
quotient verifies the weighted-Pascal decomposition at `(s,n)=(4,3)`, but
shows that the coordinate chart used through distance three cannot be
continued unchanged.  At distance four its proposed Ferrers minor has rank
five instead of six.  At `(s,n)=(5,5)`, even the union of those coordinates
with every visible truncated quadratic-component coordinate has rank seven
instead of eight.  Thus the next proof step is not another top-face
absorption argument.  One must first construct the genuine triangular
subspace at arbitrary distance and include its new residual jet directions.

All ranks below agree modulo `1000003` and `1000033`.

## 1. What is computed

For level `m=s-n`, let

\[
 K_m=\operatorname {pr}_{\rm boundary}\ker(A_m^T).
\]

The checker constructs `A_m` and `A_(m+1)` directly modulo a prime and forms
the genuine quotient

\[
 \mathcal S_{s,n}=K_m/K_{m+1}.                         \tag{1}
\]

The expensive source normalization is omitted: right multiplication of
`A_m` by an invertible source matrix does not change its left-dependency
space, hence does not change `K_m`.  Containment of the two computed kernels
is checked when (1) is formed.

For a half index `b`, every formal quadratic-component label satisfies

\[
 d-q=n+1+2b-J.                                          \tag{2}
\]

Consequently distinct `b` components never literally share a label.  The
checker groups the actual quotient by the parallel diagonals (2), rather
than treating deleted labels as a quotient.

The finite-wall cutoff is included:

\[
 \ell_0(b)=\max\left(0,
 \left\lceil{n-1+b-s\over2}\right\rceil\right),        \tag{3}
\]

and only depths `ell_0(b)<=ell<=b` enter the formal component union.

## 2. Distance three still has the expected factor

At `(s,n)=(4,3)`, the shell dimension and proposed chart rank are both five.
After normalization, the two half rows have disjoint diagonal support:

\[
 b=0:\quad e_{(31,2)},                                  \tag{4}
\]

\[
 b=1:\quad e_{(30,3)}-3e_{(32,5)}-2e_{(33,6)}.          \tag{5}
\]

Thus there is no cross-`b` mixing, and (5) is exactly the first nontrivial
weighted-Pascal row.  This reproduces the rational `(3,3)` result of Note
1107 on the next page and at two primes.

## 3. First failure of the old coordinate chart

For both `(4,4)` and `(5,4)`, one obtains

\[
 \dim\mathcal S_{s,4}=6,
 \qquad \operatorname {rank}(\text{old Ferrers chart})=5. \tag{6}
\]

More specifically, the four proposed triangular coordinates have projection
rank only three.  Their zero subspace inside the shell is therefore
three-dimensional, not the predicted two-dimensional half space.  Its
diagonal ranks are

\[
 \operatorname {rank}_{b=0}=1,
 \qquad \operatorname {rank}_{b=1}=2.                   \tag{7}
\]

At `s=4`, canonical pivots for the full shell include

\[
 (29,3),(30,2),(31,4),(31,5),(32,5),(33,6).             \tag{8}
\]

The extra `(31,5)` is a second direction on the `b=1` diagonal.  Therefore
one weighted-Pascal row per `b` is not yet a basis after merely zeroing the
old triangular coordinate labels.  This is not cross-component label
collision; it is a multiplicity/jet defect in the attempted separation.

The union of all displayed triangle and quadratic-component coordinates
still has full rank six at distance four.  Hence (6) does not disprove the
possibility of a corrected unitriangular factorization.  It disproves only
the old base-point chart and shows exactly where an additional triangular
residue must be controlled.

## 4. Distance five needs a coordinate outside the formal union

At `(s,n)=(5,5)`, the finite cutoff (3) gives `ell_0(2)=1`.  The exact modular
ranks are

\[
 \dim\mathcal S_{5,5}=8,
 \qquad \operatorname {rank}(\text{old Ferrers chart})=5,
 \qquad \operatorname {rank}(\text{formal union})=7.    \tag{9}
\]

An RREF chart for the actual shell contains the missing pivot

\[
 (42,5),qquad d-q=-37.                                  \tag{10}
\]

The three predicted half diagonals are `-40,-38,-36`; hence (10) lies on an
intermediate diagonal, outside every formal component (2).  In addition,
the old triangular coordinates have rank three rather than five, so their
zero subspace has dimension five.  Its visible diagonal ranks are `1,3,0`
for `b=0,1,2`.

Equation (9) is a counterexample to the **naive coordinate version** of
`PCL(s,n)`: the old triangular labels plus the truncated weighted-Pascal
components do not span the actual shell.  It is not by itself a
counterexample to a basis-independent PCL using the genuine triangular
row family, because (10) may be precisely an unremoved triangular jet.

## 5. Correct next lemma

Before multiplying by the inverse weighted-Pascal array, one now needs an
arbitrary-distance triangular-jet lemma:

> Construct the actual `n`-dimensional triangular subspace of (1), prove its
> ordered initial coordinates, and show that quotienting by this subspace
> leaves exactly `ceil(n/2)` directions supported on the component
> filtration (2), including the cutoff (3).

Only after that quotient is constructed is it meaningful to ask whether
cross-`b` terms are removable by earlier components and whether the pure
columns survive.  The distance-three computation says yes in the first
nontrivial case.  Equations (6)--(10) show that coordinate zeroing is not a
substitute for the triangular quotient from distance four onward.

## 6. Verification

Run

```text
python tools/check-pascal-component-modp.py
```

The default audit uses pages/distances `4:3`, `4:4`, `5:4`, and `5:5` at
both primes.  It reports shell and chart ranks, formal-union ranks, actual
RREF pivot labels, component-diagonal projection ranks, and exact small
signed coefficients whenever the base chart is invertible.
