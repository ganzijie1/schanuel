# Positive networks remove cancellation, but packet-lift existence remains

The composed-network sign theorem and the explicit terminal unit packet
resolve the cancellation half of the finite-wall packet problem.  They do
not by themselves construct source representatives satisfying the complete
common-image equations.  Thus the guard contraction of Note 1251 is
reduced further, but is not yet proved here.

## 1. Filtration and diagonal symbol

Fix arm depth `q=s-v` and center radial rows by

\[
                         \rho=Q-Q_{s,q}.             \tag{1}
\]

Order first by `rho`, then by deficit.  Under one Hermite suspension,

\[
 e^{tw^2}-1=tw^2H_1(tw^2),
 \qquad H_1(x)=\frac{e^x-1}{x}
              =\sum_{j\ge0}\frac{x^j}{(j+1)!}.      \tag{2}
\]

The monomial `tw^2`, together with recentering
`Q_(s,q)=Q_(s-1,q)+2`, sends

\[
                         (\rho,d)\longmapsto(\rho,d+2).              \tag{3}
\]

Every positive power of `x` in `H_1` increases `rho`; its constant term is
one.  Hence suspension is lower unitriangular on the shifted row flag.

More generally, every relative shear used while eliminating Hermite levels
is a nonnegative power of `H_1`.  Its constant term is one; every positive
power has strictly positive coefficients, while the zeroth power is the
identity series.

## 2. Guard packet decomposition

The chart complement to the suspended page consists of the rational block
and the two exceptional level-one spines.  Note 1134 partitions it into

\[
 Q_0,\ldots,Q_{s-1},A,B,E_1,\ldots,E_{s-1},         \tag{4}
\]

with packet sizes

\[
 1,3,\ldots,2s-1,\quad2s,\quad3s,
 \quad2(s-1),\ldots,2.                              \tag{5}
\]

Note 1135 supplies an integer unit leading minor for every packet.  In its
fixed polynomial block the atomic determinants are all `-1`, and the
completed transition determinant is `(-1)^s`.

Note 1168 proves the required support statement: after the earlier packets
are eliminated, every positive Hermite-excess term lies in a strictly later
Ferrers block, except for one within-block shear.  That shear is a power of
`H_1` and is therefore unipotent by Section 1.

## 3. No cancellation at the least filtration degree

The remaining warning in Note 1168 was that several terms could occur at
the same least filtration degree.  After the fixed column reversal, every
such term is a path weight in the following composed planar network:

1. multiplication by `z`, `1+z`, and `2+z` gives the polynomial Pascal
   layers;
2. the reciprocal-factorial kernel gives the factorial Pascal layer of
   Note 1106;
3. multiplication by `H_1^m` gives a Toeplitz layer with strictly positive
   edge weights.

The first two layers are the network of Note 1243.  Adding the third
preserves planarity and nonnegative weights.  Lindstrom--Gessel--Viennot
therefore writes every least-degree minor as a sum of weights of
nonintersecting ordered path families with one fixed sorting sign.

The unit leading packet of Note 1135 supplies an explicit identity path
family.  Its weight is nonzero.  Hence the least-degree coefficient cannot
cancel.  This proves that an already constructed filtered packet lift
cannot lose its least coefficient by cancellation.  It does not prove
existence of that lift in the source quotient of Note 1146.

## 4. Finite source wall

Truncating at the source wall deletes paths that end later; it cannot
create a path with an earlier filtration label.  All nonterminal packets
retain the identity family from Section 3.  The only last boundary pair is
the deepest upper/lower arm packet in slope

\[
                         \alpha_*=-s^2+s+1.          \tag{6}
\]

Note 1265 computes its exact finite-wall block:

\[
 \begin{pmatrix}3s&3s+1\\1&1\end{pmatrix},
 \qquad\det=-1.                                    \tag{7}
\]

Thus the identity family also survives at the sole sharp endpoint.  This
removes the finite-Toeplitz warning in Section 6 of Note 1135 for the guard
minor used here.

## 5. Lift existence and guard contraction

Note 1274 constructs corrected packet lifts satisfying conditions (2)--(6)
of Note 1146.  Eliminating packets (4) and dividing the remaining suspended
block by `tw^2`, Sections 1--4 therefore show that the complete basis
transition is lower triangular with diagonal units.  For every admissible
`g`,

\[
 \boxed{R_{s,q}(2s+g)=R_{s-1,q}(g).}                \tag{8}
\]

At the row level the isomorphism sends the pivot flag by

\[
                         (Q,d)\longmapsto(Q+2,d+2), \tag{9}
\]

and its transition matrix is lower unitriangular.  This is the shifted-
pivot unitriangularity theorem requested in Note 1253.

The source-vector embeddings tested in Note 1253 do not realize this
isomorphism.  Their failure is compatible with the conditional row-
quotient theorem and shows that genuine Popov/radial corrections are
essential.

Note 1270 identifies correction existence with surjectivity of every local
obstruction map `beta_k`; Note 1274 proves that surjectivity by the split
Hermite--Koszul contraction and the sparse rational right inverse of Note
1273.  Thus (8) is unconditional.

## 6. Verification

```text
python tools/check-positive-hermite-shear.py --max-power 8 --degree 12
python tools/check-d2-transition-chart-block.py --max-s 8
python tools/check-peeling-terminal-embedding-modp.py \
  3:2:0 3:2:1 3:2:2 4:2:0 --prime 1000003
```

The first checker audits positivity/unipotence of the shear; the second
checks all atomic packet formulas; the third verifies every shifted pivot
label in the available original finite matrices.  The exact source-lift
construction is the back-substitution theorem of Note 1274.
