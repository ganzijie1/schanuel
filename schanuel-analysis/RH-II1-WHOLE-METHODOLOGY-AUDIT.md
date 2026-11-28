# RH II1: whole-methodology audit of iterated-theta forced divisibility

Date: 2026-11-25

## 0. Scope, evidence, and the corrected claim

This audit concerns the complete *method* used by the active II1 route, not
the number of declarations already read.  It tracks seven assets:

1. supplier--consumer causality;
2. object and normalization transport;
3. constants and exponent budgets;
4. reusable interfaces;
5. failure certificates;
6. special-input boundaries;
7. formal and computational tools.

Evidence labels follow `RH-INTERFACE-FIDELITY-METHODOLOGY.md`:

- **S1**: source declaration and local type read;
- **S2**: direct supplier/consumer use checked;
- **S3**: the active RH route checked through its assembly consumer;
- **S4**: focused compiled closure checked.

The active route below is **S3, not S4**.  No full Lean build was run for this
audit.  The exact conclusion is therefore:

> The active source route from a generator-wise period valuation to
> `WordFacts` and then `LinkDIVt` is reconstructed, including its lattice
> shift, dual-containment, height, slope, and threshold budgets.  This does
> not close every descendant of the theta/CM/abelian-scheme suppliers, and
> does not establish compiled all-declaration closure.

The phrase "iterated theta lift gives strong divisibility" compresses five
different mechanisms.  The source does not contain one theorem that performs
all five at once.

## 1. Supplier--consumer causal graph

### 1.1 Upstream theta/period supplier layer

The theta-specific portion constructs the local predicate eventually exposed
as

```text
LocalQuadraticParts.adm2 D L.
```

The source audit in `RH-LEAN-TOP-CHAIN.md` traces its active family provider as

```text
closed_family_admissible_twist_link_alt
  -> Adm2InU
  -> l2_bound_of_inputs / famU
  -> adm2.
```

Its three place classes are not interchangeable:

```text
level prime
  -> sharp twisted/untwisted column valuations;

two type/generator primes
  -> period_integral_at_typePrime
  -> theta-jet integrality + all-column estimate;

all remaining finite places
  -> pairing integrality + served-orbit column estimate.
```

The generator-prime route is supplied by

```text
RX -> RowPin -> TiesAt -> UsedTuplesBoundByConstant(1),
```

not by an unrestricted invocation of the older full Proposition-C interface.
The level-prime route passes through the five point laws, normalized theta
vectors, integral jet moments, lowest-alcove Weyl simplicity, and the
conjugate/level-prime kernel estimates.  The analytic theta mean and its
normalization use the eta/Weber and Chowla--Selberg branches.

This layer is theta/CM specific.  The next layers are mostly generic number-
field lattice mechanisms.

### 1.2 Period generators to all lattice vectors

The exact source is

`Formalism/LocalToGlobal/GroupLattices/ServJointF.lean`.

`perToVal2F` consumes:

- a tied column bridge `ColBrF.Tied` identifying `Dc.Pt` with the algebraic
  period column `perCol`;
- `CutUp`, which expands an allowed vector into finitely many integral
  generators;
- a zero-or-high-valuation statement on those generators.

It then performs `Submodule.span_induction`.  Addition and multiplication by
ring integers preserve the predicate `VGeq`; hence the generator property
becomes a property of the full coordinate lattice.  `val2AllAtRF` obtains the
generator property from `adm2`, uses `nu_into` to place the coordinate lattice
inside the geometric lattice, and selects the local tuple attached to the
height-one prime.

The output is the actual `DivInputsR.val2` clause:

```text
Pt(phi,F)=0  or  sg(w) <= vw_w(Pt(phi,F))
```

for every `phi` in `Nu` and every relevant local column `F`.

### 1.3 Valuation data to the shifted lattice

The object conversion is in

```text
Formalism/LocalToGlobal/Divisibility/Inputs.lean
Formalism/QuotientMetricDivisors/DivIntoDualShift.lean
Formalism/QuotientMetricDivisors/
  HermitianTwistDivisors/TwistedLatticeNaturality.lean.
```

For a real target function `sg`, the route forms

```text
shiftZ sg  := floor(sg)                         : place -> Z,
shiftIdeal := product_w p_w^(-shiftZ sg w)      : fractional ideal,
shiftLat   := shiftIdeal * Nu                    : integral lattice model.
```

`shiftEx` is substantive.  Finite support makes the fractional-ideal product
well-defined; local elements with prescribed valuations identify every
localization; `shift_eq_of_locP` proves uniqueness from equality at all
height-one primes.  It also proves the shifted object is still a lattice.

Thus no arbitrary representative of a local valuation class is carried
forward.  The globally transported object is the unique fractional-ideal
shift of `Nu`.

### 1.4 Shifted valuations to dual containment

The exact chain is

```text
IndefColsR.intoDual
  -> divisor_into_dual_shift
  -> shift_pairing_formula
  -> divisor_into_dual_lattice
  -> mem_range_of_vw_nonneg.
```

`shift_pairing_formula` transfers a zero-or-high valuation inequality from
`Nu` to a nonnegative valuation inequality on the shifted lattice.  The
rounding comparison is explicit: `divClausesR_of` supplies
`Int.floor_le_ceil` when passing from the real threshold to the integral
shift.

`divisor_into_dual_lattice` then works prime by prime.  The matrix identity
relating `Pt` to the global bilinear form and the local description of the
target lattice reduce membership to nonnegative valuations.  Finally,
`mem_range_of_vw_nonneg` uses height-one factorization of a principal
fractional ideal to recover membership in the ring of integers.  This yields

```text
forall phi in shiftLat Nu sg,
  col.B(phi) in dualLat(RR).
```

The global containment is therefore not inferred from a numerical height
bound.  It is an integrality theorem assembled from every height-one
localization.

### 1.5 The four `DivClausesR` outputs

`ConstantGeTwentyEight.lean:divClausesR_of` consumes `DivInputsR` and returns
four logically distinct clauses:

1. shifted-lattice dual containment;
2. a positive archimedean majorant `cu(v)` for the squared operator norm,
   whose mean log is exactly `R.hu - meanLog(kappa)`;
3. the global slope inequality
   `muCC - meanLog(kappa) + hu - 2*Fo <= rhs`;
4. the exact change of `muDef` under the integral lattice shift.

Clause 1 uses `shiftEx` and `intoDual`.  Clause 2 uses the coupled column
chain, `height_chain_atR`, `nP`, `nKcb`, and `HtNums.le_hu`.  Clause 3 uses
the base Bost bound, the passage estimate, the main-term cancellation, and
the numerical absorption record.  Clause 4 uses `shiftMu`, whose proof first
computes every local index and then sums the exact covolume change.

No one clause proves another.  In particular, finite-place divisibility is
not being counted twice as an archimedean norm estimate.

### 1.6 Clauses to `WordFacts` and the final consumer

`RecBridge.lean:wordFacts_of_face` transports the four coordinate clauses
through:

- `eNu` and `eRR`, the coordinate equivalences;
- `HLatTie`, identifying both lattices and both metric frames;
- `hBk`, identifying the coordinate pairing with the abstract word pairing;
- the exact height, slope, `Fo`, and right-side ties.

Its output has exactly three fields:

```text
1. (Nu.L).map(Bk) <= cc;
2. Bk != 0 -> htMap(Bk) <= div.h;
3. RR.muDual + div.h - Fo <= MAIN + controlled error.
```

`DivisionPackageFace.wordFacts` is the real package consumer.  It constructs
`DivInputsR` by adjoining `val2AllAtRF` to `DivInputs0R`; it does not merely
project a pre-existing divisibility field.  `linkDIVt_of_rowsF` then chooses
one common eventual threshold and combines every word's `WordFacts` with
the complement, frame-number, rationality, and zero-above bounds.  The
downstream route is

```text
DivisionKernelConstantBounds
  -> DivisionKernelConstantBounds.toT
  -> linkDIVt_of_bridge_kernel
  -> closed_linkDIVt_of_closed_bridge_kernel
  -> topDesWin.
```

This is the supplier--consumer closure established at S3.

## 2. Object and normalization transport graph

The following diagram records types as well as names.  Skipping any arrow
would identify mathematically different objects.

```text
theta/CM period column perCol in the ambient complex realization
  | ColBrF.Tied.dcPt + embLL injectivity
  v
algebraic coordinate Pt(phi,F) in the number field LL
  | adm2 on generators + CutUp + span induction
  v
local alternative: Pt=0 or sg(w) <= vw_w(Pt), for phi in Nu
  | shiftZ=floor(sg), finite support
  v
fractional divisor shiftIdeal(shiftZ)
  | idealSmul + shiftEx uniqueness
  v
coordinate lattice shiftLat Nu sg
  | pairing identity + local target-lattice description
  v
nonnegative valuation of B(phi,x) at every height-one prime
  | principal fractional-ideal factorization
  v
B(phi) in dualLat(RR)
  | eNu/eRR + HLatTie + hBk
  v
(D.div.Nu u).L.map(Bk) <= D.div.cc in WordFacts.
```

The parallel metric transport is

```text
coordinate frames Xc, XE and coordinate pairing col.B
  -> opNormAt and height_chain_atR
  -> exact-mean positive majorant exists_cu
  -> htLink
  -> HLatTie metric equalities
  -> abstract htMap(D.div.Bk).
```

The slope transport is

```text
Nu --shiftIdeal--> shiftLat
  -> local index idx(w) = -rank * shiftZ(w)
  -> lcv change = -2 rank * sum_w lw(w) shiftZ(w)
  -> muDef change = +2 sum_w lw(w) shiftZ(w)
  -> coordinate/abstract metric tie
  -> RR.muDual + div.h - Fo budget.
```

The normalization invariant is therefore: **valuation gain, lattice shift,
dual containment, archimedean height, and slope charge all refer to the same
shifted lattice and the same pairing after explicit ties**.

## 3. Constant and exponent budget graph

### 3.1 Finite-place rounding budget

`sgRec L u` is the word/place valuation target.  The actual lattice divisor
uses `shiftZ = floor(sgRec)`.  This has two consequences:

- dual containment needs only `floor(sg) <= ceil(sg)` together with the
  generator valuation bound;
- `shiftMu` charges the exact integer divisor `shiftZ`, not the unrounded real
  target.

Any comparison with the desired real main term must therefore keep the
rounding defect elsewhere in the divisor inequality.  Replacing `floor(sg)`
by `sg` inside the lattice object would be ill-typed and mathematically false.

### 3.2 Archimedean norm budget

For a nonzero column pairing, `height_chain_atR` gives pointwise

```text
log ||B||_v^2
 <= hPn + sum(step sizes at v)
    - log kappa(v) - min_eigenvalue_log(v).
```

`nP` controls the terminal map and `nKcb` controls all internal coupled maps.
`HtNums.le_hu` averages the terminal and internal losses and absorbs the
rank, theta, coefficient, and covolume tails.  `exists_cu` applies one common
positive correction, so

```text
mean_v log cu(v) = hu - meanLog(kappa)
```

is an equality, not an additional inequality loss.

### 3.3 Slope and divisor budget

Write

```text
mu0 = base.muCC - meanLog(base.kappa).
```

The audited inequalities are:

```text
mu0 <= boundBR,
3*de*(mu0 + hh + 28*la) + 28*la <= 1 + C0*(m*lam0),
de >= 0,       3*de*Q <= 1,       Q >= 1,
boundBR + hh + 28*la <= Q,
la <= lam0,    28 <= C0.
```

The constant `28` occurs twice and is not decorative: once inside the
passage term multiplied by `3*de`, and once as the additive terminal charge.
`L3main` isolates the principal exponent sum; `errB` absorbs the level-three,
bad-place, bordered-minor, and twisted-place errors.  `R.divIneq` performs the
main-term cancellation.

At the record bridge the final numerical enlargements are explicit:

```text
50*C0 + 10 <= C,
60*ce       <= C,
1           <= Cabs,
x^eps       <= x^(Cabs*eps).
```

Thus the two displayed final losses are

```text
C * card(TT) * a * La,
C^2 * m * (B0+Nc) * x^(Cabs*eps).
```

### 3.4 Family threshold budget

`linkDIVt_of_rowsF` chooses the maximum of the thresholds for:

```text
package, complement-3, frame height, complement-2, complement count,
Bu rationality, RR fullness, La nonnegativity, adm2, CutUp,
the row-family threshold, and Fm.x1+1.
```

The common constant is

```text
max (max C1 C3) (max C2 0).
```

This proves eventual uniformity across all words and the selected family
member.  It does not prove a bound at small `x`, nor does this local assembly
by itself prove how a tower of approximately `sqrt(x)` theta lifts is
normalized.  The iteration length belongs to the outer RH architecture.

## 4. Reusable interfaces and paradigms

### 4.1 `GeneratorValuationCompiler`

Reusable contract:

```text
generator representation + integral coefficients
+ zero-or-high valuation on generators
-> zero-or-high valuation on their integral span.
```

The proof tool is span induction with a valuation predicate stable under
addition and integral scalar multiplication.  Theta functions are one
supplier; the compiler is not theta-specific.

### 4.2 `FiniteDivisorShift`

Reusable contract:

```text
finite-support integer valuation function
-> unique fractional-ideal shifted lattice
+ exact local index and slope-change formula.
```

This is the correct replacement for choosing unrelated local scalars.  It
preserves one global lattice object across all places.

### 4.3 `ValuationToDualContainment`

Reusable contract:

```text
local pairing identity
+ nonnegative valuation at every height-one prime
+ local description of the target lattice
-> global dual-lattice containment.
```

This is a local-to-global integrality compiler over a Dedekind domain.  It is
strictly stronger than a norm estimate and can feed a product-formula or
slope argument.

### 4.4 `ExactMeanMajorant`

Reusable contract:

```text
pointwise positive upper bounds
+ an upper bound for their average logarithm
-> positive majorants with a prescribed exact mean logarithm.
```

The common correction used by `exists_cu` avoids accumulating a separate
normalization error at every place.

### 4.5 `CoordinateFactsToAbstractWordFacts`

Reusable contract:

```text
coordinate lattice facts + metric ties + pairing tie + scalar identities
-> basis-independent containment, height, and slope facts.
```

This interface makes normalization obligations explicit and prevents an
estimate proved for one coordinate model from silently migrating to another.

### 4.6 Provider-typed arithmetic budget

The II1 budget has four provider types:

- `VALUATION`: `adm2`, `val2AllAtRF`;
- `EXACT-LOCAL-GLOBAL`: `shiftEx`, `shiftMu`, dual containment;
- `ARCH-NORM`: `nP`, `nKcb`, `HtNums.le_hu`;
- `NUMERIC-ABSORPTION`: `Q`, `C0`, `ce`, `Cabs`, eventual maxima.

A wrapper that merely stores these providers receives no independent proof
credit.

## 5. Failure certificates and rejected shortcuts

### 5.1 Name-based false lead: `annColength`

`annColength` has no active consumer in the forced-divisibility route.
The active column-kernel chain uses `lenChain`, `selRelax`, `mid_bound`, and
the injected column-kernel bound.  A theorem whose name resembles
"annihilator divisibility" is not evidence for II1.

### 5.2 Constructor-as-proof error

`DivisionInputsWithoutNorm.ofRows` and `DivisionPackageFace.ofOpen` are
record assemblers.  They copy `nP`, `nKcb`, `ArithAt`, lattice ties, and
numerical witnesses supplied elsewhere.  Treating either constructor as the
mathematical proof would hide the load-bearing suppliers.

### 5.3 Unused nearby descent branch

`HtNums.hPn_le_hA -> third_descent_inequality` is proved but is not consumed
by the active final route.  The active height consumer is
`HtNums.le_hu -> height_bound_at_set`.  The unused branch cannot be counted
as closure evidence for the active budget.

### 5.4 Zero pairing is a genuine branch

`WordFacts` states the height estimate conditionally on `Bk != 0`.
`divClausesR_of` separately handles `col.B=0` when constructing the positive
majorant.  Dropping this branch would take `log 0` and invalidate the height
argument; proving dual containment alone does not establish nonvanishing.

### 5.5 Finite support cannot be omitted

Without finite support of `shiftZ sg`:

- `shiftIdeal` is not the finite fractional-ideal product used by the proof;
- `shiftEx` cannot invoke the same factorization and lattice argument;
- `shiftMu` cannot justify the finitely supported sum manipulations.

This is a structural, not cosmetic, hypothesis.

### 5.6 Generator estimates are not lattice estimates

`adm2` is generator-wise.  `CutUp`, the tie to `Pt`, and span induction are
all required before it can feed dual containment.  Omitting them is exactly
the object-drift error this audit is designed to prevent.

### 5.7 Local valuations are not yet global integrality

The step from all local inequalities to the dual lattice additionally uses:

- the matrix/pairing identity;
- the glued local description of `RR`;
- principal fractional-ideal factorization.

No product-formula slogan substitutes for these arrows.

### 5.8 Wordwise closure is not tower closure

`DivisionPackageFace.wordFacts` proves the three facts for one word, and
`linkDIVt_of_rowsF` makes the thresholds uniform over the finite word family.
This does not alone prove that every per-lift loss remains amortized along an
outer chain of length `O(sqrt(x))`.  Any migration must separately audit the
outer iteration and its normalization.

### 5.9 Semantic geometry remains a boundary

The immediate composition of `ThetaUnifAV` has been read, but roughly forty
analytic/algebro-geometric component proofs remain in the all-declaration
frontier.  Numerical packages derived downstream must not be upgraded to an
unqualified claim that every intended geometric model has been reconstructed.

## 6. Special-input and portability boundaries

The generic middle compiler still has exact hypotheses:

| boundary | why it is used |
|---|---|
| number field and its Dedekind ring of integers | height-one factorization, localizations, fractional ideals |
| finite support of the shift | global fractional-ideal product and finite slope sum |
| full lattices and positive rank `a>0` | shift remains a lattice; `muDef` division by rank |
| unit determinants of metric frames | positive operator norms and coordinate/metric transport |
| totally complex field | the active mean/slope normalization and factor-of-two place conversion |
| `CutUp` | finite integral generator expansion |
| `adm2` | theta-specific generator valuation input |
| `NprimeDef` and `nu_into` | identifies the coordinate lattice inside the intended period lattice |
| `ColBrF.Tied`, `HLatTie`, `hBk` | prevents period, lattice, metric, and pairing objects from drifting |
| matrix identity and local `RR` specification | converts period valuations into pairing integrality |
| eventual family thresholds | the theorem is asymptotic; no small-parameter statement is supplied |

The upstream supplier has narrower boundaries still: CM data, normalized
theta lines, selected level/type primes, integral jet moments, self-dual
lattices, lowest-alcove Weyl simplicity, and special eta/Weber/period
normalizations.  Those hypotheses should not be advertised as a generic
feature of arbitrary functor iteration.

The transferable core starts only after the zero-or-high valuation predicate
has been supplied.

## 7. Formalization and computation tools

### 7.1 Exact source anchors

The principal declarations checked directly are:

| role | source declaration |
|---|---|
| generator/span valuation | `GroupLattices/ServJointF.lean`: `perToVal2F`, `val2AllAtRF` |
| input and four-clause types | `Divisibility/ConstantGeTwentyEight.lean`: `DivInputs0R`, `DivInputsR`, `DivClausesR` |
| four-clause assembler | same file: `divClausesR_of` |
| shifted lattice definitions | `Divisibility/Inputs.lean`: `shiftZ`, `shiftLat` |
| shift existence/uniqueness | `QuotientMetricDivisors/.../TwistedLatticeNaturality.lean`: `shift_existence` |
| exact slope shift | same file: `shift_slope_mu` |
| valuation-to-dual bridge | same file: `shift_pairing_formula`, `divisor_into_dual_shift` |
| all-local-valuations integrality | `QuotientMetricDivisors/.../DivIntoDual.lean`: `divisor_into_dual_lattice`, `mem_range_of_vw_nonneg` |
| concrete pairing consumer | `IndefiniteForms/PairingConditionOfInverseMatrixIdentity.lean`: `intoDual` |
| coordinate-to-word transport | `Divisibility/RecBridge.lean`: `wordFacts_of_clauses`, `wordFacts_of_face` |
| package assembly | `Divisibility/RecBridgeMkF.lean`: `DivisionPackageFace.ofOpen` |
| family threshold assembly | `Divisibility/RecBridge.lean`: `DivisionPackageFace.wordFacts`, `linkDIVt_of_rowsF` |

### 7.2 Audit tools

- `computations/rh_lean_corpus_index.py` provides corpus indexing and targeted
  declaration lookup without loading a full Lean environment.
- `computations/rh_methodology_coverage_audit.py` checks only the seven-field
  registry schema; it is explicitly not a completion proof.
- exact textual call-site searches distinguish record constructors, thin
  adapters, suppliers, and active consumers;
- the S0--S4 interface ledger prevents source review from being mislabeled as
  compiled closure;
- targeted declaration reads and small import-neighbourhood inspection are
  preferred to a memory-heavy full build.

For this audit, no numerical experiment is needed: the critical assertions
are exact type-level identities, lattice containments, and inequalities.
Computation is useful only for indexing, call-graph candidates, and schema
checks; it cannot certify the mathematics of `adm2`, `shiftEx`, or
`wordFacts`.

## 8. Current closure boundary

### Closed at source-route level (S3)

- the active supplier--consumer path from `adm2` to `LinkDIVt`;
- the complete object transport from period values to local valuations,
  shifted lattice, dual containment, and abstract `WordFacts`;
- the four-clause split and the immediate constant/exponent budget;
- the eventual maximum used by the family consumer;
- the failure boundary between theta-specific input and generic lattice
  compilers.

### Still open

- all-declaration closure below the deepest theta, split-jet, Weyl,
  Minkowski, eta/Weber, uniformization, and abelian-scheme components;
- focused compiled proof-term closure for the whole II1 slice;
- an independent outer-tower audit showing precisely how the wordwise budget
  composes along the full iterated theta chain;
- semantic reconstruction of every intended geometric model, beyond the
  numerical/lattice interfaces actually consumed.

Accordingly II1 remains `partial` in the methodology registry.  The reason is
no longer an unspecified missing proof: the active mechanism is closed, and
the remaining evidence boundary is explicitly the deep supplier ledger,
compiled closure, and outer-chain composition.
