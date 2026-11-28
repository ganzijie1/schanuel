# Reverse Minkowski and the all-rank Schur-slope reduction

Date: 2026-11-28

## 0. Verdict

Let

```text
A=A_s in Z^(N by n),       N=floor(s^2/2),
S=ker_R(A),                Lambda=ker_Z(A),
k=dim S,                   P=I-A^t(AA^t)^(-1)A.
```

The finite endpoint-one and primitive conditions are already closed.  The
remaining affine rounding cost admits an all-rank reverse-Minkowski
formulation besides the shortest-dual-vector inequality `IJCS`.

For every nonzero primitive rank-`r` sublattice
`Gamma subset Lambda^*=P Z^n`, define its Euclidean covolume in its span.
The reverse Minkowski theorem gives

```text
mu_2(Lambda)
 <=10(log(k)+10)^(3/2)
   max_(0!=Gamma subset Lambda^*)
      sqrt(r) det(Gamma)^(-1/r).                    (0.1)
```

Consequently the uniform all-rank slope inequality

```text
sup_(0!=Gamma subset Lambda_s^*)
  -(1/rank Gamma) log det(Gamma)=o(s^2)             (0.2)
```

implies `log mu_infinity(Lambda_s)=o(s^2)`.  Together with
`log H_R(s)=o(s^2)`, it implies the required endpoint-one certificate bound
`log H_min(s)=o(s^2)`.

Every `Gamma` has a basis `Pz_1,...,Pz_r`; if `Z=(z_1 ... z_r)`, then

```text
det(Gamma)^2=det(Z^t P Z).                           (0.3)
```

Thus (0.2) is exactly a uniform lower bound for all primitive projected
Schur--Gram minors:

```text
inf_(primitive projected integer r-frames Z, 1<=r<=k)
 (1/(2r)) log det(Z^t P_s Z) >=-o(s^2).             (0.4)
```

This is a same-object target for the existing Smith/Gram and Fitting
ledgers.  The later rank-propagation theorem proves that it is asymptotically
equivalent to IJCS at the `s^2` scale: Minkowski's first theorem loses only
`(1/2)log r`, and the polar and Euclidean rank-one gauges differ by at most
`log s`.  No current theorem proves either equivalent condition for the jet
lattice.

```text
DUAL_LATTICE_EQUALS_PROJECTED_INTEGER_LATTICE:       PROVED
SUBLATTICE_COVOLUME_IS_PROJECTED_SCHUR_GRAM:          PROVED
REVERSE_MINKOWSKI_GIVES_ALL_RANK_COVERING_BOUND:      IMPORTED
ALL_RANK_SLOPE_BOUND_IMPLIES_SUBCRITICAL_COVERING:    PROVED
ALL_RANK_SLOPE_BOUND_EQUIVALENT_TO_IJCS_AT_S2_SCALE:  PROVED
TOTAL_GRAM_DETERMINANT_ALONE_SUFFICIENT:              FALSE
JET_ALL_RANK_SCHUR_SLOPE_BOUND:                       OPEN
SUBCRITICAL_ENDPOINT_HEIGHT_FROM_CDR_AND_SLOPE:       CONDITIONAL
SCHANUEL_PROVED:                                      FALSE
```

## 1. Exact projected lattice

Because `Lambda=ker_Z(A)` is primitive in `Z^n`, its Euclidean dual inside
`S` is

```text
Lambda^*=P Z^n.                                      (1.1)
```

Indeed, `Pz` pairs integrally with every element of `Lambda`.  Conversely,
an integral functional on the primitive subgroup `Lambda` extends to an
integral functional on `Z^n`, and orthogonal projection gives (1.1).

Let `Gamma subset Lambda^*` have rank `r`, and choose a lattice basis
`xi_i=Pz_i`.  Its Gram matrix is

```text
(<xi_i,xi_j>)_(i,j)
 =(z_i^t P^t P z_j)_(i,j)
 =Z^t P Z,                                           (1.2)
```

since `P=P^t=P^2`.  Taking the square root of the Gram determinant proves
(0.3).  The qualification "primitive projected frame" in (0.4) means that
the vectors `Pz_i` form a basis of a primitive sublattice of `Lambda^*`.
Arbitrary independent lifts may generate an index-`d` sublattice and then
multiply the covolume by `d`; this does not represent the normalized HN
slope of its saturation.

## 2. Reverse Minkowski closes the rounding implication

For a `k`-dimensional Euclidean lattice, Regev--Stephens-Davidowitz define
the determinant obstruction

```text
mu_det(Lambda)=max_(0!=Gamma subset Lambda^*)
 sqrt(rank Gamma) det(Gamma)^(-1/rank Gamma).         (2.1)
```

Their reverse Minkowski theorem implies (0.1).  Since
`||x||_infinity<=||x||_2`,

```text
mu_infinity(Lambda)<=mu_2(Lambda).                   (2.2)
```

Assume (0.2), uniformly over every rank.  Then

```text
log mu_det(Lambda_s)
 <=o(s^2)+(1/2)log k,
log mu_infinity(Lambda_s)=o(s^2).                    (2.3)
```

The exact affine rounding sandwich already proved for the endpoint fiber is

```text
H_min(s)<=H_R(s)+mu_infinity(Lambda_s).              (2.4)
```

Therefore (0.2) and `log H_R=o(s^2)` imply

```text
log H_min(s)=o(s^2).                                 (2.5)
```

Only the implication is new.  Reverse Minkowski does not supply (0.2).

## 3. Relation to HN slopes and the Smith--Gram ledger

The left side of (0.2) is the maximal normalized negative log-covolume of a
dual sublattice, hence the Euclidean version of the maximal HN slope of the
metrized dual lattice.  Gaudron's adelic slope formalism can include the
finite Smith metrics and the Archimedean Gram metric in one filtration.

For the present problem, that formalism is useful only if it yields the
literal same-object assertion

```text
for every primitive projected integer frame Z,
log det(Z^t P_s Z)>=-o(r s^2).                       (3.1)
```

The total determinant `det(Lambda_s^*)` controls only the full-rank term.
A Fibonacci-type one-dimensional sublattice can have exponentially small
covolume while the complementary directions compensate in the total
determinant.  Thus neither a total Gram determinant nor an average slope is
enough.

The existing Schur--Smith identity is structurally relevant: it computes
projected volumes divided by exact row-image indices.  To prove (3.1), that
identity must be made hereditary over every primitive exterior rank and
must bound both:

```text
finite part:  successive Fitting/Smith amplification;
real part:    normalized Schur-angle degeneration.
```

This explains why the corrected two-excess decomposition is the correct
input.  It does not yet give the required uniform all-rank estimate.

## 4. Comparison with IJCS

IJCS asks for a lower bound on the first polar minimum

```text
gamma_s=lambda_1(K_s^o,Lambda_s^*)>=exp(-o(s^2)),
K_s=S_s intersect B_infinity^n.                     (4.1)
```

Kannan--Lovasz then bounds the covering radius directly.  The all-rank
slope route instead uses Euclidean covering and the worst determinant over
all dual sublattices.  Polynomial norm-conversion factors are invisible at
the `o(s^2)` scale.

The later rank-propagation audit closes this comparison.  If
`ell_s=lambda_1(B_2,Lambda_s^*)`, then every rank-`r` sublattice satisfies

```text
det(Gamma)^(1/r)>=ell_s/sqrt(r),
ell_s<=gamma_s<=sqrt(n)ell_s,       n=s^2.           (4.2)
```

The first inequality is Minkowski's first theorem applied in the span of
`Gamma`; the second is the quotient `l1`-gauge comparison.  Therefore IJCS,
the Euclidean rank-one gap, and (0.2) are equivalent at the `o(s^2)` scale.
The all-rank form remains useful for matching HN/Fitting/Schur ledgers, but
it introduces no independent middle-rank inequality.  Proving only the full
determinant remains weaker than all three equivalent conditions.

## 5. Effect on the Schanuel assembly

Even (2.5) closes only the half-quadratic integral-height supplier.  It does
not create:

```text
UAR:  uniform actual-labelled realization;
DROC: an actual same-owner Roy-small normalized cocycle;
FC:   the complete filtered finite carry on the actual endpoint;
GG:   the complete typed actual weighted Gram comparison.
```

Thus the conditional total assembly remains

```text
FC + actual GG + UAR + (DROC or (FFB3+AEO)).         (5.1)
```

The new reduction can feed the height component of an actual realization;
it cannot replace the actual-label or same-object row attachment.

## 6. Reproduction

Run

```powershell
python computations/check_t4_h3_reverse_minkowski_schur_slope.py
```

The checker verifies on small exact rational projections that
`Lambda^*=P Z^n`, the projected-basis Gram identity, and the square-index
change between a sublattice and its saturation.  The reverse Minkowski
theorem itself is an imported theorem and is not computationally tested.

Primary references:

* O. Regev and N. Stephens-Davidowitz, *A Reverse Minkowski Theorem*,
  Ann. of Math. 199 (2024), 1--49, arXiv:1611.05979.
* R. Kannan and L. Lovasz, *Covering minima and lattice-point-free convex
  bodies*, Ann. of Math. 128 (1988), 577--602.
* W. Banaszczyk, *Inequalities for convex bodies and polar reciprocal
  lattices in R^n*, Discrete Comput. Geom. 13 (1995), 217--231.
* E. Gaudron, *Pentes des fibres vectoriels adeliques sur un corps global*,
  arXiv:math/0605408.
