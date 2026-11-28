# Six-term Mahler twist-dual completion audit

## 0. Verdict

The proposed middle pairing is correctly typed **only after replacing the
actual affine fiber by a smooth projective surface**.  If `S` is such a
surface, Poincare duality gives

```text
H^2(S)(2) tensor H^2(S)(3) -> H^4(S)(5) = Q(3),
```

and the intersection form is symmetric.  Thus an extension

```text
0 -> H^2(S)(3) -> E -> Q(0) -> 0
```

and its `Q(3)`-dual formally have graded weights `(0,-4)` and `(-2,-6)`.
Their direct sum has weights `0,-2,-4,-6` and is exchanged with its dual.
This establishes a type-level formal completion, but not the desired
rank-`(1,2,2,1)` height owner.

For the concrete family

```text
P_(a,b)=16+X-aX^-1+Y-bY^-1+Z,
```

the premise that `H^2(V)` is pure of weight two is false.  Since `P` is
linear in `Z`,

```text
V_(a,b) ~= (G_m)^2 \ C_(a,b),
C_(a,b): 16+X-aX^-1+Y-bY^-1=0.
```

The Newton polygon of `C` is the diamond with vertices `(+/-1,0),(0,+/-1)`.
It has one interior lattice point and four primitive boundary edges.  At the
positive points used in the Mahler audit the curve is nondegenerate, so its
smooth compactification has genus one and four toric punctures.  The Gysin
sequence therefore gives, at least at the graded level relevant here,

```text
rank Gr^W_3 H^2(V) = 2,
rank Gr^W_4 H^2(V) = 4.
```

After twist `(3)` these have weights `-3` and `-2`, not pure weight `-4`.
Consequently the natural affine object does not produce the claimed
four-step completion.  Its interesting rank-two piece is instead the
non-Tate elliptic variation

```text
Gr^W_3 H^2(V)(3) ~= H^1(Cbar)(2),
```

of weight `-3`, which is fixed by `w |-> -6-w`.  In principle this is the
middle piece of a three-weight generalized biextension with weights
`0,-3,-6`.  This is a better-typed possible owner than the four-step Tate
completion, but the present family does not yet construct its admissible
integral normal function or its height.

There are three exact obstructions.

1. The actual elliptic graded piece does give a natural rank-two flat
   integral local-system candidate, but the saturated rank-two **circuit
   lattice in the base** has not been compared with it.  A rank-two
   differential at one point does not prove that the circuit lattice maps
   integrally and with saturated image into this Gauss--Manin lattice.
2. At `(a,b)=(2,3)` the Newton boundary is not tempered.  For example one
   primitive edge has binomial ratio `2`, hence a root of modulus `1/2`, not
   a root of unity.  The coordinate symbol therefore has nontrivial boundary
   data; the standard tempered-symbol extension theorem cannot be invoked.
3. In the zero-free chamber the Mahler measure is the real part of a locally
   holomorphic constant-term series.  Its positive real Hessian in
   `(log a,log b)` has full complex real Hessian `diag(H,-H)` at the real
   locus and zero Levi form.  Hence that SPD real slice is not the positive
   `(1,1)` curvature of a biextension metric.
4. The whole Mahler value in this chamber drops to the boundary.  Writing
   `P=Q(X,Y)+Z`, the stronger estimate `|Q|>1` gives `m(P)=m(Q)` by Jensen,
   while the tame residue of `{X,Y,Z}` along `Z=0` is `{X,Y}`.  The certified
   Hessian may therefore be entirely the lower-weight elliptic `K_2`
   boundary regulator; it is not evidence for a nonzero interior `K_3`
   normal-function height.

The fixed-field jet is **not** an additional obstruction.  Use the algebraic
base

```text
a=1+T, b=1+U,       (T,U)=(1,2) at (a,b)=(2,3),
```

and logarithmic Euler operators `D_a=a partial_a`, `D_b=b partial_b`.
For every Laurent monomial,

```text
binom(D_a,k) a^n = binom(n,k) a^n
```

with `binom(n,k)` integral also for negative integers `n`.  The commuting
binomial divided powers therefore preserve
`Z[a^+/-1,b^+/-1]`.  No values `2^(1/q),3^(1/q)` and no growing number field
are needed for the integral formal jet.  The unresolved denominators belong
to Gauss--Manin comparison, boundary correction and the height/return map,
not to the coefficient jet itself.

Thus the cup/intersection pairing is a valid formal duality supplier, but it
does **not** identify the certified Mahler Hessian with a canonical higher
height.

## 1. The projective type calculation

Let `S` be a smooth projective complex surface and put `H=H^2(S,Q)`.  The
cup product and trace give

```text
H tensor H -> H^4(S)=Q(-2).
```

Twisting the two inputs by `(2)` and `(3)` twists the target by `(5)`, so

```text
H(2) tensor H(3) -> Q(-2)(5)=Q(3).                 (1.1)
```

The input weights are `2-4=-2` and `2-6=-4`.  Equation (1.1) is perfect
modulo torsion and is symmetric because degree-two cup products commute.
It proves

```text
(H(3))^vee(3) ~= H(2).
```

Dualizing the coordinate-symbol extension by `Hom(-,Q(3))` therefore gives

```text
0 -> Q(3) -> E^vee(3) -> H(2) -> 0.               (1.2)
```

The direct sum `E + E^vee(3)` is a formal self-dual object.  It has full
middle ranks `b_2(S),b_2(S)`, not ranks `2,2`.  Obtaining the latter requires
a primitive, monodromy-stable, nondegenerate rank-two integral sublocal
system `W_Z subset R^2 pi_* Z` and its saturated dual.  The two circuit
directions are tangent vectors on the base; no map identifying them with
such a projective weight-two `W_Z` has been constructed.

Even after choosing a nondegenerate rank-two restriction with symmetric
intersection matrix `B`, the natural cross pairings do not supply the needed
positive form.  On `W(2)+W(3)` they have matrices

```text
J_alt = [[0,B],[-B,0]],
J_hyp = [[0,B],[ B,0]].
```

The first is alternating and has zero quadratic form.  The second is
hyperbolic: if `B` is positive definite its signature is `(2,2)`.  Both
restrict to zero on either middle summand.  A positive form needs a Hodge
metric/Weil operator and a specified comparison between the two twists; it
is not the intersection pairing alone.  In the higher-cycle `n=m=1` parity
reviewed in the earlier audit, the oriented height selects the alternating
sign, not an SPD self-pairing.

## 2. The actual affine cohomology

Write

```text
g_(a,b)=16+X-aX^-1+Y-bY^-1.
```

Projection to `(X,Y)` identifies `V={P=0}` with
`T\C`, where `T=(G_m)^2` and `C={g=0}`.  The compact Newton polygon has area
two, boundary lattice count four and one interior lattice point by Pick's
formula.  Every edge is primitive, so a nondegenerate `C` has four toric
punctures.  Smoothness in the torus at positive `a,b` follows directly:
a critical point would satisfy `X^2=-a`, `Y^2=-b`, while `g=0` would require
`16+2X+2Y=0`, impossible because `X,Y` are purely imaginary.

For the open curve `C`,

```text
rank Gr^W_1 H^1(C)=2g=2,
rank Gr^W_2 H^1(C)=r-1=3.
```

The divisor Gysin sequence

```text
H^0(C)(-1) -> H^2(T) -> H^2(T\C)
              -> H^1(C)(-1) -> H^3(T)
```

has first arrow zero by weights and `H^3(T)=0`.  Since
`H^2(T)=Q(-2)`, it yields the ranks stated in the verdict: the elliptic part
has weight three and rank two, while the boundary/Tate part has weight four
and rank four.

Over the smooth locus of the coefficient base, the compactified curves form
a genus-one family.  Therefore `R^1 f_* Z` is a natural flat rank-two
integral local system, and it realizes the weight-three graded piece (up to
the Gysin twist).  This is a genuine positive result: the affine geometry
does contain a rank-two flat owner candidate.  What is not established is
the required integral comparison

```text
Z<D_a,D_b> -> R^1 f_* Z
```

from the circuit/Euler parameter lattice, its saturation and determinant,
or that the projected coordinate-symbol infinitesimal invariant has rank two
on it.  Rational rank of a tangent derivative is insufficient for all three.

A smooth projective compactification of `V` is birational to
`P^1 x P^1`, hence its pure `H^2` is algebraic/Tate.  Replacing affine
cohomology by that pure group makes (1.1) available, but it also changes the
owner: the open coordinate symbol reaches it only after all boundary
residues have been killed.  That step is exactly what is missing here.

## 3. Boundary admissibility is not automatic

The edge from `(0,1)` to `(-1,0)` has face binomial

```text
Y-aX^-1.
```

After removing a monomial this is `1-aT`.  At `a=2` its zero has modulus
`1/2`, so it is not cyclotomic.  Similarly the `b=3` edges carry nonunit
boundary ratios.  Thus the polynomial is not tempered at the target point.

Non-temperedness is not a proof that every corrected regulator class is
impossible.  It is a proof that the uncorrected coordinate symbol cannot be
declared to extend by the standard tempered-face argument.  A valid repair
must explicitly compute the tame symbols at all four punctures, add boundary
correction classes, prove admissibility under degeneration, and record the
resulting `2`- and `3`-adic indices.  None of these data is present.

## 4. Why the SPD Mahler Hessian is not height curvature

The contour estimate gives `|P|>=8` on the unit three-torus.  Hence a single
logarithm branch exists locally in the complex coefficient parameters and
the constant-term expansion defines a holomorphic function `F(u,v)` with

```text
m(P)=Re F(u,v),   u=log a, v=log b
```

on the real locus.  At a real point the series coefficients are real.  If
`H` is the previously certified positive real Hessian in `(Re u,Re v)`, the
real Hessian in all four variables is

```text
H_real = diag(H,-H)
```

and

```text
partial dbar-partial m = 0.                         (4.1)
```

Thus the observed positivity is directional convexity of a real slice of a
pluriharmonic regulator period.  A Hermitian biextension metric has curvature
of type `(1,1)`; equality with this Hessian would contradict (4.1) unless the
curvature vanished.  One could still seek a different nonlinear height
functional whose restriction has this real Hessian, but that requires a new
comparison theorem, not Poincare duality.

There is a stronger, exact weight-drop statement.  Put

```text
Q_(a,b)=16+X-aX^-1+Y-bY^-1.
```

On the unit two-torus,

```text
|Q_(a,b)| >= 16-(2+a+b) >= 9
```

for the four audited points.  Jensen's one-variable formula consequently
gives

```text
m(Q_(a,b)+Z)=m(Q_(a,b)).                           (4.2)
```

In the localization sequence, the Milnor tame residue along `Z=0` is

```text
partial_(Z=0) {X,Y,Z} = {X,Y}.                     (4.3)
```

Equations (4.2)--(4.3) show that the scalar and all its coefficient
derivatives can be accounted for by the elliptic boundary `K_2` regulator.
They do not prove that the interior `K_3` class vanishes, but they do prove
that the computed Hessian has not detected an independent interior
weight-three contribution.  Assigning it to `H^2(V)(3)` without first
subtracting the boundary class is a weight error.

The natural visible owner is therefore the elliptic `K_2`/regulator piece
of `Cbar`, consistent with the weight-`-3` summand above, rather than a newly
constructed rank-two weight-three Tate owner.

## 5. Exact remaining target

The surviving geometric route is not the asserted four-step completion.  It
is the following elliptic generalized-biextension problem:

1. project the coordinate-symbol/regulator class to
   `H^1(Cbar)(2)` and compute every boundary tame symbol;
2. correct those symbols over one integral model and prove admissibility;
3. prove that the resulting normal function and its dual form one
   self-dual three-weight object of weights `0,-3,-6`;
4. compute its canonical biextension height and its `2,3` local terms;
5. prove a comparison with a positive form on the saturated label lattice
   independent of the pluriharmonic Mahler real Hessian; and
6. attach that same integral object to the theta/Roy consumer.

No reviewed result supplies these six clauses.  The formal four-step route
therefore closes only the duality-type check, not the owner or height gate.

The algebraic coefficient-jet gate is already closed by the Euler divided
powers above.  It must not be used to weaken or postpone the remaining
geometric tests.

## 6. Status

```text
PROJECTIVE_H2_TWIST_PAIRING_TO_Q3: VALID
PROJECTIVE_INTERSECTION_PAIRING_SYMMETRY: SYMMETRIC
FORMAL_EXTENSION_PLUS_Q3_DUAL_COMPLETION: VALID
FORMAL_COMPLETION_MIDDLE_RANKS: (b2,b2), NOT (2,2)
PROJECTIVE_WEIGHT2_RANK2_ATTACHED_SUBVARIATION: NOT_CONSTRUCTED
AFFINE_ELLIPTIC_GRW3_FLAT_INTEGRAL_RANK: 2
CIRCUIT_TO_ELLIPTIC_GAUSS_MANIN_SATURATION: NOT_PROVED
FIXED_Q_ALGEBRAIC_LOG_JET: INTEGRAL
ACTUAL_AFFINE_H2_PURE_WEIGHT2: FALSE
ACTUAL_ELLIPTIC_WEIGHT3_GRADED_RANK: 2
ACTUAL_BOUNDARY_WEIGHT4_GRADED_RANK: 4
TARGET_POLYNOMIAL_TEMPERED: FALSE
COORDINATE_SYMBOL_BOUNDARY_ADMISSIBILITY: NOT_PROVED
JENSEN_WEIGHT_DROP_TO_TWO_VARIABLE_MAHLER: EXACT
K3_SYMBOL_Z_BOUNDARY_RESIDUE: {X,Y}
INTERIOR_WEIGHT3_HESSIAN_CONTRIBUTION: NOT_DETECTED
MAHLER_REAL_SLICE_HESSIAN: SPD
MAHLER_COMPLEX_LEVI_FORM_IN_ZERO_FREE_CHAMBER: ZERO
MAHLER_HESSIAN_EQUALS_BIEXTENSION_HEIGHT_CURVATURE: FALSE
ELLIPTIC_THREE_WEIGHT_OWNER: CANDIDATE_ONLY
SCHANUEL_PROVED: FALSE
```

## 7. Sources and reproduction

- J. I. Burgos Gil, S. Goswami and G. Pearlstein, *Height Pairing on Higher
  Cycles and Mixed Hodge Structures*:
  https://arxiv.org/abs/2007.06036
- W. Castryck and F. Cools, *Linear Pencils Encoded in the Newton Polygon*,
  recalling the interior-lattice-point genus formula for nondegenerate
  Laurent curves: https://arxiv.org/abs/1402.4651
- C. Deninger's regulator interpretation of Mahler measure is discussed in
  the existing Mahler owner audit and its cited literature; its use still
  requires control of face/tame-symbol data.

Run

```text
python computations/check_t4_sixterm_mahler_twist_dual_completion.py
```

The checker verifies the twist arithmetic, Newton polygon, graded ranks,
non-tempered edge, formal hyperbolic/alternating pairings and the vanishing
Levi-form identity.
