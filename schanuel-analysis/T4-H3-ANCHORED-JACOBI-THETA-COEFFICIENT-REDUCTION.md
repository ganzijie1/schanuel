# Anchored Jacobi-theta coefficient reduction for the endpoint coset

Date: 2026-11-28

## 0. Verdict

The global IJCS/covering-radius route is false, but the endpoint fiber has an
exact phase-specific theta formulation that does not require worst-phase
covering.  Let

```text
A in Z^(N by n),       A c_0=-b,
S=ker_R A,             Lambda=ker_Z A,
P=orthogonal projection onto S,
c_*= -A^t(AA^t)^(-1)b, delta=P c_0=c_0-c_*.
```

Then the least Euclidean endpoint-one certificate satisfies the exact
orthogonal decomposition

```text
H_(2,min)^2=||c_*||_2^2+dist_2(delta,Lambda)^2.      (0.1)
```

Form the augmented lattice

```text
Lambda^+={(c,d) in Z^(n+1):A c+d b=0}.              (0.2)
```

Its Jacobi theta series, graded by the endpoint multiplier `d`, has first
Fourier coefficient

```text
[zeta^1] J_(Lambda^+)(t,zeta)
 =exp(-pi t(1+||c_*||_2^2)) Theta_delta(t),          (0.3)
Theta_delta(t)=sum_(lambda in Lambda)
                 exp(-pi t||delta+lambda||_2^2).    (0.4)
```

Poisson summation gives the exact phase expansion

```text
Theta_delta(t)
 =t^(-k/2)/det(Lambda)
  sum_(xi in Lambda^*) exp(-pi||xi||_2^2/t)
                        exp(2pi i<xi,delta>).        (0.5)
```

Thus the short dual vectors that destroy IJCS enter with the actual endpoint
character, not with absolute values.  They may reinforce, cancel, or be
nearly phase-trivial.  Replacing (0.5) by the absolute dual theta series
returns to the false global smoothing condition and loses the essential
endpoint information.

The new sufficient supplier is an `AnchoredJacobiThetaCoefficientSupplier`:
prove directly that the coefficient in (0.3) has more mass than can be
carried by vectors outside radius `exp(o(s^2))`.  This is exact and tailored
to the endpoint coset, but the needed asymptotic lower bound remains open.

```text
ENDPOINT_ORTHOGONAL_CVP_DECOMPOSITION:                PROVED
AUGMENTED_KERNEL_JACOBI_GRADING:                      PROVED
ENDPOINT_ONE_EQUALS_FIRST_THETA_COEFFICIENT:           PROVED
PHASED_DUAL_POISSON_FORMULA:                          PROVED
PACKING_TAIL_CERTIFICATE_CRITERION:                    PROVED
ABSOLUTE_DUAL_THETA_REDUCTION_VALID_HERE:              FALSE
ANCHORED_THETA_SUBCRITICAL_RADIUS:                     OPEN
ENDPOINT_HEIGHT_LITTLE_O_S2:                          OPEN
SCHANUEL_PROVED:                                      FALSE
```

## 1. Exact phase-specific closest-vector problem

The vector `c_*` is the minimum-Euclidean-norm real solution of `A c=-b`.
Every integral endpoint-one certificate is uniquely

```text
c=c_0+lambda=c_*+(delta+lambda),   lambda in Lambda. (1.1)
```

The first summand belongs to `row_R(A)` and the second to `S`, so they are
orthogonal.  Taking the minimum proves (0.1).  The infinity and Euclidean
heights differ only by `sqrt(n)`, which is negligible on the `s^2` logarithmic
scale.  Also `||c_*||_2<=sqrt(n)H_R(s)`, so CDR still controls the real
summand.  The replacement for AAC is precisely the single phase
`dist_2(delta,Lambda)`, not `mu_2(Lambda)`.

The phase is intrinsic.  Replacing `c_0` by `c_0+lambda_0` changes `delta`
by a lattice vector and leaves both the distance and every character
`exp(2pi i<xi,delta>)` unchanged.

## 2. Endpoint grading and multilevel theta

Projection `(c,d)->d` maps `Lambda^+` onto `Z` because endpoint multiplier
one is already proved.  Its kernel is `Lambda x {0}`.  The fiber of grade
`d` is

```text
(d c_0+Lambda,d).
```

For the Jacobi variable `zeta=exp(2pi i u)`, define

```text
J_(Lambda^+)(t,zeta)
 =sum_((c,d) in Lambda^+)
    exp(-pi t(||c||_2^2+d^2)) zeta^d.               (2.1)
```

Using the orthogonal decomposition

```text
d c_0+lambda=d c_*+(d delta+lambda)                 (2.2)
```

gives the full graded identity

```text
[zeta^d]J
 =exp(-pi t d^2(1+||c_*||_2^2))
  sum_(lambda in Lambda)
      exp(-pi t||d delta+lambda||_2^2).              (2.3)
```

Equation (0.3) is the grade-one case.  Higher grades are genuine theta
levels for endpoint multiplicity, but the desired primitive owner is read
without division from grade one.  This realizes the useful part of a
multilevel theta lift on the literal affine endpoint object.

## 3. Phased Poisson formula

Apply Poisson summation in the `k=dim S` dimensional Euclidean space.  With
`det(Lambda)` denoting geometric covolume,

```text
Theta_delta(t)
 =t^(-k/2)/det(Lambda)
  sum_(xi in Lambda^*)
   exp(-pi||xi||_2^2/t) exp(2pi i<xi,delta>).        (3.1)
```

Pairing `xi` and `-xi` makes the right side real:

```text
1+2 sum_(xi modulo +/-)
 exp(-pi||xi||_2^2/t) cos(2pi<xi,delta>).            (3.2)
```

The IJCS no-go constructs very short `xi`; it says nothing about the cosine
in (3.2).  In the exact small cases `s=3,4,5`, the shortest dual vector has
phase distance to `Z` respectively

```text
7/33,
155687321/27663334769,
22298948442498857449/41078723073802501648160.        (3.3)
```

The last two phases shrink together with the dual length.  This finite
ledger is diagnostic only; it does not prove the required asymptotic theta
lower bound.

## 4. A rigorous theta-mass-to-radius criterion

Because `Lambda subset Z^n`, distinct lattice points have Euclidean distance
at least one.  The radius-`1/2` balls around points of any coset are disjoint.
Volume comparison therefore gives

```text
# {x in delta+Lambda:||x||_2<q+1}<=(2q+3)^k.        (4.1)
```

Define the explicit tail majorant

```text
Tail_k(t,R)=sum_(q=floor(R))^infinity
              (2q+3)^k exp(-pi t q^2).              (4.2)
```

If

```text
Theta_delta(t)>Tail_k(t,R),                          (4.3)
```

then some point of `delta+Lambda` has norm below `R`; otherwise shelling by
integer radii and (4.1) would bound the whole theta mass by (4.2).  Combining
(4.3), (0.5), and `R=exp(o(s^2))` is a sufficient phase-specific replacement
for IJCS.

The criterion deliberately retains the signed character sum in (0.5).
Bounding it below by `1-sum_(xi!=0)|...|` is the usual smoothing-parameter
argument and is impossible at a subcritical scale after the minor-ratio
no-go.  A successful proof must exploit the endpoint phases, a quotient
factorization, or a direct primal estimate of the grade-one theta mass.

## 5. New research interfaces

Three approaches now have the correct type:

1. **Relative theta factorization.**  Factor the common short-dual directions
   of `Lambda` and `Lambda^+`; prove that their contribution cancels from the
   grade-one quotient rather than bounding them absolutely.
2. **Endpoint-character analysis.**  Use
   `delta=P c_0` and `c_*=-A^t(AA^t)^(-1)b` to estimate the phases of the
   structured short dual vectors produced by confluent minors.
3. **Primal theta construction.**  Directly lower-bound the mass of
   endpoint-one certificates inside a subcritical ball, possibly through a
   simultaneous-prime Newton basis.

This theta framework does not yet close H3.  It replaces a disproved global
inequality with an exact same-coset statement on which cancellation and
multilevel endpoint multiplicity are visible.

## 6. Reproduction

Run

```powershell
python computations/check_t4_h3_anchored_jacobi_theta_coefficient.py
```

The checker verifies the orthogonal decomposition, grade-one theta identity,
Poisson phases in a toy lattice, the packing bound in dimension one, and the
exact small-`s` phase ledger through `s=4`.
