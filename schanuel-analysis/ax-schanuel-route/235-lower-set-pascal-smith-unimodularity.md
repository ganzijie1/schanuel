# Pascal moment matrices are integrally unitriangular

## 1. The multivariate Pascal matrix

For a finite subset `Gamma subset N^s`, define

```text
P_(alpha,nu)=product_(i=1)^s binom(nu_i,alpha_i),
alpha,nu in Gamma.                                         (1.1)
```

### THEOREM 1.1 -- UNIMODULARITY ON EVERY MATCHED SUBSET

Over `Z`, for every finite `Gamma` (not necessarily a lower set),

```text
det P=1,       SNF(P)=identity.                             (1.2)
```

### Proof

Choose any linear extension of the coordinatewise partial order on
`Gamma`.  The entry in (1.1) is zero unless `alpha<=nu`, and it is one when
`alpha=nu`.  Hence `P` is upper unitriangular.  Its determinant is one, so
it is unimodular and all Smith factors are one. QED.

When `Gamma` is a lower set, its inverse has the explicit incidence-algebra
formula

```text
product_i (-1)^(nu_i-alpha_i)binom(nu_i,alpha_i).           (1.3)
```

The lower-set hypothesis is useful for this closed inverse formula, but it
is not needed for determinant or Smith unimodularity.  Arbitrary Ferrers
holes are allowed as long as rows and columns have the same index subset.

## 2. Subspaces, rather than preselected submatrices

The terminal problem requires more than Theorem 1.1: it must show that the
same subset occurs automatically for an arbitrary kernel subspace.

Let `Omega={beta_1<...<beta_N}` be a linear extension and let `P` be any
upper unitriangular matrix in this order.  Define the reverse pivot of a
nonzero vector to be its largest nonzero coordinate.

### THEOREM 2.1 -- UNITRIANGULAR MAPS PRESERVE REVERSE PIVOTS

For every subspace `L subset K^Omega`, choose a reverse row-echelon basis.
Then `P(L)` has exactly the same pivot set as `L`, and the Plucker
coordinate on that pivot set is unchanged.

The statement holds integrally for saturated sublattices: `P` preserves
saturation and the primitive pivot Plucker coordinate up to its diagonal
units.

### Proof

If `v` has reverse pivot `beta_j`, upper triangularity gives

```text
(Pv)_(beta_j)=v_(beta_j),
(Pv)_(beta_k)=0 for k>j.                                  (2.1)
```

Thus the image of a reverse echelon basis has the same pivots and the same
pivot matrix.  This proves the Plucker assertion.  Over `Z`, an upper
unitriangular matrix is an ambient lattice automorphism at every prime, so
it commutes with saturation and preserves primitivity. QED.

## 3. Tensor divided-power confluence

The change from frequency powers to binomial/Newton coordinates and the
change from ordinary to divided additive derivatives are tensor products
of Pascal matrices.  They are upper unitriangular on the common tensor
index set.  Restoring the original bases introduces only:

1. the explicit coordinate factorials;
2. the fixed integral lattice of the direction cone; and
3. the normal divisor of note 228.

These are exactly the factors already recorded in notes 176, 221, and 234.

### COROLLARY 3.1 -- AUTOMATIC TERMINAL MATCHING

Assume the associated-graded terminal comparison of note 234 is written in
the common tensor Newton index set after the fixed Koszul contraction of
note 228.  Then every saturated terminal subspace has a
filtration-preserving bijection between its primitive source pivots and row
pivots.  Its matched pivot minor is a unit after the three explicit factors
above are removed.

### Proof

Order the tensor indices by a linear extension refining the terminal
filtration.  The tensor Pascal comparison is upper unitriangular, so
Theorem 2.1 gives the same source and row pivots.

If the comparison of a nonzero vector has all preterminal coordinates
zero, its reverse pivot cannot be preterminal: the restriction of an upper
unitriangular matrix to every initial flag is invertible.  Thus every pivot
lies in the terminal part.  The filtered gauges of notes 228 and 234 have
the same property after extracting their explicit diagonal contents. QED.

## 4. Consequence for the high-envelope target

### THEOREM 4.1 -- TERMINAL FERRERS MATCHING

There is a filtration-preserving bijection

```text
primitive terminal source pivot beta  <->  terminal row beta.          (4.1)
```

The selected index set need not itself be a lower set.  On that set the
comparison is `P_Gamma` times the fixed triangular gauges, and its primitive
pivot coordinate is unchanged.

Consequently the large individual Schur factors and their possible
cancellations in the one-direction expression of note 232 are coordinate
artifacts after directional polarization.  They contribute no intrinsic
Smith slope.  The remaining high-envelope arithmetic task is the primitive
source Plucker height of the global jet kernel, not terminal row allocation.

