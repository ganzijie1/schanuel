# Bost slope inequality on the actual exponential-jet kernel

Date: 2026-11-28

## 0. Verdict

Let `E=Z^D` be the coefficient lattice, let `J_T:E->Z^T` be the
exponential-jet map, and put `F=ker J_T`.  Bost's filtered slope inequality
is directly applicable to the order filtration

```text
E=E_0 superset E_1 superset ... superset E_T=F,
E_h={P:ord_0 P(z,e^z)>=h}.                           (0.1)
```

Each graded piece `E_h/E_(h+1)` is observed by the `h`-th jet line.  The
result controls the Arakelov degree of `E/F`; the exact sequence

```text
0 -> F -> E -> im J_T -> 0                           (0.2)
```

then controls the average slope of `F`.  At the active parameters this is
the geometric form of the homogeneous Bombieri--Vaaler exponent

```text
2*(27/20)-(6/5+3/5)=9/10<1.                          (0.3)
```

It does not control the minimum slope of `F`, hence it does not prove the
last-successive-minimum bound needed for the marked affine class:

```text
lambda_d(K,F)<=1/(8 C d).                            (0.4)
```

The reason is structural, not terminological.  Every origin-jet observation
vanishes on `F`; the filtration (0.1) ends exactly where the unresolved
Harder--Narasimhan polygon of `F` begins.  An average degree permits one very
thin terminal quotient.

```text
BOST_FILTERED_SLOPE_APPLIES_TO_JET_FILTRATION:       TRUE
BOST_CONTROLS_DEGREE_OF_E_OVER_F:                    TRUE
BOST_RECOVERS_HOMOGENEOUS_HEIGHT_POWER:             9/10
BOST_AVERAGE_SLOPE_IMPLIES_LAST_MINIMUM:             FALSE
ORIGIN_JETS_SEPARATE_HN_QUOTIENTS_INSIDE_F:          FALSE
LOW_HEIGHT_DUAL_SPLITTING_CONSTRUCTED:               FALSE
ALL_QUOTIENT_SAME_MAP_EVALUATION_FAMILY:             OPEN
ACTIVE_LAMBDA_D_LE_1_OVER_8CD:                       OPEN
SCHANUEL_PROVED:                                     FALSE
```

## 1. The inequality that is actually available

For an injective morphism of adelically normed vector spaces
`phi:E_K -> G_K`, Bost's elementary slope inequality has the form

```text
mu_max(E) <= mu_max(G)+h(phi),                        (1.1)
```

with the usual normalized morphism height.  The filtered version applies
(1.1) to the first nonzero map on each associated graded piece and sums the
result with its rank multiplicity.  This is the standard slope method used
in transcendence proofs.

Primary references:

* E. Gaudron, *Effective linear forms in logarithms on abelian varieties*,
  Section 4.5, for the fundamental slope inequalities:
  <https://lmbp.uca.fr/~gaudron/art5.pdf>.
* E. Gaudron and G. Remond, *Minima, pentes et algebre tensorielle*, for
  comparison of adelic slopes and successive minima:
  <https://lmbp.uca.fr/~gaudron/art10.pdf>.

For (0.1), the `h`-th component is

```text
epsilon_h:E_h/E_(h+1) -> G_h,
epsilon_h(P)=(L^hP)(0,1).                            (1.2)
```

Rational full row rank of `J_T` makes these maps injective on their nonzero
rank-one graded pieces.  Their finite-place norms record the factorial and
Smith divisibility, while their infinite-place norms record the declared
jet normalization.  Thus this is a legitimate same-map use of the slope
method.

## 2. Why it stops at the average slope

Degree is additive in (0.2), including the finite torsion/index correction.
Consequently the filtered estimate for `im J_T` yields `deg(F)` and
`mu(F)=deg(F)/d`.  Minkowski/Bombieri--Vaaler converts this into a product
bound for the successive minima and hence one short nonzero vector.

No implication

```text
mu(F) large  =>  mu_min(F) large                     (2.1)
```

exists without semistability or a bound for every quotient.  The Euclidean
rank-two lattice with orthogonal basis lengths `exp(-M),exp(M)` has degree
and average slope zero for every `M`, while its last minimum is `exp(M)`.
This is the exact shape of the remaining risk.

The new Stirling-layer estimate for the gcd of all maximal minors improves
the total degree by a 2-primary term, but the audited bad-codimension
exponent remains `17/10`.  It therefore strengthens the average ledger
without proving (2.1).

## 3. Dualizing exposes the missing object

The target `mu_min(F)` is equivalent, up to the standard rank comparison
between slopes and minima, to controlling

```text
mu_max(F^vee)=-mu_min(F).                             (3.1)
```

Dualizing (0.2) gives a surjection `E^vee -> F^vee`, not an injection.
Bost's inequality (1.1) would become useful after constructing a rational
splitting

```text
s:F^vee -> E^vee.                                    (3.2)
```

But the height of the smallest such `s` is controlled by the primitive
Pluecker coordinates/right-inverse height of `J_T`.  Bounding that height is
equivalent to the hereditary quotient-slope problem already isolated by the
inhomogeneous Siegel and Stirling audits.  Invoking (1.1) after assuming a
small `s` would therefore be circular.

## 4. The noncircular Bost-style target

There are two legitimate ways forward.

1. Prove `F` is adelically semistable up to an `o(N)` slope error.  Then its
   average slope controls its minimum slope.
2. Construct a family of literal same-owner maps on `F` such that every
   nonzero Harder--Narasimhan quotient is detected by at least one map, with
   finite divisibility, Archimedean height, rank and denominator estimates
   all attached to that map.

The second option is the precise analogue of the general-position/all-quotient
part of the Rubinstein theta architecture.  For the present problem it may
be stated as:

```text
ActualKernelAllQuotientBost:
  for every saturated quotient Q of F_N,
  choose an actual coefficient/halo/theta observation phi_Q nonzero on Q;
  prove mu_max(target(phi_Q))+h(phi_Q)
        <= -log(8 C_N d_N)-omega(N);
  preserve the marked 2-primary class on the same maps.               (4.1)
```

No current report proves (4.1).  Bost's inequality is therefore part of the
correct compiler once (4.1) is supplied, but it is not itself that supplier.

