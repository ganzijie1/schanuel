# Schanuel CommonRoyCertificate / Gate I first-blocker audit

Date: 2026-11-26

## 1. Verdict

The first unmet load-bearing premise on the unconditional Gate I chain is
`CRC-1`, not the weighted Gram estimate:

```text
for every fixed Schanuel counterexample datum and every sufficiently large N,
emit one actual based integral orbit--jet map

  Phi_N : F_N(p,theta,P_N) -> R_N^sat(p,theta,P_N)

on the saturated target lattice, with the literal production, relation,
four-face and constant labels used by all later consumers.                 (1.1)
```

No current supplier has this quantifier and object key.  The matrix
`Phi_actual: Z^1164 -> Z^144` is an exact same-matrix certificate for one
two-generator Koszul prime, one finite production packet, `q=2`, and the
specialized evaluation point `(3,9,27)`.  It is not the family (1.1) for an
arbitrary hypothetical relation prime and all sufficiently large windows.

Consequently the first unconditional status is

```text
CRC-1 universal actual endpoint family = OPEN.                            (1.2)
```

This does not invalidate the finite endpoint computations.  It prevents
their quantifiers from being widened when they are passed to
`CommonRoyCertificate(p,N)`.

## 2. Exact object key

Fix the parameters in the order required by the product-formula audit:

```text
ell >= 1;
z=((y_j,alpha_j)) satisfying Roy's hypotheses;
p, a hypothetical relation prime of z;
theta, one admissible Roy/Waldschmidt parameter tuple;
N >= N0(ell,z,p,theta);
P_N, the corresponding Waldschmidt polynomial.                            (2.1)
```

The object key required by `CRC-1` is

```text
K_N=(ell,z,p,theta,N,P_N;
     F_N, R_N^sat, Phi_N;
     production labels, relation-resolution labels, signed four-face labels,
     primitive constant label 1;
     the fixed integral bases and saturation embedding).                  (2.2)
```

The semicolon is intentional: the data after it are not determined by ranks
or Smith factors.  A consumer may accept a supplier only if all fields in
(2.2) agree literally or are connected by an explicit based diagram whose
finite denominator and bidirectional height are charged.

The full prefix is

```text
forall ell >= 1,
forall z satisfying the Roy hypotheses,
forall hypothetical relation prime p at z,
forall admissible theta,
exists N0 = N0(ell,z,p,theta),
forall N >= N0,
there exists a Waldschmidt polynomial P_N with the required smallness,
and there exists K_N built from that same selected P_N satisfying
(1.1) and (2.2).                                                           (2.3)
```

Constants may depend on `(ell,z,p,theta)` but not on `N`.  The existing
finite `Phi_actual` has existentially fixed `p`, cutoffs and evaluation; it
cannot supply the universal positions in (2.3).

## 3. Supplier and consumer

### 3.1 Current suppliers

```text
T4 primitive-adjacent/BIR package
  supplies: a based integral endpoint conditionally on BIR-1--BIR-7;
  missing:  arbitrary-fixed-prime applicability and one all-window actual
            labelled endpoint family.

T4 Phi_actual package
  supplies: one literal 144 x 1164 endpoint, its saturated constant line,
            rank-one quotient, positive generator a=3, finite Smith data,
            and standard based Euclidean quotient Gram;
  scope:    one fixed two-generator relation model and finite q=2 packet.

relation-free Spencer bridge
  supplies: entrywise pure Phi_q and an integral source transport modulo an
            explicit Euler boundary;
  missing:  the restored relation factor and all returned finite faces.
```

### 3.2 First consumer

The direct consumer is `CommonRoyCertificate.CRC-1`.  Only after it receives
one `K_N` may the chain define, without changing objects,

```text
C_N=Z*1 subset R_N^sat,
Lambda_N=Phi_N^(-1)(C_N),
Q_N=Lambda_N/ker(Phi_N),
im(Q_N -> C_N)=a_N Z.                                                       (3.1)
```

`CRC-2`--`CRC-7`, the product-formula ledgers, and Gate I all consume this
same key.  A T2 Gram on an abstractly isomorphic quotient is therefore not a
supplier for (3.1).

## 4. Minimal missing theorem

The minimal first theorem is the following object-production theorem; it
does not yet assert the metric or the net negative exponent.

```text
UniversalActualSaturatedEndpoint

Under prefix (2.3), for the selected `P_N` there are finite free based
Z-lattices F_N and R_N^sat and a based integral map
Phi_N:F_N -> R_N^sat such that:

  (i)  R_N^sat is the actual saturated filtered coordinate lattice of p;
  (ii) every production, relation-resolution and signed returned-face column
       used downstream occurs with its literal label and sign in Phi_N;
  (iii) the constant target 1 is a specified primitive basis-compatible
        class in R_N^sat;
  (iv) for a fixed input polynomial and relation model, nested truncation
       windows have explicit labelled inclusion/restriction maps; no map is
       required between the independently selected P_N and P_(N+1);
  (v)  all basis changes, saturation indices and finite denominators are
       emitted, rather than hidden in an abstract rational isomorphism.
                                                                            (4.1)
```

Items (i)--(v) are the smallest data that make `CRC-1` a typed supplier.
Rank one, evaluation smallness and the T2 metric are later obligations.  They
cannot repair the absence of (4.1).

### 4.1 Finite strictness subfield now closed

`CRC1-FINITE-FORWARD-CLOSURE-THEOREM.md` proves a genuine sublemma of (4.1).
For any bounded finite-support signed total complex and any finite initial
window, the descending simultaneous forward closure is finite, is a based
subcomplex, and has halo bounded by the sum of the support radii.  Applied to
the fixed-`p` Hasse prolongation, it emits for each fixed `(p,N,P_N)` a finite
forward-closed endpoint complex with adaptive halo `O_p(h_N)`.

This closes only `FINITE-FORWARD-COMPLEX`.  CRC-1 remains open at
`SATURATED-H0`, `PRIMITIVE-CONSTANT`, `ROY-HALO`, `ADJACENT-BULK` and
`FINITE-OWNER`.  Finite closure alone does not prove the Roy-small estimate,
common adjacent based summand, or saturation/evaluation compatibility; the
stronger raw evaluation and analytic halo results are recorded below.

`CRC1-ROY-HALO-ABSORPTION.md` now closes the analytic implication for a
Roy-node-preserving halo.  Starting from Waldschmidt's
`exp(-2 N^u)` disk bound, Cauchy's estimate absorbs derivative order
`O_p(N^s0)` and coefficient log-height `O_p(N^s0 log N)`, because
`u-s0=7/100`, leaving `exp(-N^u)`.  Together with
`T4-EVALUATED-ENDPOINT-DESCENT.md`, raw-column node/box support and
`B_raw=o(N^u)` are closed.  What remains open is the augmented residual
endpoint change `H_change=o(N^u)`, equivalently a subcritical-height
evaluation-preserving solution of `d_N C_N=P_N X'_N+Y'_N R_N`; therefore
`ROY-HALO` is not marked closed.

`CRC1-CANONICAL-SATURATION-PRIMITIVE-ADJACENCY-THEOREM.md` closes four
additional strict implications on every fixed displayed integer endpoint:

```text
tors(H_0)=B^sat/B,             H_0/tors=C_0/B^sat;
integral augmentation with epsilon(c)=1 => [c] primitive;
D_sat=largest nonzero Smith factor uniquely owns saturation torsion;
nested initial windows => nested forward closures with block [d R;0 h].
```

These facts do not identify the fixed endpoint with the universal actual
relation coordinate lattice.  Accordingly `SATURATED-H0` still lacks the
actual-object identification, `PRIMITIVE-CONSTANT` lacks the universal
actual augmentation premise, `ADJACENT-BULK` lacks cancellation/control of
the returned block `R`, and `FINITE-OWNER` lacks the global typed owner DAG.

`SCHANUEL-RELATION-HASSE-HCHANGE-SUPPLIER-AUDIT.md` further removes the
fixed localized relation factor from the leading archimedean uncertainty:
its connection-Hasse contraction has log-height
`O_p(A+K log(A+K+2))`, hence exponent `32/25<u` with margin `7/100`.
The unresolved `H_change` is now localized to the literal
production/four-face extension, integral descent, returned-face control and
same-object weighted Gram transport.

`T4-PAIRED-DEFECT-ONCE-PAID-SMITH-THEOREM.md` further closes a genuine
all-window subproblem for the actual fixed production subfamily
`M=2,E=3,R=B=1`.  The translated relation columns form a primitive integral
basis of `ker_Z(A_q)`, and the complete paired colour/jet readout has native
row lattice

```text
direct_sum_(s<q) (2 Z e_(s,0) + Z e_(s,1)).
```

Its Smith exponent is the single factor `2`, while an explicit bandwidth-two
integer coordinate generator has coefficient bounds independent of `q`.
This closes the paired target-face node of the local finite-owner and
contraction-height ledgers.  It does not close global `FINITE-OWNER` or
`ADJACENT-BULK`: the fixed subfamily packet is not yet embedded, with based
injections and projections, into the arbitrary-prime actual `R_N`; it emits
neither the full `C_N` nor the evaluation-compatible augmented null-homotopy.
The torsion group has order `2^q`, so determinant/covolume uses must also be
kept separate from the once-paid exponent statement.

`T4-GENERIC-LCI-CONORMAL-HASSE-BRIDGE.md` closes a different part of the
same endpoint problem.  For every fixed characteristic-zero relation prime,
one localization away from the prime gives regular-sequence generators and a
fixed Koszul resolution.  The Cartan commutator
`theta d_f-d_f theta=i_(theta f)` retains non-tangency as an actual conormal
face, while Hasse--Koszul prolongation supplies all higher syzygy faces and
preserves the already subcritical relation height.  Thus an arbitrary
quotient-tangent connection or unspecified recursive syzygy preimage is no
longer required on the localized relation factor.

This still does not emit `UniversalActualSaturatedEndpoint`: strict finite
windows, descent from the localization to the original integral saturated
lattice, literal attachment to the complete production four-face
differential, and the actual `C_N` remain open.

### 4.2 Finite arbitrary-prime normal-form compiler

`ARBITRARY-PRIME-FINITE-NORMAL-FORM-COMPILER.md` removes the bare finite-
window existence of `rho_N` from this list.  For any emitted rational relation
subspace `K_(Q,N)` in the labelled lattice `L_N`, the intersection
`K_(Z,N)=L_N intersect K_(Q,N)` is primitive.  Hence `L_N/K_(Z,N)` is free,
Smith reduction emits a literal integral based map `rho_N`, and every
relation-preserving lowering or nested-window map descends integrally.

The theorem also corrects the primitive-constant field.  The labelled
constant has a computable content `kappa_N`; it becomes primitive only after
localization at that index.  The prime `(2U-1)` on `Z<1,U>` has saturated
torsion-free quotient but `kappa_N=2`, so saturation alone does not prove a
primitive labelled constant.  The effective CRC-1 obligation is now to emit
the rational relation kernels and complete production/four-face labels
uniformly and control the remaining basis data.  The constant-index part is
closed separately by `CONSTANT-INDEX-GROBNER-DENOMINATOR-BOUND.md`:

```text
log kappa_N=O_p(N^(6/5+o(1)))=o(N^(27/20)),
```

with sharp example `kappa_T=m^T` for `(mU-1)`.  What remains unproved is the
subcritical height of the complete Smith bases, window/lowering maps and
four-face halo after attachment to the actual production labels.  Therefore
`SATURATED_H0`, `PRIMITIVE_CONSTANT`, `FINITE_OWNER` and CRC-1 remain open at
production scale despite the once-paid constant index being controlled.

### 4.3 Primitive linear-prime production endpoint

`ROY-LINEAR-PRIME-SATURATED-ENDPOINT.md` closes the full finite algebraic
endpoint for every primitive homogeneous linear relation prime
`(beta V-alpha U)`.  A determinant-one Bezout coordinate change turns the
relation into one coordinate `Q`; division by `Q` gives a split saturated
normal form in every degree.  Retaining the complete collar
`P,partial_Z P,...,partial_Z^A P` keeps the literal selected Roy polynomial
and makes tangent lowering close integrally:

```text
theta C_(m,k,n,a)=n C_(m,k,n-1,a)
                 +(m beta+alpha) C_(m,k,n,a+1).
```

The lowering terminates after `H+A+1` steps, all four multiplier/jet face
labels and incidence matrices are emitted, and the finite returned factor and
least localization denominator are constructive Smith invariants of this same
endpoint.  What remains open even in this family is the actual FFR
truncation-commutator homotopy and a common-bulk proof that the growing-rank
`log|a_ND_N|` cost is subcritical.  The `a_N` half is now closed by
`ROY-LINEAR-PRIME-RETURN-FACTOR-BOUND.md`: the highest-`Z` derivative collar
contains a nonzero pure constant `A!Q(3*2^m)` for some `m<=J`, so `a_N`
divides that same-`P` value and
`log a_N=O(N^(6/5+o(1)))=o(N^(27/20))`.  The remaining arithmetic target is
the localization factor `log D_N=o(N^u)` on a lowering-stable common-bulk
complement.  Arbitrary nonlinear primes remain outside the unimodular
length-one construction, so CRC-1 is not closed.

### 4.4 Linear-prime FFR homotopy separation

`ROY-LINEAR-PRIME-FFR-HOMOTOPY-AUDIT.md` constructs two exact norm-controlled
contractions but proves they are not yet the production FFR object.  Division
by the Bezout relation coordinate has a norm-one integral homotopy commuting
with tangent lowering.  The ordinary cellular rectangle also has an integral
path contraction, and their length-three total contraction is exact.

For the natural lower-left subrectangles, however, both the differential and
the homotopy preserve the truncation, so the literal commutator is zero.  The
separate shift complex has four genuine returned faces but already at
`H=K=1` its chain ranks differ from the cellular complex.  Moreover tangent
multiplier lowering cannot extend to a cellular chain map: its image on the
first horizontal boundary has augmentation one, while every cellular boundary
has augmentation zero.  Therefore the remaining FFR supplier is a typed
production Spencer/translation complex and a controlled based comparison to
the coefficient endpoint.  Product stabilization or relabelling cannot turn
the existing contractions into a boundary-only `a_ND_N` estimate.

### 4.5 Actual typed Spencer incidence for the displayed return

`ROY-LINEAR-PRIME-TYPED-SPENCER-INCIDENCE.md` supplies a literal same-object
cell for one part of that missing comparison.  For the same selected Roy
polynomial and saturated linear-prime normal form, the displayed return
`(s,m,k)->(s-1,m,k-1)` with coefficient `-sk` belongs to the complete
Leibniz triple

```text
R-S-C = k theta(X^s F)-k X^s theta(F)-sk X^(s-1)F = 0.
```

The incidence vector `(1,-1,-1)` is primitive and admits a determinant-one
source change.  Every Smith factor of this coherence block is therefore one:
the displayed Spencer component has local localization denominator
`D_Spencer=1`, boundary-collar support for every cutoff, and only
`O(log(qE))` return height.  The exact packet `(R,S,C)=(2,1,1)` proves that
the return alone has nonzero evaluation and cannot map to an evaluation-zero
split face.  The full folded production homotopy must retain all three roles
and still incorporate the other faces, so the global `D_N` bound and CRC-1
remain open.

### 4.6 Folded colour/ordinary-jet Smith obstruction

`ROY-LINEAR-PRIME-FOLDED-FACE-SMITH-AUDIT.md` completes the current face-owner
ledger and shows exactly where the local unit theorem stops.  On the first
literal packet `(q,M,E,R,B)=(2,2,3,1,1)`, the old production matrix has rank
14 of 18.  Adding either the colour target face or the ordinary-jet target
face raises the rank to 18, so each face contributes at least four rational
defect directions and cannot contract into the old bulk even over `Q`.

The Smith data sharpen this obstruction:

```text
SNF(A)       =(1^13,2),
SNF([A;B_f]) =(1^15,2,2,2).
```

Thus at least two new 2-primary directions survive every direct sum with the
unit relation and `R-S-C` pairs.  Adding the actual synchronized mode/Euler
source columns does not repair the target shear.  On a row-saturated packet,
the exact least face denominators are 6 and 24.  Both defect spaces lie in
the evaluation kernel, so a future typed non-product corner is allowed, but
none is supplied by the existing arrows.  Global boundary-scale control of
`D_N`, FREA and CRC-1 therefore remain open.

### 4.7 Second-moment selector transfer boundary

The RH spread/greedy selector does not apply verbatim to the current Roy
multiplier orbit.  At `U=0` its colour eigenvalues are `1,2,...,2^B`; hence
no fixed positive-definite metric can make the multiplier unitary for
`B>=1`.  A node-dependent scalar normalization also fails because the
relative squared magnitude of colours `i,j` is `2^(2m(i-j))`, independent
of that scalar.  Arbitrary real whitening would change the integral relation
lattice and hide precisely the metric and finite-owner costs under audit.

The correctly typed replacement is `RationalWeightedRoyFrame`: rational
positive node weights and a rational common preconditioner must directly
supply near-isometry and the Hilbert--Schmidt moment bound, commute with
relation/lowering/windows, have subcritical Archimedean and denominator
height, and retain the folded-face owner labels.  This replacement is
defined but unproved, so the RH second-moment method sharpens G1 without
closing it.

The minimal `q=2,M=2,E=3,R=B=1` packet now separates metric feasibility
from typed feasibility.  With weights `(1,1/32)` there is a dyadic common
preconditioner of denominator `256` which commutes with Spencer lowering,
preserves nested multiplier windows, puts the frame operator in
`[4/5,6/5]`, and has weighted Hilbert--Schmidt moment below `324/25`.
It does not preserve the actual four-dimensional relation kernel.  More
strongly, imposing relation-kernel preservation together with lowering and
windows forces the preconditioner to be scalar on the old six-dimensional
window.  Two exact Gram diagonals then have ratio
`(24t+5)/(10t+2)>12/5` for every positive weight ratio `t`.  Hence typed
near-isometry with `epsilon<7/17` is refuted on this packet.  This finite
no-go does not cover stabilized, quotient, enlarged-packet or asymptotic
suppliers, so the uniform weighted-frame field and G1 remain open.

The quotient/stabilization follow-up closes two of those qualifications at
this fixed packet.  The naked quotient is not typed: its rank-four relation
kernel has lowering escape rank four, contains no nonzero lowering-invariant
subspace, and each individual mode projection also has escape rank four.
The escape Smith factors are `(1,2,2,2)`, so every integral repair must
absorb four independent directions, three of them nonunit 2-primary;
full closure raises the typed minimum in the triangular graph class to six.
The integral orthogonal complement has index and projector denominator
`37392` and is not lowering invariant.  The saturated lowering closure has
rank ten, with raw inclusion Smith factors
`(1^5,2,2,2,16,16)`.  Consequently a triangular owner graph needs at least
six auxiliary directions.  An exact `4@level0+2@level1` integral
stabilization attains this minimum: its relation Smith factors are `1^10`,
its endpoint retains `1^13,2`, its lowering denominator is one, and an
integral quotient basis has Gram determinant four.  This repairs the finite
endpoint quotient and lowering, but does not supply a stabilized indexed
mode frame or its near-isometry/HS bound; G1 and CRC-1 therefore remain open.

The indexed follow-up assigns the six auxiliary directions canonically as
`{0,1,5}` and `{2,3,4}`.  Both resulting `16x12` mode maps have rank nine,
the same primitive three-dimensional kernel `H`, and identical typed
lowering.  The two copies of `H` form a primitive sublattice of the fixed
ten-owner relation kernel.  Hence any corner retaining all owners vanishes
on `H` modewise and cannot give a positive frame lower bound.  Quotienting
by `H` returns exactly the original packet and its `>12/5` typed condition
bound.  If owner retention is relaxed, two mixed target coordinates are
rank-minimal and an integral example gives full Gram determinant
`145492236`; rational whitening reaches `[99/100,101/100]` with HS bound
`<30603/2500`, but loses two primitive owners and its preconditioner has
lowering commutator rank seven plus fifteen window violations.  A genuinely
typed mixed-mode corner remains open, so no global status changes.

That last finite qualifier is now closed only with an explicit owner change.
Five new target coordinates, at levels `(0,1,2,1,2)`, satisfy one common
integer intertwining `D_m T=L D_m`, with `L^3=0`, and every nonzero entry is
window-homogeneous.  The combined Gram has rank twelve and determinant
`2288515494`.  However, the corner changes four of the ten owner directions:
`D R_st` has Smith factors `(1,1,2,2)`, leaving a primitive rank-six old-owner
kernel.  The vertically stacked `42x12` first edge has twelve unit Smith
factors, so it is a primitive integral injection.  Thus it is a typed finite
rank and first-edge supplier on a changed owner, not the
missing weighted frame.  Compatible rational near-isometry/HS control, the
first local square/adjoint identities, and uniform saturated owner cost all
remain open; G1 and CRC-1 do not change status.

`T4-GENERIC-LCI-INTEGRAL-DESCENT-AUDIT.md` sharpens the first of these
boundaries.  After clearing a fixed set of rational coefficient primes, the
localized regular-sequence ideal and the original relation ideal have equal
`s`-saturations, and the base colon chains stabilize at a fixed power.  This
is not yet a finite-window descent: prolonging a localized comparison or
homotopy may require `s^(O(h))`, as witnessed by
`theta^r(x^-1)=(-1)^r r!x^(-r-1)`.  Its `O(h log h)` evaluated height is
subcritical, but its `O(h)` support enlargement exceeds the present
`T=N^(6/5)` window by exponent `2/25`.  Hence no CRC-1 subfield changes
status.

`T4-REGULAR-SEQUENCE-PRODUCTION-HASSE-TOTALIZATION.md` closes the next
localized assembly node.  For any fixed regular sequence it emits the
literal production-labelled total differential, total-coordinate
common-bulk embeddings and the fibrewise Spencer returned block
`R_(q,a)=R_q tensor I_(K_a)`.  The construction is compatible with
evaluation and has an exact adjacent-window example.  Its object is still
the localized regular-sequence endpoint, so it does not supply integral
descent, the augmented null-homotopy, the universal actual `C_N`, or the
weighted Gram.  Accordingly `ADJACENT-BULK` and CRC-1 remain open globally.

`T4-GLOBAL-SATURATED-RESOLUTION-DESCENT-AUDIT.md` gives an alternative to
the failed naive localization descent.  Compute the fixed saturated ideal
first and resolve that ideal by one global monic Groebner/Schreyer package.
The resulting polynomial matrices have no `s^h` collar; over `Z[1/D]` they
carry a based Hasse contraction and constant augmentation, and on chosen
cleared integer relation lattices they satisfy one `D^(O_p(T))` isogeny
identity uniformly in the jet order.  These chosen relation lattices are not
the actual production-label bases.  The missing comparison is now the
production-labelled global-resolution attachment, including full jet
evaluation, the displayed actual `C_N`, its augmented null-homotopy and the
same-object Gram.  Thus this route removes the `2/25` support obstruction but
does not change a CRC-1 status bit.

`T4-GLOBAL-RESOLUTION-PRODUCTION-ATTACHMENT.md` now closes the functorial
part of that missing attachment.  For any fixed based polynomial resolution,
`Tot(P(q) tensor J_h(F))` emits the literal production total differential,
total-coordinate common bulk, fibrewise Spencer return and the relation
augmentation preserving the labelled constant.  This is not yet the final
same-object attachment: the adjacent-window `C_q` is not the T2--T4 extension
block `C_N`, and the scalar constant row is not a chain augmentation because
`kappa Phi_q` is generally nonzero.  The comparison with the complete signed
endpoint and its actual evaluation consumer remains open.

`T4-EVALUATION-COMPATIBLE-AUGMENTED-NULLHOMOTOPY-AUDIT.md` rules out a
generic shortcut for the remaining step.  For the global integral prime
`(x)`, derivation `d/dx`, evaluation at zero and Hasse cutoff one, the
evaluated relation block is `[[0,0],[1,0]]`.  There is an
augmentation-compatible coupling whose class is nonzero even over `Q`.
Thus tensor/Koszul/Hasse functoriality produces a closed extension cocycle,
not its null-homotopy.  The actual proof must emit `C_N`, separate the
surviving Hasse homology, and prove that `C_N` induces zero there (or supply
a complete rationally acyclic reduced block with a labelled contraction)
before the existing `D_fin` and height ledgers can apply.

`T4-ACTUAL-COUPLING-EXTRACTION-AUDIT.md` shows why the actual incidence
cannot be reconstructed from the currently emitted invariants.  The finite
`144 x 1164` prototype is literally split in its documented basis, with
`P:16x108`, `C=0:16x1056`, and `R:128x1056`; the nonzero `12x6` Spencer
return has a different source/target type.  The literal repairs also contain
38 source labels per face absent from the actual raw source.  With the same
displayed `P,R` and evaluation row, compatible completions can have zero
Hom class, a nonzero boundary class, or an infinite-order rationally
nonsplit class.  Thus the missing post-cancellation bases, inclusions,
projections, lower-lift incidence, typed comparison, augmentation and
adjacent differentials are mathematically load-bearing fields.

`T4-SURVIVING-HASSE-HOMOLOGY-CRITERION.md` supplies the exact first test for
the future matrix.  In a two-term layer, rational solvability is equivalent
to

```text
L_(P_N) C_N K_(R_N)=0,
```

where the two factors project to `coker(P_N)` and include `ker(R_N)`.  For a
full complex the equivalent test is that cycles map to boundaries in every
degree.  Both the evaluated regular-sequence and Hilbert--Burch Hasse models
have homology dimensions `(1,2,1)`; removing the constant kills only `H_0`,
so the reduced nonconstant relation block is not rationally acyclic.  This
criterion must pass before any integral Smith exponent or height estimate is
relevant.

`T4-POST-COMMON-BULK-INCIDENCE-SCHEMA.md` constructs everything available
before that missing comparison: typed labels in `T0,...,T5`, all five sparse
differentials with square zero, the evaluation row, source augmentation,
split coordinate cuts and the adjacent production partition.  The total
ranks are `(144,1164,2008,1458,504,72)`.  The earliest ungenerated field is
the surviving `T0,T1` basis after literal common-bulk cancellation.  A future
supplier must emit integer sparse chain maps

```text
J1 : literal repaired T1 -> actual role-labelled T1,
J0 : literal repaired T0 -> actual role-labelled T0,
d_actual J1=J0 d_literal,
lambda_actual J0=lambda_literal,
```

and make them natural under the adjacent window inclusion.  The missing
domains are exactly the 38 extra source labels per face and the 8/14 literal
tail target rows.  Only after this typed comparison exists can the surviving
bases and `C_N=p_raw d i_E` be generated without choice.

The two face comparisons have now been solved separately over `Q`.
`T4-LITERAL-B-CHAIN-COMPARISON.md` gives a window-natural B-face comparison
whose displayed RREF section has denominator `6`; no primitive integral
comparison exists, because the
actual raw boundary is zero modulo `3` while the literal `(0,0,0)` column has
primitive evaluation `1` modulo `3`.  This is a finite controlled-isogeny
issue, not an absent rational map.
`T4-LITERAL-R-ACTUAL-ROLE-CHAIN-COMPARISON.md` gives an R-face comparison
with optimal denominator `3` and
uniform local interpolation for `q=1,...,6`.  Its naive truncations are not
window-natural: the top evaluation row maps with coefficients `0` and `81`
on the two sides at `q=2`.  One added top target boundary cell per window is
the minimal declared repair.  The combined, repaired comparison and the
resulting post-cancellation `C_N` are still open.

`T4-COMBINED-BR-CHAIN-COMPARISON.md` removes the R naturality defect by
adding that one top target halo cell and replaces the nonoptimal B RREF
section by a shift-equivariant integer interpolation.  The true minimal
killing exponent is `3` on both faces; the requested common clearance `6`
is valid but not minimal.  The cleared comparisons form integral square-zero
mapping cones, but their target maps have no unit pivots and transport
evaluation only after the same scalar clearance.  They are controlled-
isogeny cones, not cancellable `Cone(id)` blocks.  Consequently surviving
integral bases and post-common-bulk `P_N,C_N,R_N` are still not emitted.

`T4-ISOGENY-COMMON-BULK-REPLACEMENT.md` isolates the exact replacement
theorem for this situation.  A rational chain equivalence and an integral
clearance `nJ` imply only that the comparison cone has finite homology; they
do not imply that `n` annihilates that homology.  Exponent control requires an
explicit integral cone homotopy

```text
d s+s d=N id.
```

Even this does not make the determinant charge rank independent:
`Cone(N id_(Z^r))` has homology `(Z/NZ)^r`, of order `N^r`.  A once-paid
factor `N` is valid only after all torsion corrections map to one cyclic
consumer and the kernel is proved invisible to the actual finite divisor or
trivialized in the determinant line.  The current B/R cones emit neither the
`N`-nullhomotopy nor that cyclic-consumer certificate.  Thus `3` is the
minimal forward comparison exponent, but is not yet an once-paid finite
determinant charge.

`T4-ISOGENY-CONE-TORSION-AUDIT.md` then computes the emitted cones rather
than assuming the replacement hypotheses.  At `q=1,2`, for both clearances
`3` and `6`, the cones have large free `H_1,H_2`, so the forward comparisons
are not rational quasi-isomorphisms on the full displayed complexes.  Their
finite homology has independent 3-primary `H_0` and 2-primary `H_1` of
exponent `8`, hence total torsion exponent `24`.  For clearance `3`, the
combined `H_0` is `(Z/3)^(8q+17)` in these exact regressions.  Evaluation
surjects onto one `Z/3`, but already at `q=1` its `H_0` kernel is
`(Z/3)^24` and it misses all 2-primary `H_1`.  Thus the proposed finite-cone
replacement fails before the once-paid consumer stage.  No all-`q`
extrapolation is made.

`T4-REDUCED-ISOGENY-CONE-SPLITTING-AUDIT.md` tests whether the free homology
is only a removable zero-tail artifact.  After splitting all coordinate zero
tails and recording the remaining R-face `H_0`-kernel class, the reduced
cones still have

```text
q=1: B (H1,H2)=(60,17), R=(60,15);
q=2: B (H1,H2)=(90,31), R=(90,29)
```

over `Q`.  These are respectively the cokernel and kernel of the induced map
on positive homology, not contractible coordinate pairs.  The torsion
subgroup still has exponent `24`, while the whole reduced homology has no
finite order or exponent.  Hence even the explicit zero-tail reduction does
not produce the finite correction required by the isogeny replacement.

The whole-cone no-go is not the end of the comparison.  The later
`T4-CANONICAL-HOMOLOGY-MATCHED-CORE.md` constructs a label-defined exact
sequence

```text
0 -> K_f,q -> L_f,q -> P_f,q -> 0,
P_f,q=(phi_q)                         (with the natural zero R halo).
```

The actual degree-zero consumer core is `A_core=(3 phi_q)`.  Its
`shifted_f` columns generate exactly the same integral boundary lattice as
all six actual conormal roles, so the degree-zero cokernel, Smith data,
evaluation and `a=3` consumer are preserved.  The relative integral map
`F1=I,F0=3I` has

```text
H_i(Cone F)=0 for i>0,
H_0(Cone F)=(Z/3)^m,
m=4q+8 on B, m=4q+9 on halo-natural R.
```

Thus the relative core is a valid controlled isogeny even though the whole
complexes are not quasi-isomorphic.  Its exponent is `3`, its order is
`3^m`, and `m log 3=O(q)` is subcritical under the current Roy scaling.  It
is not a single cyclic charge.

The common-label section is not a chain section.  Its canonical failure

```text
C_lower=(I-s0 J0)d_L s1 : P_1 -> K_0
```

is nonzero and window-natural.  It represents
`[C_lower] in Ext^1(P,K)`.  `T4-DERIVED-STABILIZATION-AND-EXT-DIRECTION-AUDIT.md`
proves that contractible stabilization, mapping cylinders and elementary
expansions do not reverse this class into `Ext^1(K,P)`.  The next valid exits
are an evaluated integral Hom-complex nullhomotopy or a consumer-compatible
pushout through `P -> A_core`.

`T4-CANONICAL-EXTENSION-CLASS-SOLVER.md` evaluates the first exit exactly on
the checked packets.  For

```text
C_lower=d_K H1-H0 d_P,
```

the homology obstruction vanishes over `Q` for B/R and `q=1,2`.  Integral
solutions exist for B at both cutoffs, while R has a sharp mod-two augmented
rank obstruction: `99 -> 100` at `q=1` and `169 -> 170` at `q=2`.
Evaluation preservation is automatic because `epsilon_K=0`.  The coupling is
window-natural, but a window-natural choice of nullhomotopy solutions remains
open; no all-`q` extrapolation is made.

`T4-R-MOD2-EXTENSION-OBSTRUCTION-AUDIT.md` corrects the meaning of the earlier
single augmented-rank jump.  Since one appended right-hand-side column can
raise matrix rank by only one, that jump does not measure the number of
independent extension components.  Directly projecting to
`H1(P;F2) -> H0(K;F2)` gives obstruction rank `q` for every checked
`1 <= q <= 4`, with explicit persistent cycles and independent tail images.
The natural R halo and evaluation-zero contractible stabilization do not
remove this class.  The first class has exact integral order two; whether
`2[C_q]=0` integrally for `q>=2` remains open.  Thus coupling naturality,
obstruction persistence and a window-natural nullhomotopy family are three
different assertions, and no all-`q` theorem is claimed.

`T4-SELF-DUALITY-EXT-REVERSAL-NOGO.md` also closes the third proposed shortcut.
For a two-term complex, a shifted integral self-duality
`C ~= D(C)[1]` requires `chi(C)=0`, and contractible stabilization preserves
that Euler class.  On B/R at `q=1,2`, the kernel complexes have Euler classes
`(-16,-30)` and `(-11,-25)` respectively; simultaneous shifted self-duality
with the consumer core is therefore impossible on the current objects.
A Euclidean Riesz map does not repair the chain degrees, integral labels or
evaluation.  Any duality route would need noncontractible complementary
complexes carrying new homology and determinant costs.

`T4-CONSUMER-EXTENSION-EXT-LIFT.md` resolves the second exit more precisely.
The operation is not an ordinary pushout: it asks for `beta in Ext^1(A_core,K)`
with `F^* beta=alpha`.  In the present special case `F1=I,F0=3I`, such an
integral lift exists and is explicit:

```text
d_E=[[3phi,0],[C,R_K]],
F_tilde1=diag(I,I_K1), F_tilde0=diag(3I,I_K0).
```

It satisfies `epsilon_E F_tilde0=3 epsilon_L`, preserves the actual consumer
modulo three, has `H_i(Cone F_tilde)=0` for `i>0` and
`H_0(Cone F_tilde)=(Z/3)^m`, and is exactly window-natural for the checked
`q=1 -> 2` B/R packets (with the R halo).  Exact primitive evaluation instead
forces the minimal rational denominator three.  This closes the local Ext
transport interface, not the universal actual endpoint.

`T4-CANONICAL-MATCHED-CORE-BUDGET-AUDIT.md` then separates exponent from
determinant cost.  For B and R together the correction is
`(Z/3)^(8q+17)`: its exponent is `3`, but its full order is `3^(8q+17)`.
The actual constant consumer sees one already-owned quotient `Z/3`; its
residual kernel is `(Z/3)^(8q+16)` and has no emitted determinant-line
trivialization.  Nevertheless, with `q <= N^(6/5)` its honest full cost obeys

```text
log |T_core| <= (8N^(6/5)+17)log(3)=o(N^(27/20)),
```

with exact exponent margin `3/20`.  Thus the correction is numerically
subcritical.  The remaining obstruction is same-object `FINITE-OWNER` and
residual-kernel invisibility, not asymptotic size.

`T4-MATCHED-CORE-DETERMINANT-KERNEL-INVISIBILITY-AUDIT.md` rules out silently
removing that residual kernel from the current determinant ledger.  The exact
labelled relation is

```text
0 -> T_B -> T_R -> F_3{halo} -> 0.
```

The common-label pairing is unimodular, but B and R currently occur in an
ordinary direct sum, not in opposite determinant parity.  Alternating signs
in face maps are units and do not supply that parity.  Already at `q=1`, the
direct evaluation kernel is `(F_3)^24`.  The single R halo is an even sharper
witness: its evaluation weight is `27=0 mod 3`, while its determinant factor
is still `3`.  Thus consumer invisibility is not determinant triviality.
Only a same-endpoint based distinguished triangle placing `Cone(F_R)` and
`Cone(F_B)[1]` in opposite parity could cancel the common factors, and even
then one halo factor `3` remains.

`T4-BR-DISTINGUISHED-TRIANGLE-AUDIT.md` constructs that triangle on the
**relative matched-core object**:

```text
Cone(F_B) -> Cone(F_R) -> Cone(3:Z_halo -> Z_halo)
          -> Cone(F_B)[1].
```

It is based and window-natural, and proves relative determinant valuation
`v_3=1`.  This refines, rather than contradicts, the direct-sum statement:
the ordinary direct endpoint still contains the large kernel; the relative
endpoint changes the differential by the common-label identity incidence.
The new obstruction is evaluated.  Since `epsilon_R` restricts on the common
block to the primitive nonzero row `epsilon_B`, it cannot descend to the halo
quotient, even modulo three.  The triangle is also not yet embedded in the
emitted full four-face endpoint.  Thus determinant parity is closed on the
formal relative matched core, while actual evaluated relative incidence and
final-consumer factorization remain open.

`T4-EVALUATED-RELATIVE-CONSUMER-SPLITTING-AUDIT.md` removes the raw evaluation
quotient objection at the matched-core level without pretending that the full
endpoint has been built.  Primitive evaluation and the labelled constant
coordinate give a canonical integral splitting

```text
Cone(F_face)=Cone(3)_consumer direct-sum ker(g).
```

The B-to-R map is the identity on `Cone(3)_consumer`; after splitting that
summand first, the quotient of evaluation kernels is a halo `Cone(3)` generated
by `halo-3^(q+2)constant`.  Retaining one consumer and one halo therefore has
candidate determinant cost `9`, checked through `q=6` and window-natural on
the audited transitions.  This is stronger than the formal relative cost `3`,
but it is still only a matched-core result.  In the literal complexes the R
kernel has five extra target directions, with rational homology change
`(delta H0,delta H1)=(3,-2)`; they are not a contractible two-term gap.  Their
higher-face incidence and the actual four-face embedding remain open.

`T4-LITERAL-FIVE-DIRECTION-HIGHER-FACE-NOGO.md` computes the exact type of
that gap.  Uniformly in the translated top-collar template its Smith form is
`diag(1,2,0,0,0)`, so the degree-zero cokernel is
`Z^3 direct-sum Z/2`.  The existing four-face complex is a split product and
`Tot(K_four-face tensor D)` deformation-retracts integrally to `D`; product
totalization therefore preserves, rather than kills, this cokernel.  The
window transition supplies a genuine partial repair: its `I-T` telescope has
unit pivots on the three structural-zero free classes.  The two active
jet-two rows move by identity, leaving one transition-persistent nonzero
mod-two class.  The higher-face obligation is therefore narrowed to a typed
non-product corner incidence with odd image on that class, compatible with
square-zero, evaluation and unique factor-two ownership.

`T4-MINIMAL-ODD-CORNER-INCIDENCE-AUDIT.md` and
`T4-PERSISTENT-JET-SATURATION-ABSORPTION-AUDIT.md` sharpen that projected
statement on the complete repaired R endpoint.  If
`e_q=e_(q+2,1,2)`, exact lattice membership for every `q>=1` gives

```text
e_q,2e_q,4e_q notin im_Z(d_R,q),   8e_q in im_Z(d_R,q),
e_q in im_Q(d_R,q),                epsilon(e_q)=0.
```

Thus the persistent `Z/2` collar class is the projection of an exact
order-eight class, not an independently owned factor two.  The formal
minimum corner `partial c_d=e_(d,1,2)` is evaluation-zero, window-natural and
square-zero, but a mod-two orbit invariant proves that it is outside the
integral closure generated by the existing production, relation, product
four-face and window incidences.  It is therefore a useful minimal model, not
an emitted geometric supplier.

Canonical saturation supplies the conservative positive route.  With
`B_q=im_Z(d_R,q)`, the lattice

```text
B_q^sat=(B_q tensor Q) intersect C_0(q)
```

contains `e_q`, remains in the evaluation kernel, and is functorial for every
integral window map carrying `B_q` into `B_(q+1)`.  Hence no odd corner is
logically required by the torsion-free `H_0` consumer.  The removed factor
eight is charged once to `B_q^sat/B_q`.  The all-`q` theorem uses a fixed
fourteen-term boundary of `l1` norm `189` and a mod-eight annihilating
character.  What remains open is identification of this canonical quotient
with the actual relation-prime coordinate lattice.

`T4-CANONICAL-SATURATED-H0-ACTUAL-COORDINATE-IDENTIFICATION-AUDIT.md`
turns that last phrase into an exact interface.  An integral augmentation
`rho:C_0->L_T` with `rho d=0` always induces a unique comparison

```text
bar(rho):C_0/B^sat -> L_T.
```

It is an isomorphism exactly when `ker_Z(rho)=B^sat` and
`rho(C_0)=L_T`.  Rational exactness closes the kernel condition but not the
primitive-image condition.  For the prime relation `(2X-Y)`, a cleared monic
lattice has comparison Smith factors `diag(1,2,...,2^T)` while preserving the
constant and evaluation.  Thus boundary saturation `B^sat/B` and coordinate
image defect `L_T/rho(C_0)` are distinct owners.  The remaining supplier is
now precise: emit the complete actual `rho`, prove rational exactness, and
prove all induced comparison Smith factors are one.

Two further audits delimit how this interface behaves.  First,
`T4-RESIDUAL-EIGHT-OWNER-PROPAGATION-AUDIT.md` proves that the moving terminal
owner is not one persistent `Z/8`: under `q->q+1` the old terminal generator
maps as `Z/8 -> Z/2` with kernel of order four, while a new terminal `Z/8`
appears.  The emitted coordinate projection `j0` does not repair `rho`; it
sends a literal boundary to an exact order-three class in the actual core.

Second, `T4-ACTUAL-RHO-MONIC-PRODUCT-SUBCLASS-AND-CONORMAL-BARRIER.md`
closes actual-coordinate identification for the integral-monic,
window-strict Schreyer, split-four-face subclass: `bar(rho)` is the identity
and all Smith factors are one.  On the complete `144 x 1164` conormal
endpoint, however, the displayed evaluation row has `lambda d_1` with 24
nonzero entries and content three.  A target concentrated in degree zero is
therefore impossible.  The earliest missing typed data are `G_1`,
`delta_G`, and `rho_1`, satisfying `rho_0 d_1=delta_G rho_1`.

`T4-ACTUAL-CONORMAL-MINIMAL-DEGREE1-TARGET.md` now supplies those data for
the scalar evaluated endpoint.  The unique minimal primitive rank-one target
is

```text
G_1=Z --3--> G_0=Z,
rho_0=lambda,       rho_1=(lambda d_1)/3.
```

The literal matrices satisfy `rho_0 d_1=3 rho_1` and `rho_1 d_2=0`; both
component images are primitive, the known order-three source class maps to
the generator of `Z/3`, and adjacent labelled windows are natural on the
audited transitions.  This closes the evaluated chain-map defect.  It does
not close actual-coordinate descent: this target has `H_0=Z/3`, whereas
`L_T` is torsion-free.

`T4-ACTUAL-CONE3-ALL-WINDOW-THEOREM.md` removes the remaining cutoff
quantifier caveat from this scalar subfield.  For every `q>=0`, the fixed
role factorization

```text
(3,-9,0,0,-3,9)=3(1,-3,0,0,-1,3)
```

gives primitive rows with `rho_0,q d_1,q=3 rho_1,q` and
`rho_1,q d_2,q=0`.  The formula is natural for literal inclusions and scales
by three in both degrees under diagonal translation.  The torsion-free
actual-coordinate map and arbitrary-prime `P_N,C_N,R_N` remain open.

`T4-MOD2-CORNER-EXTERNAL-MECHANISM-AUDIT.md` records a second, conditional
homological tool.  On a literal evaluation-kernel complex, the odd Koszul
face `Cone(3 id)` kills every finite two-primary homology class naturally.
This is derived reduction modulo three, not a quasi-isomorphic stabilization:
it can create three-primary cost and discard information away from three.
It is admissible only after constructing the literal kernel embedding, a
unique owner for its new cost, and a proof that the final CommonRoy consumer
factors through that changed endpoint.  None of those same-object conditions
is currently closed.

`T4-LITERAL-BR-INTEGRAL-ROW-LATTICE-INTERSECTION.md` supplies a second assembly
route before rational role comparison.  Exact HNF/Smith regressions for
`q=1,2,3` prove

```text
L_B(q) intersect L_R(q) = L_c(q) over Z,
[Sat(L_c(q)):L_c(q)]=2.
```

Thus the literal common object is an integral row-lattice intersection even
though the common-labelled rows are not entrywise identical.  The unique
missing saturation coset lies in neither full face lattice, so the
intersection is exactly `L_c`; this gives a literal Mayer--Vietoris common
lattice.  It is not a based labelled direct summand, and its saturation factor
`2` has a different owner from the actual-role denominator `3`.  An all-`q`
proof, bounded-height based maps, higher face/corner incidence, evaluation
compatibility and unique ownership are still required.

`SCHANUEL-EXTERNAL-THEOREM-SUPPLIER-AUDIT.md` checks whether this remaining
bridge can be imported from an unconditional theorem.  Ax--Schanuel and its
Hodge variants retain useful jet-rank/family methodology but do not specialize
to arbitrary constant tuples with the needed arithmetic endpoint.  The
Huber--Wuestholz theorem controls linear relations among 1-periods, whereas
the toric generalized-period algebraic-independence statement needed here is
Schanuel-equivalent; the full exponential-period statement remains
conjectural.  Six exponentials is existential and cannot select the present
consumer.  Tensor Euclidean geometry supplies a valuable shared-label
once-paid-owner diagnostic, but no integral lattice, Smith invariant,
placewise valuation or product formula.  Thus no audited external theorem
directly closes the same-object finite owner, evaluated endpoint or Gate I;
the non-circular transferable parts are retained only as design constraints.

`SCHANUEL-EXTERNAL-INTEGRAL-RHO-AND-PLUCKER-SUPPLIER-AUDIT.md` narrows the
external boundary further.  Integral monic Groebner--Schreyer theory does
justify the positive strict subclass above, but localization over `Z[1/D]`
does not remove Smith defects at primes dividing `D`.  Artin--Rees supplies
eventual filtration control, not primitive image; Spencer exactness requires
an involutive symbol and likewise does not provide integral primitivity.
LGV/network positivity applies to the already-isolated pure top-additive
block, but the final T2 annihilator has neither a fixed nonnegative network
nor a proved positroid cell.  Ordinary Pluecker relations guarantee that
some coordinate is nonzero, not that `p01,p23,p24,p47` are all nonzero.
Thus these external theorems sharpen the hypotheses but do not close the two
active suppliers, and no Schanuel-equivalent input is used.  The Pluecker
supplier was subsequently closed internally by
`T2-DEFECT-SEVEN-LAYER-PSI-THEOREM.md`: exact odd/even reverse solves and
shifted coefficient positivity prove `p01*p23*p24*p47 != 0` for every
`B>=5`, without finite-sample extrapolation.  The remaining T2 obstruction is
changing-mode global energy.

## 5. Conditional first blocker after CRC-1

If (4.1) is assumed, `T4-ACTUAL-TO-WEIGHTED-GRAM-TYPED-INTERFACE.md` shows
that the first internal T2 premise is a weighted assembly `A_N` plus a
positive form on its invisible kernel.  Only this defines a positive
stabilized-source `G_T2,N`.  The first external premise is then the augmented
based chain comparison.  In the current block notation it is the actual
all-cutoff extension statement

```text
d_N C_N = P_N X'_N + Y'_N R_N,
lambda_raw Y'_N + d_N lambda_ext = 0,
d_N divides the already recorded D_fin(N),
log(1+||X'_N||_1)+log(1+||Y'_N||_1)=o(N^u),              (5.1)
```

equivalently explicit stabilized based maps `S_N,T_N` for the augmented
endpoint, preserving the primitive constant and evaluation.  Only after
(5.1) is supplied is the pullback

```text
G_pull,N = S_N^T G_T2,N S_N                                      (5.2)
```

a well-typed same-object metric statement.  Thus the conditional dependency
order is

The same audit also proves that evaluation targets compare by
`Cone(3)->Cone(1)` with `(F1,F0)=(3,1)`, not by an identity on `Cone(3)`;
this target map does not replace the torsion-free actual-coordinate `rho`.

`T2-WEIGHTED-ASSEMBLY-ADJACENT-WINDOW.md` now closes the abstract adjacent
assembly prototype on one source object:

```text
G_F=A^T G_W A+K,   ker A=the invisible stabilization.
```

It also replaces products of local operator norms by an additive
cap-to-bottom metric-defect telescope.  The corresponding RH A15 theorem
records the general positive-definiteness criterion `ker A intersect ker C=0`
and its once-paid determinant owner.  These are method and prototype results:
the actual stabilized T2 source, rank-28 defect, caps and accumulated defect
bound remain open.

`T4-ADJACENT-EXTERNAL-TYPED-DIAGRAM.md` supplies a complementary exact
boundary.  Every fixed window admits simultaneous endpoint, torsion-free
coordinate, evaluated-chain and Gram squares.  For the naive adjacent
inclusion, however, `rho_1 I_0=0`; the integral section of `rho_0` forces any
commuting `J_01` to be zero.  Thus the current top-row coordinate quotient
cannot persist injectively under window growth.  A stable normal-form lattice,
forward halo, reverse transition or mapping telescope is required.

```text
actual all-window K_N
 -> weighted assembly A_N plus positive kernel complement
 -> augmented extension/based maps S_N,T_N
 -> actual positive Gram G_T2,N and pullback
 -> WeightedTerminalEstimate(N)
 -> CRC-7 and the Gate I net inequality.                                  (5.3)
```

The local all-parity reciprocal Pluecker estimate is not a supplier for the
first two arrows in (5.3).

## 6. Existing no-go results and their exact scope

Three exact obstructions rule out shortcuts but do not prove that every
possible stabilized bridge is impossible.

1. The repaired literal B/R attachment has primitive constant-image ideal
   `Z E`, whereas the actual T2 endpoint has `3 Z E_T2`.  A based augmented
   diagram fixing the scalar coordinate would preserve this positive
   generator, so a direct identification is impossible (`1 != 3`).
2. After splitting that primitive T4 constant block, the reduced literal
   map is not a based direct summand of the actual endpoint; its free-cokernel
   and 2-primary Smith data disagree.  A genuine extension map is required.
3. Smith data do not determine the T2 metric.  Reweighting the constant
   `A1` source block leaves the integral endpoint and consumer fixed while
   changing leverage.  Therefore the standard Euclidean Gram of
   `Phi_actual` cannot be renamed `G_T2`.

These no-go results establish the order in (5.3).  They do not refute
`UniversalActualSaturatedEndpoint`; they refute direct or invariant-only
bypasses.

## 7. RH methodology that transfers

The immediately transferable RH tool is the combined
`outer-quantifier-prefix + same-object-key + four-ledger artifact join`
audit used in A1/A2/A6, with the A3 unique-charge column attached.  Applied
here it requires one row keyed by (2.2) to carry simultaneously:

```text
source construction and exact quantifier prefix;
integral/finite Smith ledger;
archimedean T2 metric ledger;
evaluation/Roy-smallness ledger;
the unique owner of every denominator and height cost.                    (7.1)
```

This is a transferable proof-engineering theorem schema, not a new
transcendence theorem.  Its useful prediction is falsifiable: any proposed
Gate I closure that cannot emit one row with the full key (2.2), or changes
the order of `p,N,P_N`, fails before exponent optimization.  The present
audit is exactly such a failed join at `CRC-1`.

The RH chain-composition lesson also suggests the mathematical construction
route: build a chain-indexed extension certificate whose contraction,
normalization, metric and charge owner live on one indexed family.  It does
not license inferring that certificate from separate local estimates.

## 8. Status boundary

```text
fixed Phi_actual finite algebra/Smith/Euclidean prototype       CLOSED;
CRC-1 finite forward-closed complex subfield                    CLOSED;
CRC-1 canonical saturation/primitive/adjacency implications     CLOSED;
residual jet class: exact order 8 for all q>=1                  CLOSED;
canonical saturation absorption/evaluation/window functoriality CLOSED;
actual-coordinate saturated-H0 identification                  OPEN;
minimal degree-one scalar evaluated target Z--3-->Z, all q      CLOSED;
UniversalActualSaturatedEndpoint (4.1)                         OPEN;
conditional augmented extension / S_N,T_N (5.1)               OPEN;
same-object weighted Gram pullback (5.2)                       OPEN;
global WeightedTerminalEstimate                                OPEN;
T2 shared-mode seven-layer integral lattice bundle              CLOSED;
T2 all-B total defect rank-28 primitive attachment              CLOSED;
T2 all-B seven-layer projection incidence                       CLOSED;
T2 changing-mode/cap-to-bottom energy                           OPEN;
CommonRoyCertificate / Gate I                                  OPEN;
Schanuel conjecture                                             NOT PROVED.
```

The accompanying JSON and checker verify that this audit preserves the
source anchors, quantifier order and dependency order.  Their `PASS` is an
audit-integrity result only.

## 9. Stable coordinates, fixed collar, and the correctly typed T2 chain

The literal adjacent inclusion still induces the zero map on the saturated
free quotient, but this is no longer an absolute persistence obstruction.
Diagonal translation of both source and target labels gives a primitive
recentered transition `J=I2`, exact Gram restriction, and multiplication by
`3` on both degrees of the evaluated target.  The lost left collar is not an
uncontrolled tail: one fixed integral elimination proves, for every `q`,

```text
Phi_(q+1) ~ I4 direct-sum Phi_q plus 2 zero source columns,
P_(q+1)   ~ I4 direct-sum P_q   plus 32 zero source columns,
a1_(q+1)  ~ 3I4 direct-sum a1_q plus 32 zero source columns.
```

The fixed identities `B ker(A)=A X` and `B X=0` make the residual extension
class zero and prevent propagation beyond one collar.  The raw collar is
primitive, while the actual collar has Smith factors `(3,3,3,3)`.  This is
not an `O(1)` once-paid charge: the finite 3-length is exactly `4q+6` and the
endpoint potential is `(4q+6)log 3`.  It must be proved subcritical in the
actual Roy scale or canceled by an opposite same-basis Archimedean endpoint.

The T2 source typing is also corrected.  The 45-dimensional seven-layer
object is a Pluecker exterior state, not a linear observation of the raw
`20B+14` coefficient source.  The actual chain is

```text
det S_top(B) -> wedge^4 -> D_B -> wedge^2
 -> true changing-mode second compounds -> beta_B -> Q.
```

Restricting the natural compound Grams to its actual image line gives the
exact potential `Phi_k=(1/2)log(q_k)` and telescopes the full line-map norm
to `|Delta_B|^2/q_top`.  This avoids products of ambient operator norms.  It
does not prove central transversality, bottom closure nonvanishing, or the
transverse full-source Gram.  Central survival is exactly
`rank(K_B U_B)=2`; ambient rank data do not imply it.  Bottom nonvanishing is
the fixed-Schubert condition `det(F Z_B)!=0`; conditional reciprocal height
`exp(-O(B log(B+1)))` is already closed.  Moreover, the
termwise ambient Loewner-positive route is refuted: every legal changing-mode
transfer has an expanding exterior direction.

Consequently CRC-1, Gate I, and Schanuel remain open.
