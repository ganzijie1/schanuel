# T4 Euler-theta vector Minkowski no-go audit

Date: 2026-11-27

## 0. Verdict

A single rank-`(B+1)` vector-valued Minkowski/Siegel construction does not
make the transverse Euler packet cost one scalar archimedean condition.
It packages the conditions in one norm, but the small-ball volume still sees
all `B+1` complex dimensions.

Let `r_eff` be the complex rank of the vector observation on the actual
coefficient/certificate space, and write

```text
r_eff=N^(rho+o(1)),       epsilon=exp(-N^(v+o(1))).   (0.1)
```

The volume of a complex `r_eff`-ball is

```text
vol_C(B_r(epsilon))=pi^r epsilon^(2r)/r!.             (0.2)
```

Consequently the vector constraint contributes the same leading exponent as
`r_eff` independent complex scalar constraints.  In the active Roy convex
body its feasibility condition is

```text
rho+2v-1 < t0+t1.                                     (0.3)
```

For the complete Euler packet,

```text
rho=t1=3/5,       (t0,t1,u)=(6/5,3/5,27/20),
v < (1+t0)/2=11/10 < u=27/20.                         (0.4)
```

Thus a rank-`B+1` vector norm can reach at most exponent `11/10` by the
current Minkowski resource, short of the required Roy exponent by `1/4`.
At the desired `v=u`, the admissible effective-rank exponent is exactly

```text
rho < 1+t0+t1-2u=1/10.                                (0.5)
```

Fourier orthogonality, Parseval, Bombieri normalization and tensor notation
do not change (0.2).  They can make the constraint singular values equal and
remove conditioning loss; they cannot reduce the target rank.  A normalized
Fourier matrix is unitary, so its Jacobian is one.  The unnormalized integral
matrix has determinant magnitude `r^(r/2)`, but normalizing the target norm
or applying the inverse repays exactly that factor.

A relation quotient helps only if it satisfies a much stronger imbalance:
it must preserve enough coefficient variables while collapsing the Euler
observation rank.  If the quotient coefficient dimension has exponent
`ell_Q` and its effective Euler rank has exponent `rho_Q`, the exact
acceptance condition at `v=u` is

```text
ell_Q-rho_Q > 2u-1=17/10.                              (0.6)
```

The ambient pair gives `9/5-3/5=6/5`, and a fixed-degree monic reduction in
`W` gives `6/5-0=6/5`; both fail.  Removing the `W` modes removes the same
factor of source volume that was supposed to pay for their vector
constraints.  Moreover `E` does not descend through a generic fixed
relation ideal.

```text
ONE_VECTOR_NORM_COSTS_ONE_SCALAR_CONSTRAINT:          FALSE
COMPLEX_SMALL_BALL_EXPONENT:                          2*r_eff
FOURIER_NORMALIZED_SINGULAR_VALUES:                   ALL_ONE
PARSEVAL_SHARED_VOLUME_SAVING:                        NONE
FULL_EULER_VECTOR_MAX_SMALLNESS_EXPONENT:             11/10
REQUIRED_SMALLNESS_EXPONENT:                          27/20
REQUIRED_EFFECTIVE_RANK_AT_v_equals_u:                rho<1/10
SIMPLE_RELATION_QUOTIENT_IMPROVES_DIMENSION_MINUS_RANK: FALSE
INDEPENDENT_VECTOR_AUXILIARIES_BIND_TO_ONE_P:          FALSE
EULER_THETA_VECTOR_SUPPLIER_FROM_CURRENT_MINKOWSKI:    NOT_AVAILABLE
SCHANUEL_PROVED:                                      FALSE
```

## 1. Exact vector-valued convex-body volume

Let `A:C^L -> C^r` have rank `r` and nonzero singular values
`sigma_1,...,sigma_r`.  In singular coordinates, imposing

```text
||Ax||_2 <= epsilon                                   (1.1)
```

cuts the constrained real `2r` directions by the ellipsoid volume

```text
pi^r epsilon^(2r)/(r! product_i sigma_i^2).           (1.2)
```

For `m` independent vector observation blocks, both `r` and the logarithmic
smallness cost multiply by `m`.  Correlation can reduce this only by lowering
the rank of the combined map; writing correlated coordinates in one vector
does not do so.

Compare three common normalizations.

1. The product of `r` scalar discs of radius `epsilon` has volume
   `pi^r epsilon^(2r)`.
2. The Euclidean ball of the same radius has `1/r!` times this volume, so it
   is slightly **more** restrictive.
3. The RMS condition `||y||_2<=sqrt(r)epsilon` has ratio
   `r^r/r!` to the product discs.  Its logarithm is `O(r)`, whereas the main
   term is `2r N^v`.  It changes no power exponent.

This proves that `L2` aggregation cannot turn `r` exponentially small
coordinates into one exponentially small scalar cost.

## 2. Fourier, Bombieri and Parseval

For `r=B+1` and a primitive `r`-th root `zeta`, put

```text
F[a,j]=zeta^(aj),       0<=a,j<r.                     (2.1)
```

Then

```text
F^*F=rI,       |det F|^2=r^r.                         (2.2)
```

The normalized matrix `F/sqrt(r)` is unitary.  For the spectral vector
`c_j=W_0^jP_j(Z_0)` and the transverse rotation values `y=Fc`, Parseval is

```text
sum_a |y_a|^2=r sum_j |c_j|^2.                        (2.3)
```

Thus a vector norm gives an ideally conditioned equivalence between rotated
values and spectral components.  It does not make either side small.  A
Minkowski body requiring the left side to be exponentially small has the
same `2r` real small directions as one requiring the right side to be small.

Bombieri weights or symmetric-power orthogonal bases replace `F` by
unitaries and fixed diagonal weights.  Their determinant contributes a
basis/index term, not negative rank.  At best this removes a Vandermonde
conditioning penalty; it does not alter (0.3).

## 3. Active exponent calculation

The scalar Roy construction has coefficient-dimension exponent

```text
ell=t0+t1=9/5.                                        (3.1)
```

The standard complex convex-body count assigns a rank-`N^rho` family at
smallness exponent `v` an exceptional-codimension exponent

```text
rho+2v-1.                                             (3.2)
```

Requiring (3.2) below (3.1) gives (0.3).  Three cases are instructive.

```text
scalar output:       rho=0,   v<(1+t0+t1)/2=7/5;
full Euler vector:   rho=3/5, v<(1+t0)/2=11/10;
desired v=u:         rho<1/10.                        (3.3)
```

The scalar margin `7/5-27/20=1/20` is the ordinary Roy chamber.  The Euler
vector consumes the whole spectral factor and loses that chamber.

The `1/r!` ball factor, Fourier determinant and integral Pascal/Fourier
indices have logarithmic scale at most `O(r log r)=N^(3/5+o(1))`; they are
lower order and cannot repair the missing exponent `1/4` in (0.4).

## 4. Why independent vector auxiliaries do not solve the task

One may take `r` independent auxiliary polynomials.  This multiplies both
the coefficient variables and vector constraints by `r`, so the basic
Minkowski ratio can remain favorable.  But the resulting vector

```text
(P_0,...,P_(r-1))                                     (4.1)
```

is not

```text
(P,E P,...,E^(r-1)P)                                  (4.2)
```

for one polynomial `P`.  Enforcing the identities in (4.2) restricts the
source back to one copy of the coefficient lattice and restores the volume
cost (0.2).

The same issue appears in tensor form.  For a repeated block map
`I_r tensor A`, every singular value of `A` occurs `r` times and

```text
det((I_r tensor A)^*(I_r tensor A))
 =det(A^*A)^r.                                        (4.3)
```

Orthogonality prevents extra conditioning loss but gives no shared
determinant gain.  Restricting to rank-one tensors would bind the components,
but rank-one tensors form a nonlinear nonconvex set; Minkowski's lattice
theorem does not produce a nonzero integral point in that locus.

## 5. Relation-quotient criterion

Let `Q_N` be a predeclared rational/integral relation quotient used in the
auxiliary construction.  Denote

```text
dim Q_N=N^(ell_Q+o(1)),
rank(EulerObservation|Q_N)=N^(rho_Q+o(1)).             (5.1)
```

Repeating the volume calculation gives

```text
rho_Q+2v-1 < ell_Q.                                   (5.2)
```

At `v=u`, this is (0.6).  It is not enough to say that a fixed relation
reduces the Hilbert function.  A relation monic of fixed degree in `W`
typically changes

```text
(ell,rho)=(t0+t1,t1) -> (t0,0),                       (5.3)
```

leaving `ell-rho=t0=6/5`.  The required difference is `17/10`.

There is also an operator obstruction.  The Euler derivation descends to
`R/(f)` only if

```text
E(f) in (f).                                          (5.4)
```

For a generic fixed relation this fails; for example `f=W-Z` has
`E(f)=W`, nonzero modulo `f`.  Reducing `E(P)` by a chosen monic remainder
map is a presentation-dependent operator, not the intrinsic Euler action
used by the spectral selector.

A relation route can help only if it proves all of the following together:

1. a large source exponent `ell_Q` with `ell_Q-rho_Q>17/10`;
2. an `E`-stable quotient or a typed replacement operator;
3. survival of the same nonzero certificate and selector;
4. a based integral quotient with subcritical inverse height.

No current relation quotient has these properties.  In particular, an
ordinary curve quotient that reduces source and spectral ranks in parallel
does not improve the Minkowski inequality.

## 6. Exact status of a theta vector supplier

The volume no-go applies to constructions whose only resource is the
current coefficient lattice plus Minkowski/Siegel selection.  It does not
rule out a geometric vector bundle with extra symmetry and an independent
norm identity.  Such an object would need a theorem stronger than vector
packaging:

```text
EulerThetaVectorSupplier:
  geometric_rank       B+1;
  common_section       all components generated from the same P_N;
  equivariance         theta/level action realizes transverse W rotations
                       or Euler-Hasse operators;
  norm_identity        an external automorphic/geometric identity forces
                       the whole vector norm small without convex-body
                       volume epsilon^(2(B+1));
  finite_lattice       integral Fourier/Pascal model;
  relation_descent     E-stable same-certificate quotient;
  consumer             the rational two-direction selector;
  total_cost           o(N^u).
```

Parseval alone is not the required norm identity: it equates two norms but
does not bound either.  The inspected RH theta material supplies norm
identities for its own automorphic representations, not an equivariant map
from the Roy polynomial to this Euler bundle.  Therefore the supplier is not
constructed by one vector-valued Minkowski step.

## 7. Reproduction

Run

```text
python computations/check_t4_sixterm_euler_theta_vector_minkowski_nogo.py
```

The checker verifies complex-ball volume ratios, Fourier singular values and
Parseval, tensor determinant repetition, the active vector-smallness bounds,
and the relation-quotient dimension-minus-rank criterion.

