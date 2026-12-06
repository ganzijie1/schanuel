# The contracted Ferrers survivors have distinct terminal pivots

Status: theorem for every cutoff before the first finite-source crossing.
The map from the contracted two-chart Ferrers cokernel to the actual Hermite
relation space is injective in all degrees.  Hence the comparison left open
in Note 1020 can fail only by lack of surjectivity; it has no hidden kernel.

## 1. The surviving columns

Put `B=2L+1`.  After the unit Schur contraction of Notes 1015--1017, the
lower-chart survivor at height `H` is

```text
G_H=P(D)^r(H) [s^H](1+sz)^u(H) T(s,z),             (1.1)
```

with the exceptional low-layer section recorded in Note 1017 and the
interior section

```text
u(H)=H-1-2 floor((H-1)/3)                         (H>=4). (1.2)
```

At cutoff `T`, retain the shift `q` exactly when

```text
R=q+B r(H)<T.                                      (1.3)
```

For `T<=Q_L`, Theorem 2.1 of the terminal-attachment note says that every
such survivor is interior: no capped right-wall state occurs.

## 2. The endpoint pivot

Because `P` is monic of degree `B`, the shifted column `(H,q,-)` has highest
radial row

```text
(R,n_-)=(q+B r(H), H-L-R).                         (2.1)
```

Its coefficient is nonzero.  In ordinary derivative normalization it is a
factorial ratio; after the divided-row normalization it is one.  Reflection
gives the upper endpoint

```text
(R,n_+)=(q+B r(H), L+R-H)= (R,-n_-).               (2.2)
```

### Theorem 2.1 -- distinct-pivot faithfulness

All retained lower and upper survivor columns are linearly independent over
characteristic zero.

### Proof

Order columns by decreasing endpoint order `R`.  A column with smaller
endpoint has no support in radial order `R`, so it cannot affect the first
elimination step.  Among lower columns with fixed `R`, equality of endpoint
labels gives

```text
H-L-R=H'-L-R,
```

hence `H=H'`; equation (1.3) then gives `q=q'`.  Thus each lower column has
a distinct endpoint pivot.  The same argument applies to the upper chart.

It remains to separate the charts.  Every active survivor satisfies
`H<L+R`: indeed `R>=B r(H)`, while direct substitution in the three formulas
of Note 1017 gives `H<=2r(H)` for the low layers and
`H<=3r(H)/2+1` thereafter; since `B>=3`, the strict inequality follows.
Therefore `n_-<0<n_+`, so no lower endpoint equals an upper endpoint.

Descending in `R` now gives a triangular matrix with nonzero diagonal.
All coefficients are rational, so the argument is in characteristic zero.
QED.

## 3. Exact generator count

The survivor multiplicities in one chart are

```text
r=1:             two survivors,
r>=2 even:       one survivor,
r>=3 odd:        two survivors.                  (3.1)
```

After reflection, the number retained at cutoff `T` is

```text
N_L(T)=4 max(T-B,0)
      +2 sum_(r>=2) max(T-rB,0)
      +2 sum_(r>=3, r odd) max(T-rB,0).           (3.2)
```

This is exactly the integrated `4,2` series of the abstract boundary model.
Unlike the old odd-only representatives, these are the actual Schur
survivors after all even propagation columns have participated in the edge
elimination.

## 4. Consequence for the pullback comparison

The Ferrers edge differential is injective and its cokernel is freely
represented by the survivors.  Theorem 2.1 says that their images in the
actual row-relation space are independent.  Hence

```text
coker(delta_F) -> Rel_T                              (4.1)
```

is injective for every `T<=Q_L`.  Combining with the constrained overlap
block of Note 1020, the completed source-to-pullback chain map is injective
on homology.

The only remaining comparison statement is surjectivity of (4.1), or
equivalently the upper bound

```text
dim Rel_T <= N_L(T).                                (4.2)
```

The unique-pivot theorem does not prove (4.2).  It does prove that no later
construction may attribute a failure to dependencies among the contracted
Ferrers survivors.

## 5. Verification

Run

```text
python tools/check-contracted-ferrers-terminal-pivots.py
```

The checker verifies the three residue-class formulas, cap exclusion,
distinct endpoint labels, chart separation, and the count (3.2) at the
critical and last preterminal cutoffs for all `1<=L<=200`.  It enumerates
every retained shift through `L=12` and the two endpoints plus midpoint of
each shift interval thereafter; the uniform proof above, not this finite
enumeration, establishes the theorem.
