# T4 weight-three height-pairing audit

## 0. Result

The standard weight-three Arakelov, Hodge-correlator and biextension
constructions do not currently provide an admissible positive terminal on the
two S-unit labels.

The strongest apparent candidate can be computed explicitly.  Let `L3` be
Goncharov's single-valued real trilogarithm and use the two complementary
arguments `1/3` and `2/3`.  After choosing the sign `-L3`, the formal Hessian
obtained by treating their two logarithms as independent is positive definite.
In the label coordinates

```text
x = log(3),
y = log(6),
```

it is approximately

```text
H = [[ 1.24736088597819, -0.615420521016964],
     [-0.615420521016964, 0.307710260508482]].
```

This is not a valid strict terminal for four separate reasons.

1. On the geometric locus `z+(1-z)=1`, the two logarithmic variables have
   only one tangent direction.  The genuine pointwise Hessian has rank at
   most one.
2. Full rank is manufactured by stacking the complementary points as two
   observations.  Charging their exact rank-one support gives normalized
   `beta = 0.0458967... < 1`, not a surplus.
3. `{1/3}_3` and `{2/3}_3` are not closed `K5` classes.  Their lower
   coproducts have not been canceled.
4. Neither the sign of a rank-one Borel regulator nor the correlator output
   has a canonical positivity statement.  Reversing the `K5` generator
   reverses the regulator.

The standard alternatives do not repair these defects.  Goncharov's
Arakelov motivic complex is a regulator cone, not a positive height form, and
the cited paper explicitly leaves an all-finite-place arithmetic version as
an ideal extension.  Hodge correlators are cyclic/Lie-coalgebra periods, not
a symmetric positive pairing.  Classical biextension positivity requires a
polarized weight `-1` middle variation and a dual pair of normal functions;
the Tate extension `Q(0)` by `Q(3)` has weights `0,-6` and supplies no such
middle object.  Beilinson--Bloch heights pair complementary homologically
trivial cycles, but no such cycle pair or map from the two S-units is present.

Thus the audit finds a useful archimedean curvature prototype, but no
independently normalized weight-three height certificate.

## 1. The actual single-valued trilogarithm

Goncharov uses

```text
L_n(z) = Re_n sum_(k=0)^(n-1) beta_k log^k|z| Li_(n-k)(z),
2x/(exp(2x)-1) = sum beta_k x^k,
```

where `Re_n` is real part for odd `n` and imaginary part for even `n`.
For `0<z<1`, put `u=log z`.  Since

```text
beta_0=1, beta_1=-1, beta_2=1/3,
Li_1(z)=-log(1-z),
```

the weight-three function is

```text
q(u) = L3(exp u)
     = Li3(exp u) - u Li2(exp u)
       - (u^2/3) log(1-exp u).
```

Exact differentiation gives

```text
q''(u) = (1/3) [log(1-z)
                 + u z/(1-z)
                 + u^2 z/(1-z)^2].                 (1.1)
```

Write

```text
A = log(3),
B = log(3/2).
```

At the two arguments,

```text
q''(log(1/3)) = (-B-A/2+3A^2/4)/3
               = -0.0165198439442609...,

q''(log(2/3)) = (-A-2B+6B^2)/3
               = -0.307710260508482....
```

Therefore the arbitrarily sign-reversed function `-L3` is radially convex at
both points.  Set

```text
a = -q''(log(1/3)) > 0,
b = -q''(log(2/3)) > 0.
```

The positivity can be certified with the elementary rational enclosures

```text
1.098 < A < 1.099,
0.405 < B < 0.406.
```

They give positive lower bounds for both
`B+A/2-3A^2/4` and `A+2B-6B^2`.

## 2. Formal two-label Hessian

In the label coordinates `(x,y)=(log3,log6)`,

```text
log(1/3) = -x,       v1=(-1,0),
log(2/3) = y-2x,     v2=(-2,1).
```

The formal stacked Hessian of the two sign-reversed radial values is

```text
H = a v1^t v1 + b v2^t v2
  = [[a+4b,-2b],[-2b,b]].                           (2.1)
```

It has

```text
det(H)=ab>0,
trace(H)=a+5b>0,
```

so it is positive definite.  Numerically,

```text
a = 0.0165198439442609...,
b = 0.307710260508482...,

lambda_min(H) = 0.00327577047995146...,
lambda_max(H) = 1.55179537600672....
```

This calculation is a genuine positive result at the level of an unconstrained
two-row frame.  It is not yet a geometric height pairing.

## 3. Genuine tangent rank and support normalization

Let

```text
u=log z, v=log(1-z).
```

The geometric locus satisfies

```text
exp(u)+exp(v)=1.
```

Its tangent equation is

```text
z du + (1-z) dv = 0.                                (3.1)
```

Thus the tangent space is one-dimensional.  At `z=1/3`, `dv=-du/2`; at
`z=2/3`, `dv=-2du`.  No pointwise weight-three regulator function on this
curve can have a positive-definite `2 x 2` Hessian on two independent
geometric tangent directions, because the second direction does not exist.

Equation (2.1) gets full rank only by stacking the two complementary
observations.  Their exact rank-one support cost is

```text
C^2 = a ||v1||^2 + b ||v2||^2 = a+5b = trace(H).
```

Consequently

```text
beta^2 = lambda_min(H)/(a+5b)
       = 0.00210650843040354...,

beta   = 0.0458967148105781... < 1.                 (3.2)
```

This is an instance of the support-normalized rank-one frame inequality

```text
sum c_i v_i^t v_i <= (sum c_i ||v_i||^2) I.
```

The formal Hessian is therefore positive but quantitatively much weaker than
the existing normalized identity terminal.

There is a second ownership problem.  Complementation `z -> 1-z` exchanges
`1/3` and `2/3`; it does not supply an unrelated geometric owner.  Counting
both evaluations without the support charge would count one functional orbit
twice.

## 4. Motivic closure

In the weight-three polylogarithmic complex,

```text
delta {z}_3 = {z}_2 tensor z.
```

Hence

```text
delta {1/3}_3 = {1/3}_2 tensor 1/3,
delta {2/3}_3 = {2/3}_2 tensor 2/3.
```

Neither term is zero.  The determinant of the underlying S-unit exponent
vectors

```text
1/3 -> (0,-1),
2/3 -> (1,-1)
```

is one.  A global `K5` class requires a rational combination whose complete
`B2(Q) tensor Q*` boundary vanishes.  The two isolated radial Hessians do not
satisfy that condition.

If further symbols are added to close the boundary, the intrinsic `K5`
extension becomes primitive, as recorded in the preceding K5 owner audit.
The lower log products then belong to a choice of splitting or to
decomposables.  A height using them must retain the larger non-primitive
object and charge every boundary component; it cannot import the positive
matrix (2.1) as the regulator of a closed rank-one `K5` class.

## 5. Finite-place ledger

The elementary valuation data are completely explicit:

```text
             v_2   v_3
1/3           0    -1
2/3           1    -1
```

The determinant is one.  All valuations vanish at primes `p>=5`.  Thus any
integral model for the two symbols has bad support only at `2,3`, and that
support is primitive in the two-prime exponent lattice.

There is an important distinction between this exponent support and a Milnor
`K2` residue.  The tame symbol of `z wedge (1-z)` is trivial:

```text
partial_2((1/3) wedge (2/3)) = 1 in F_2^*,
partial_3((1/3) wedge (2/3)) = 1 in F_3^*.
```

This is the local form of the Steinberg relation.  Therefore the primitive
exponent determinant does not by itself provide a nonzero finite regulator
gain.  It records integral support and denominators, while the first tame
residue cancels.

Goncharov's Arakelov motivic complex in the cited paper is the shifted cone of
the complex regulator map.  The paper explicitly says that an arithmetic
motivic complex should ideally have a map at every place and then use the
cone of their sum.  That all-place object is not constructed there.  Hence
the archimedean `L3` curvature has no supplied finite-place decomposition
from which a strict global surplus could be proved.

For a Beilinson--Bloch height, the global definition is a weighted sum of
archimedean and nonarchimedean local indices.  Its finite indices require a
regular model and complementary homologically trivial cycles.  No such
cycles have been constructed for the two symbols above.  It is therefore
incorrect either to set the `2,3` terms to zero or to claim that they exactly
cancel (2.1).  Their exact values are undefined until the missing global
cycle/model supplier is given.

The finite ledger is consequently

```text
p>=5 exponent boundary: zero,
p=2,3 integral support: primitive,
all tame K2 residues: trivial,
weight3 local height indices: not defined for the candidate,
strict local/global surplus: not proved.
```

## 6. Audit of the four proposed frameworks

### 6.1 Goncharov Arakelov motivic complex

What is proved: an explicit regulator morphism and its shifted cone, with
single-valued polylogarithms in the archimedean component.

What is not proved: a symmetric positive bilinear form, a two-label Hessian
theorem, or the all-finite-place arithmetic cone needed here.  Positivity of
the Hermitian forms defining the symmetric space is not positivity of the
resulting alternating regulator functional.

### 6.2 Beilinson--Bloch heights

The height pairs homologically trivial cycles of complementary codimension.
In higher codimension its construction uses model and standard-conjecture
inputs in general, and positivity is not an automatic theorem.  The two
S-units are not by themselves a complementary pair of such cycles.  No
canonical `2 x 2` height matrix on their exponent lattice follows.

### 6.3 Biextension metric

The classical positive biextension geometry starts with a polarized pure
variation `H` of weight `-1` and dual extensions

```text
0 -> H -> V_nu -> Z(0) -> 0,
0 -> Z(1) -> V_omega^dual -> H -> 0.
```

The `K5` Tate extension has graded pieces `Q(0),Q(3)`, of weights `0,-6`.
There is no weight `-1` middle variation, and the two weight-one Kummer
extensions are not its dual normal functions.  Applying the standard
biextension curvature theorem would therefore be a type error.  A new
multi-step mixed-Tate height theory would be required.

### 6.4 Hodge correlators

Hodge correlators give cyclic functionals and elements of the Hodge/motivic
Lie coalgebra, with explicit coproducts.  Their construction uses Green
functions and Poincare pairings, and an auxiliary Gaussian formalism can use
a positive quadratic action.  The output correlator is nevertheless signed,
cyclic and generally alternating; the source does not assert that its
weight-three values define a positive symmetric form on S-units.

The correlator formalism is useful for constructing the missing larger
non-primitive object, but it does not itself supply the strict terminal
inequality.

## 7. Theorem / conditional / missing ledger

### Proved in this audit

- The exact radial Hessian formula (1.1).
- Both sign-reversed radial curvatures at `1/3,2/3` are positive.
- The formal two-label matrix (2.1) is positive definite with determinant
  `ab`.
- The genuine geometric tangent at either point is one-dimensional.
- Exact support normalization gives `beta=0.0458967...<1`.
- The two trilogarithmic symbols are not closed `K5` classes.
- The only exponent support is at `2,3`, its determinant is one, and the
  corresponding elementary tame symbols are trivial.

### Structural no-go for the standard constructions

- A scalar Arakelov/Borel regulator has no canonical sign-positive Hessian.
- Classical biextension positivity is not typed for the `Q(0),Q(3)` Tate
  extension and two `Q(1)` Kummer labels.
- Hodge correlators are not a supplied positive symmetric pairing.
- Beilinson--Bloch height theory has no supplied complementary cycle pair for
  these labels.

### Still logically open

A new multi-step height or arithmetic intersection object could remain open
if it simultaneously:

1. contains both Kummer directions and a weight-three generator;
2. is globally closed while retaining a nonzero two-label infinitesimal
   invariant;
3. has a polarized self-dual or dual-pair realization giving a canonical
   sign;
4. has explicit local indices at `2,3` and an integral good-prime return;
5. proves a support-normalized gain strictly above one and attaches it to the
   theta/Roy packet.

No reviewed construction meets these five conditions.

## 8. Primary sources

- A. Goncharov, *Polylogarithms, regulators, and Arakelov motivic
  complexes*, especially the cone definition, the all-place remark, and the
  single-valued `L_n` formula:
  https://arxiv.org/abs/math/0207036
- A. Goncharov, *Explicit regulator maps on polylogarithmic motivic
  complexes*:
  https://arxiv.org/abs/math/0003086
- A. Goncharov, *Hodge correlators*:
  https://arxiv.org/abs/0803.0297
- A. Goncharov, *Hodge Correlators II*:
  https://arxiv.org/abs/0807.4855
- A. Beilinson, *Height pairings between algebraic cycles*, LNM 1289
  (1987), 1--25.
- R. Hain, *Biextensions and heights associated to curves of odd genus*:
  https://doi.org/10.1215/S0012-7094-90-06133-2
- P. Brosnan and G. Pearlstein, *Jumps in the Archimedean Height*, for the
  typed normal-function/biextension setting:
  https://arxiv.org/abs/1701.05527
- J. Burgos Gil, S. Goswami and G. Pearlstein, *Height pairing on higher
  cycles and mixed Hodge structures*, for the additional hypotheses and
  higher-cycle setting:
  https://doi.org/10.1112/plms.12443

## 9. Machine-readable status

```text
L3_ONE_THIRD_RADIAL_SECOND_DERIVATIVE_SIGN: NEGATIVE
L3_TWO_THIRDS_RADIAL_SECOND_DERIVATIVE_SIGN: NEGATIVE
FORMAL_SIGN_REVERSED_TWO_LABEL_HESSIAN: POSITIVE_DEFINITE
FORMAL_HESSIAN_DETERMINANT: a*b
GENUINE_POINTWISE_GEOMETRIC_TANGENT_RANK: 1
FORMAL_STACK_SUPPORT_NORMALIZED_BETA: 0.0458967148105781
ONE_THIRD_TWO_THIRDS_TRILOG_K5_CLOSED: FALSE
BAD_PRIME_EXPONENT_SUPPORT_DETERMINANT: 1
TAME_SYMBOL_AT_2: 1
TAME_SYMBOL_AT_3: 1
ARAKELOV_ALL_PLACE_LOCAL_DECOMPOSITION: NOT_CONSTRUCTED_IN_CITED_SOURCE
CLASSICAL_BIEXTENSION_WEIGHT3_TATE_TYPED: FALSE
WEIGHT3_POSITIVE_HEIGHT_STRICT_TERMINAL: NOT_CONSTRUCTED
SCHANUEL_PROVED: FALSE
```

## 10. Reproduction

Run

```text
python computations/check_t4_weight3_height_pairing.py
```

The checker verifies the exact derivative identity, rational sign bounds,
formal Hessian determinant, numerical eigenvalues, support normalization,
tangent rank, valuation matrix and tame symbols.
