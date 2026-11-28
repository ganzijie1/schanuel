# Affine grade-one fiber: discrete convex and lattice-tool audit

Date: 2026-11-28

## 0. Target and verdict

For

```text
m=N=floor(s^2/2),       n=s^2,       d=n-m,
(A_s)_(h;(j,r))=(h)_r j^(h-r),       (b_s)_h=s^h,
```

the target is an integral point in the specified affine fiber

```text
C_s={c in Z^n:A_s c=-b_s}
```

with `log ||c||_infinity=o(s^2)`.  Equivalently, in
`ker_Z[A_s b_s]` one needs a vector whose last coordinate is exactly one.

None of the surveyed general theorems proves this.  The distinction is
structural:

```text
short homogeneous vector/basis  !=  short vector in a fixed affine fiber,
small rounding discrepancy       !=  exact equality A_s c=-b_s,
CVP approximation                !=  an absolute upper bound for CVP distance.
```

The strongest useful external interface is Reis--Rothvoss subspace flatness:
it converts bounds for every quotient determinant into a covering bound with
only a polylogarithmic dimensional loss.  For the present matrix, however, the
two-confluent-minor audit already disproves the required phase-blind all-rank
premise at the `o(s^2)` scale.  It cannot bound this one distinguished phase.

LLL remains directly useful for finding and certifying small cases.  The
verified `s<=10` grade-one vectors are genuine evidence, but lattice reduction
does not turn that table into a uniform subquadratic theorem.

```text
BOMBIERI_VAALER_CONTROLS_GRADE_ONE: FALSE
GENERAL_INHOMOGENEOUS_SIEGEL_IS_SUBQUADRATIC: FALSE
GLOBAL_GEOMETRY_OF_NUMBERS_ROUTE: FALSE_BY_EXISTING_MINOR_NOGO
LLL_BKZ_PROVES_ABSOLUTE_GRADE_ONE_BOUND: FALSE
DISCREPANCY_PRESERVES_EXACT_AFFINE_FIBER: FALSE
GENERAL_IP_PROXIMITY_IS_SUBQUADRATIC: FALSE
STRUCTURED_PHASE_SENSITIVE_CVP_ROUTE: OPEN
SCHANUEL_PROVED: FALSE
```

## 1. A generic anchored no-go

Let `F_k` be the Fibonacci numbers.  The equation

```text
F_k x+F_(k-1)y=1                                  (1.1)
```

has least sup norm of order `F_k`; Cassini identities give a solution of
height `F_(k-2)`, and all solutions differ by
`(F_(k-1),-F_k)`.  Append arbitrarily many zero columns.  The homogeneous
kernel then contains arbitrarily many unit coordinate vectors, while every
grade-one solution of (1.1) remains exponentially large in `k`.

In augmented form, the lattice

```text
ker_Z [F_k  F_(k-1)  0 ... 0  -1]
```

has many short grade-zero vectors, but its slice `last coordinate=1` is far
away.  Therefore no theorem based only on rank, nullity, row height, a product
of early successive minima, or existence of many short kernel vectors can
give a subquadratic anchored bound.  It must exploit the full confluent
structure and the specific endpoint character.

## 2. Bombieri--Vaaler and inhomogeneous Siegel lemmas

Bombieri--Vaaler gives `d` independent vectors in `ker_Z A` with

```text
product_i ||v_i||_infinity
 <=sqrt(det(A A^t))/gcd(maximal minors of A).       (2.1)
```

This is the sharp homogeneous statement.  Applied to `[A_s b_s]`, it may
return only vectors with last coordinate zero, or vectors with last coordinate
`q!=1`.  Dividing by `q` destroys integrality.  Integral solvability says that
the gcd of all last coordinates in the saturated augmented kernel is one; it
does not say a short basis vector owns that coordinate.

General small-solution theorems for `Ac=b`, such as
Borosh--Flahive--Rubin--Treybig, instead bound a solution by the largest
maximal minor of `[A b]`.  They genuinely see the anchor, but pay the whole
augmented determinant.

For the literal matrix,

```text
log max |(A_s)_(h;(j,r))| = O(s^2 log s),
m=Theta(s^2).
```

Hadamard therefore gives only

```text
log Delta([A_s b_s])=O(s^4 log s),                 (2.2)
```

far worse than the already known structured `O(s^2)` CRT construction.
Thus the off-the-shelf inhomogeneous theorem is not merely slightly too weak;
it loses two powers at the determinant-aggregation step.

## 3. Geometry of numbers and discrete convex geometry

Choose a real solution `c_*` and put `Lambda_s=ker_Z A_s`.  Then

```text
min_(c in C_s)||c-c_*|| = dist(-c_*+C_s,Lambda_s). (3.1)
```

Minkowski's second theorem controls a product of successive minima, whereas
(3.1) needs the last minimum or a covering radius.  Banaszczyk transference
turns a covering upper bound into a lower bound for the shortest dual vector;
the project already has explicit very short dual directions from confluent
minor ratios.  Hence the phase-blind dual route is unavailable.

Kannan--Lovasz covering minima and the modern Reis--Rothvoss subspace-flatness
theorem are sharper.  The latter gives, schematically,

```text
mu(Lambda,K)<=polylog(d) * mu_KL(Lambda,K),         (3.2)
```

where `mu_KL` is the worst volume obstruction over all lattice quotients.
At logarithmic scale the polylogarithmic factor is harmless.  But bounding
`mu_KL` is exactly an all-quotient determinant/slope assertion.  The existing
two-confluent-minor no-go shows that assertion is false at `o(s^2)` for the
literal kernel.  Formula (3.2) remains valid but cannot be specialized to the
desired estimate.

The October 2026 theorem of Letwin--Reis--Rothvoss improves this interface:
after normalizing so that every sublattice `Gamma` of the dual satisfies
`det Gamma>=1`, it constructs a strongly log-concave fundamental-domain
measure and proves

```text
mu(Lambda,K)<=sqrt(2e/pi) E||G||_K.                 (3.3)
```

It yields an `O(log^(3/2)d)` subspace-flatness factor.  This still does not
bypass the obstruction: the hypothesis is precisely a uniform determinant
lower bound for **all dual sublattices**.  Rescaling enough to make it true is
governed by the bad quotient determinant already exposed by the confluent
minor no-go.  The theorem is a sharper conditional converter, not an anchored
grade-one estimate.

Flatness theorems also answer whether a convex body contains some lattice
point after branching in a thin direction.  They do not single out the fixed
endpoint translate more cheaply than its quotient-width data.  Blichfeldt or
average-shift arguments likewise do not control this prescribed shift.

## 4. LLL, BKZ and slide reduction

LLL plus Babai nearest plane returns a lattice point within a factor
`2^(d/2)` of the closest one.  Here `d=Theta(s^2)`, so the logarithm of this
factor is `Theta(s^2)`, already critical.

Block reduction improves the approximation factor.  With a growing block
size, BKZ/slide reduction can make the logarithm of the approximation factor
`o(d)`.  This is algorithmically relevant but logically insufficient:

```text
output distance <= approximation factor * H_min(s). (4.1)
```

It approximates the unknown quantity that must be bounded; it does not give
an absolute upper bound for it.  Combining (4.1) with the known
`H_min<=exp(O(s^2))` retains the unknown quadratic leading constant.

Kannan embedding has an additional grade problem.  Short grade-zero kernel
vectors can be shorter than the embedded grade-one vector, so SVP reduction
may never select the desired layer.  An embedding weight can work in finite
computations, as in the existing `s<=10` scan, but a uniform proof needs an
a priori separation interval involving `H_min` itself.

Exact CVP computes `H_min`; it supplies no asymptotic height theorem.

## 5. Discrepancy and vector balancing

Banaszczyk vector balancing and Lovasz--Spencer--Vesztergombi linear
discrepancy are powerful rounding theorems.  Starting from a real solution
`c_*`, they can produce an integral rounding `z` with controlled image error

```text
r=A_s(z-c_*).                                       (5.1)
```

But the required condition is `r=0`, not small `r`.  Since `r` is integral,
an error `<1` in every coordinate would suffice.  After normalizing the
columns to invoke vector balancing and scaling back, the available error is
of order the column norm times a dimension/discrepancy factor, vastly larger
than one.

Correcting (5.1) exactly requires an integral right inverse for `A_s` on the
residual class.  Its norm is again controlled by augmented minors, Smith data,
or the same anchored CVP.  Consequently discrepancy is a useful first stage
only if a new bounded exact-correction theorem is proved for the confluent
matrix.  On its own it moves the missing inequality rather than solving it.

## 6. Integer-programming proximity

Cook--Gerards--Schrijver--Tardos bound `l_infinity` proximity by the number
of variables times the largest subdeterminant.  Eisenbrand--Weismantel's
Steinitz method gives an `l_1` bound

```text
m(2m Delta_entry+1)^m,                              (6.1)
```

under the standard-form sign/bound hypotheses.  Substituting the literal
parameters into either theorem gives

```text
log proximity=O(s^4 log s),                         (6.2)
```

before handling the unrestricted signs.  This is again worse than the
structured `O(s^2)` upper construction.  Modern proximity improvements alter
polynomial or dimensional factors, not the decisive need to control a large
subdeterminant/entry aggregate for this dense confluent matrix.

Integer Caratheodory and sparse-support theorems reduce how many columns a
solution uses.  Fewer columns do not imply smaller coefficients; the
Fibonacci example already has support two and large anchored height.

## 7. What can still work

The surveyed fields identify three viable structured interfaces:

1. **Phase-sensitive shifted Gaussian/theta CVP.**  Bound the one endpoint
   characteristic without replacing it by the worst translate or taking
   absolute values.
2. **Confluent exact correction.**  Prove that every discrepancy residual in
   a specified small structured set has an integral preimage of
   `exp(o(s^2))` height.
3. **Parameterized Newton/log recurrence.**  Explain the literal LLL vectors
   by an exact recurrence with endpoint coefficient one and prove its
   coefficient height directly.

The first is currently the cleanest formulation.  Generic geometry of
numbers, discrepancy, and reduction can support it, but none supplies the
endpoint phase bias.

## 8. Primary sources

- E. Bombieri and J. Vaaler, *On Siegel's lemma*, Invent. Math. 73 (1983),
  11--32, <https://doi.org/10.1007/BF01393823>.
- I. Borosh, M. Flahive, D. Rubin and L. Treybig, *A sharp bound for
  solutions of linear Diophantine equations*, Proc. AMS 105 (1989), 844--846,
  <https://doi.org/10.1090/S0002-9939-1989-0955458-1>.
- R. Kannan and L. Lovasz, *Covering minima and lattice-point-free convex
  bodies*, Ann. Math. 128 (1988), 577--602,
  <https://annals.math.princeton.edu/1988/128-3/p06>.
- W. Banaszczyk, *New bounds in some transference theorems in the geometry of
  numbers*, Math. Ann. 296 (1993), 625--635,
  <https://doi.org/10.1007/BF01445125>.
- V. Reis and T. Rothvoss, *The Subspace Flatness Conjecture and Faster
  Integer Programming*, <https://arxiv.org/abs/2303.14605>.
- B. Letwin, V. Reis and T. Rothvoss, *Strongly log-concave measures and
  lattices*, <https://arxiv.org/abs/2610.29238>.  This is the strongest located
  2026 covering converter, but it assumes all-dual-sublattice stability.
- A. Lenstra, H. Lenstra and L. Lovasz, *Factoring polynomials with rational
  coefficients*, Math. Ann. 261 (1982), 515--534,
  <https://doi.org/10.1007/BF01457454>.
- L. Babai, *On Lovasz' lattice reduction and the nearest lattice point
  problem*, Combinatorica 6 (1986), 1--13,
  <https://doi.org/10.1007/BF02579403>.
- C.-P. Schnorr, *Block reduced lattice bases and successive minima*,
  Combin. Probab. Comput. 3 (1994), 507--522,
  <https://doi.org/10.1017/S0963548300001371>.
- N. Gama and P. Nguyen, *Finding Short Lattice Vectors within Mordell's
  Inequality*, STOC 2008,
  <https://www.di.ens.fr/~pnguyen/pub_GaNg08b.htm>.
- W. Banaszczyk, *Balancing vectors and Gaussian measures of n-dimensional
  convex bodies*, RSA 12 (1998), 351--360,
  <https://doi.org/10.1002/(SICI)1098-2418(199807)12:4%3C351::AID-RSA3%3E3.0.CO;2-S>.
- L. Lovasz, J. Spencer and K. Vesztergombi, *Discrepancy of set-systems and
  matrices*, Eur. J. Comb. 7 (1986), 151--160,
  <https://doi.org/10.1016/S0195-6698(86)80041-5>.
- W. Cook, A. Gerards, A. Schrijver and E. Tardos, *Sensitivity theorems in
  integer linear programming*, Math. Programming 34 (1986), 251--264,
  <https://www.math.uwaterloo.ca/~bico/papers/sensitivity.pdf>.
- F. Eisenbrand and R. Weismantel, *Proximity results and faster algorithms
  for Integer Programming using the Steinitz Lemma*,
  <https://arxiv.org/abs/1707.00481>.

## 9. Reproduction

Run

```text
python computations/check_t4_h3_affine_fiber_lattice_tools.py
```

The checker verifies the dimension/exponent substitutions and the Fibonacci
grade-one obstruction while keeping memory use constant.
