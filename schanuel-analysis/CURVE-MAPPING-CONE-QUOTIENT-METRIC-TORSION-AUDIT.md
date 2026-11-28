# Curve mapping-cone quotient metric and torsion audit

## 1. Verdict

For a saturated exact sequence of Hermitian lattices, Arakelov slope theory
does allow the raw ambient metric to be replaced by the intrinsic orthogonal
quotient metric, with exact additivity of determinant-line degree.  The
finite-place correction is the torsion/index of the nonsaturated quotient.
Knudsen--Mumford determinants, Reidemeister torsion, Quillen metrics, and
analytic torsion provide compatible determinant-line languages.

They do **not**, in general, bound the height of an integral basis change.
That height is the finite-dimensional torsion/anomaly of the chosen
presentation.  Bismut--Gillet--Soule's anomaly formula computes a metric
change by Bott--Chern terms after a geometric realization is supplied; it
does not say that an arbitrary Macaulay presentation has small anomaly.

For the fixed monic curve

```text
G=V^2-U-1,
```

there is nevertheless a direct exact result.  In a total-degree cutoff `E`,
the relation lattice is an integral graph with an identity high-monomial
block.  It is saturated, so the integer basis-change/index cost is exactly
zero.  The full raw-to-normal determinant metric has cost
`(1/2)log det M`, but an adjacent determinant-line quotient costs only one
Schur complement and is

```text
O(E),
```

not rank times `O(E)`.  This proves the proposed adjacent cancellation for
the curve-reduction layer.  It does not yet control the separate,
`P`-dependent certificate/syzygy quotient of the Macaulay map.

## 2. Exact graph-quotient metric lemma

Let `L=Z^k`, `H=Z^h`, and let `R:H->L` be integral.  Put

```text
J(y)=(-Ry,y) in L direct_sum H,
A(x,y)=x+Ry,
M=A A^T=I+R R^T.                                  (1)
```

Then

```text
0 -> H --J--> L direct_sum H --A--> L -> 0         (2)
```

is split exact over `Z`: the `H`-component of `J` is the identity and the
`L`-component of `A` is the identity.  In particular, `J(H)` is saturated,
the Smith index is one, and no denominator or finite-place basis height is
introduced.

Give `L direct_sum H` its coefficient Euclidean metric.  The orthogonal
quotient norm on the normal coordinate `q in L_R` is

```text
||q||_quot^2
 = min_(x+Ry=q)(||x||^2+||y||^2)
 = q^T M^(-1)q.                                    (3)
```

Thus the quotient metric Gram matrix is `M^(-1)`.  Relative to the standard
normal-form metric, the full determinant-line anomaly is

```text
-0.5 log det M.                                    (4)
```

This is the finite-dimensional Reidemeister torsion of the graph
presentation, with the sign determined by determinant-line convention.

## 3. Adjacent Schur-complement cancellation

Delete target coordinate `i`, and write `M_hat_i` for the corresponding
principal submatrix.  The adjacent determinant quotient changes by

```text
0.5 log s_i,
s_i=det(M)/det(M_hat_i)=1/(M^(-1))_(i,i).           (5)
```

Equivalently, if `r_i` is row `i` of `R` and `R_hat_i` is `R` with that row
deleted, the matrix inversion lemma gives

```text
s_i=1+r_i (I+R_hat_i^T R_hat_i)^(-1) r_i^T.         (6)
```

Hence

```text
1 <= s_i <= 1+||r_i||_2^2 <= lambda_max(M).         (7)
```

For a general positive definite metric, the Schur complement lies between
`lambda_min(M)` and `lambda_max(M)`.  After removing a common scalar
normalization, its variation is at most `(1/2)log kappa(M)`.  In the present
graph metric, (6) is stronger and gives an absolute row-energy bound without
normalization.

Formula (5) is the sought standard quotient-norm/Schur-complement lemma.  It
explains why bounding the two determinant lines separately by `log det M`
loses an unnecessary rank factor.

## 4. Exact model for `G=V^2-U-1`

Use the total-degree filtration.  Let `F_E` have the monomial basis

```text
U^i V^j,  i+j<=E.
```

Let the normal basis `L_E` be

```text
U^k       (0<=k<=E),
U^k V     (0<=k<=E-1),                            (8)
```

and let `H_E` be the remaining monomials with `j>=2`.  For
`j=2q+epsilon`, monic reduction is

```text
U^i V^j
 =U^i(U+1)^q V^epsilon
 =sum_(l=0)^q binom(q,l)U^(i+l)V^epsilon.          (9)
```

Let `R_E:H_E->L_E` be the integral matrix in (9).  The graph construction
of Section 2 identifies

```text
F_E/(G relations)=L_E                                (10)
```

integrally, not just rationally.  Thus:

```text
finite Smith/index loss: 0,
normal-form denominators: none,
quotient metric: (I+R_E R_E^T)^(-1).                (11)
```

The exact Frobenius energy is

```text
||R_E||_F^2
 =sum_(j=2)^E (E-j+1) binom(2 floor(j/2),floor(j/2)), (12)
```

because `sum_l binom(q,l)^2=binom(2q,q)`.  Since

```text
h_E=#H_E=E(E-1)/2,
binom(2q,q)<=4^q,
```

we get

```text
kappa(M_E)
 <=lambda_max(M_E)
 <=1+||R_E||_F^2
 <=1+h_E 4^floor(E/2),                            (13)

log kappa(M_E)<=E log 2+O(log(E+1)).               (14)
```

Combining (5)--(7) and (14), every adjacent deletion has anomaly

```text
0<=0.5 log s_i<=0.5 E log 2+O(log(E+1)).            (15)
```

This is `O(E)`.  If the curve multiplier cutoff is `E=O_G(A)`, its Roy
exponent is `1.2`, below `u=1.3`.

The same argument extends to any fixed polynomial monic in `V`: the normal
form recurrence has an integral identity high block, and its operator norm
grows at most exponentially in `E` with a constant depending on `G`.
Therefore `log kappa=O_G(E)` and adjacent metric anomaly is `O_G(E)`.

## 5. Arakelov slopes and orthogonal quotients

Bost's Hermitian slope formalism equips saturated subobjects with restricted
metrics and quotients with orthogonal quotient metrics.  For an admissible
short exact sequence, arithmetic determinant degree is additive.  For a
nonsaturated quotient, the torsion length is added separately.  This exactly
matches (2)--(3): the monic graph sequence is saturated and admissible, so
there is no hidden finite-place term.

Primary sources:

- [Bost--Kunnemann, *Hermitian vector bundles and extension groups on
  arithmetic schemes. I. Geometry of numbers*](https://arxiv.org/abs/math/0701343),
  especially admissible extensions and degree additivity.
- [Bost--Chen, *Concerning the semistability of tensor products in
  Arakelov geometry*](https://webusers.imj-prg.fr/~huayi.chen/Recherche/bost_chen.pdf),
  for the Hermitian slope formalism.

The general slope inequality can transport a known operator-norm estimate
through an injection or quotient.  It does not manufacture (15) from ranks
alone.  Here (15) supplies the missing height of the fixed curve-reduction
map explicitly.

### 5.1 Exact match with the monic Macaulay cone

The local theorem in `MONIC-CONE-ADJACENT-METRIC-SCHUR-BOUND.md` has,
after integral triangular elimination, the block form

```text
C=[QX  0; X_H  I].                                  (16)
```

This is the transpose/dual presentation of the graph sequence in Section 2.
Eliminating the high target block equips the low source columns with the
orthogonal quotient metric

```text
W=(I+X_H^T X_H)^(-1).                               (17)
```

The identity block makes the integral sequence saturated.  Its Arakelov
interpretation is therefore literal: finite degree is unchanged because the
Smith determinantal divisors agree, the archimedean metric is the orthogonal
quotient metric (17), and total degree is additive in the admissible exact
sequence.  No further analytic-torsion correction is missing at this
finite-dimensional step.

### 5.2 Metric stability of adjacent primitive quotients

Let `Q` have full row rank, let `Q_+` delete one row, and suppose positive
column metrics satisfy

```text
alpha W_1 <= W_2 <= beta W_1.                       (18)
```

The distance-to-row-span formula for adjacent Gram determinants gives

```text
sqrt(alpha/beta)
 <= covol_adj(Q,W_2)/covol_adj(Q,W_1)
 <= sqrt(beta/alpha).                               (19)
```

Primitive Smith normalization is independent of the archimedean metric and
cancels from (19).  Hence changing metric costs at most

```text
0.5 log(beta/alpha)                                 (20)
```

once, not once per row.  For (17), take
`alpha=1/(1+||X_H||_2^2)` and `beta=1`, which is exactly the local monic-cone
bound.

This strengthens the intrinsic formulation: the missing primitive estimate
may be proved in any convenient `L^2`, Bergman, balanced, or
Quillen-compatible column metric whose logarithmic condition number relative
to the coefficient metric is `o(N^u)`.  The adjacent theorem transfers it at
a one-time condition-number cost.  Arakelov theory does not itself prove the
intrinsic estimate, but it makes that estimate robust under subcritical
metric replacement.

## 6. Determinant of cohomology and Quillen anomaly

Knudsen--Mumford provide canonical determinant lines and multiplicativity
for exact sequences/perfect complexes.  This replaces a mapping cone by its
cohomology determinant algebraically, but it carries no metric estimate.

Primary source: [Knudsen--Mumford, *The projectivity of the moduli space of
stable curves I: preliminaries on det and Div*](https://www.dam.brown.edu/people/mumford/alg_geom/papers/1976b--DetDiv%2BKnudsenSequel-GT.pdf).

Bismut--Gillet--Soule identify the analytic and algebraic determinant bundles,
define Quillen metrics, prove multiplicativity properties, and give anomaly
formulas under changes of the fiber and bundle metrics.  These results can
globalize (4) once the finite complex is realized as a geometric direct-image
complex.  The anomaly is a Bott--Chern integral; without a bound for the
metric comparison it is a reformulation of the needed estimate.

Primary source: [Bismut--Gillet--Soule, *Analytic torsion and holomorphic
determinant bundles III: Quillen metrics on holomorphic determinants*](https://www.imo.universite-paris-saclay.fr/~jean-michel.bismut/Bismut/1988b.pdf).

For the fixed monic reduction, the explicit graph calculation already gives
a sharper and assumption-free finite-dimensional comparison.  Quillen theory
is useful for global compatibility, not needed to prove (15).

## 7. Arithmetic Riemann--Roch and Hilbert--Samuel

Arithmetic Riemann--Roch computes the arithmetic first Chern class/degree of
the determinant of cohomology with Quillen metric from arithmetic
intersection data.  Arithmetic Hilbert--Samuel controls the bulk asymptotics
of spaces of sections of high powers.

Primary sources:

- [Gillet--Soule, *An arithmetic Riemann--Roch theorem*](https://doi.org/10.1007/BF01231343).
- [Zhang, *Positive line bundles on arithmetic varieties*](https://archive.ymsc.tsinghua.edu.cn/pacm_download/355/9113-plav.pdf).

They support the expectation that adjacent powers leave a boundary-scale
term after leading Hilbert polynomial terms cancel.  But they apply to a
geometric determinant of cohomology with specified metrics.  They do not
bound the presentation map from raw monomials to a primitive integer
Macaulay basis.  The graph/Schur lemma is the required comparison for the
fixed `G` relation.

## 8. Reidemeister and analytic torsion

Reidemeister torsion records the basis-dependent determinant of a finite
acyclic complex and is multiplicative under exact sequences.  In the graph
complex its metric value is exactly (4), and the adjacent relative torsion is
(5).  It names the invariant but does not bound it; the binomial reduction
matrix supplies the bound.

Ray--Singer analytic torsion is the spectral counterpart for elliptic
complexes, and the Cheeger--Muller/Bismut--Zhang theorem compares analytic
and Reidemeister torsion in its geometric setting.  This comparison cannot
be applied to an arbitrary coefficient Macaulay cone without constructing a
corresponding geometric/elliptic complex.

Primary sources:

- [Milnor, *Whitehead torsion*](https://webhomes.maths.ed.ac.uk/~v1ranick/papers/milnorwh.pdf).
- [Ray--Singer, *R-torsion and the Laplacian on Riemannian manifolds*](https://www.ms.uky.edu/~hislop/papers/ray-singer1.pdf).
- [Bismut--Zhang, *An extension of a theorem by Cheeger and Muller*](https://www.numdam.org/item/AST_1992__205__7_0/).

Bismut--Vasserot's high-power result gives the natural curve-scale analytic
torsion `O(E log E)` after such a positive-line-bundle realization.  It is
subcritical here, but it does not control the separate finite-dimensional
angle between a `P`-dependent constant row and the Macaulay syzygy space.

Primary source: [Bismut--Vasserot, *The asymptotics of the Ray--Singer
analytic torsion associated with high powers of a positive line bundle*](https://cds.cern.ch/record/192838/).

## 9. What this closes and what remains open

The fixed-curve reduction layer now has a complete metric and integral
answer:

```text
raw monomial lattice -> intrinsic curve normal lattice:
  saturated over Z,
  no denominator/index loss,
  full torsion 0.5 log det M_E,
  adjacent torsion at most O(E).
```

This prevents an erroneous `rank * E` charge when passing between raw and
intrinsic curve metrics.

It does not prove the certificate bound.  After curve reduction, the
Macaulay matrix still depends on `P`.  The remaining anomaly is the adjacent
primitive-Plucker/Schur angle between its constant row and nonconstant row
space.  General Arakelov, Quillen, Hilbert--Samuel, or analytic-torsion
theorems do not bound that angle.  A proof must still use the growing orbit,
basepoint freeness, or the common Krylov structure.

The strongest legitimate analytic route is conditional but now avoids the
rank multiplier:

1. choose a canonical intrinsic metric in which determinant-of-cohomology
   or torsion methods estimate the adjacent line;
2. prove its comparison with the coefficient metric has
   `log kappa=o(N^u)`;
3. apply (19)--(20) to transfer the adjacent primitive estimate;
4. control the unchanged finite Smith divisor using the integral orbit
   structure.

Steps 1--3 no longer pay rank times metric height.  Step 4 and the intrinsic
adjacent determinant estimate remain open and do not follow from a Quillen
anomaly formula alone.

## 10. Reproducibility

Run

```text
python computations/check_curve_monic_quotient_metric.py
```

The checker constructs the exact integral reduction matrix, verifies the
binomial Frobenius formula, the graph identities, all adjacent determinant
Schur complements, and the condition-number upper bound using integer and
rational arithmetic only.
