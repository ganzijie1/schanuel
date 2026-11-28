# RH III2 methodology status: covolume and arithmetic proportionality

## Scope and verdict

This note rechecks the old ledger item

```text
III2 | covolume / arithmetic proportionality | exact tower-uniform rate
```

against the later audits in `RH-LEAN-TOP-CHAIN.md`,
`RH-LEAN-FINAL-PACKAGE-FIELDS.md`, and
`RH-PROOF-METHODOLOGY-PARADIGMS-TOOLS.md`.

The old status `not started` is now stale: substantial parts of the
determinant-line infrastructure and the final pointwise covolume assembly have
been read.  III2 is nevertheless **not complete**.  What is closed is the
generic finite/infinite covolume bookkeeping and the main-source assembly of
several explicit family-level bounds.  What is not yet closed is the exact
uniformity audit of the arithmetic-proportionality suppliers through every
tower parameter, cover, component and normalization, and their composition
with the full theta-tower length used in the final exponent.

The required distinction is:

```text
basis-independent covolume calculus                       audited;
pointwise covolume orchestration and displayed constants  audited at main interfaces;
exact proportionality rate uniform over the whole tower   not fully audited.
```

## 1. Proof role

III2 has two roles which must not be conflated.

First, it supplies an arithmetic degree for a rational subspace which can be
computed simultaneously at finite and infinite places.  Finite lattice index
and saturation record denominators; Hermitian Gram determinants record the
archimedean size; the product formula cancels a common change of basis.  This
is the bookkeeping layer shared with II2 and the real-place covolume chain.

Second, III2 must show that the geometric objects appearing at different
levels of the theta/cover descent have degree, volume, rank and component
share in the precise proportions needed by the final normalized slope
estimate.  Compactification proportionality, top Chern number equals volume,
the birational weight map, nef comparisons and Hilbert--Samuel component
bounds feed `CoverDegree`, `ShareCondition`, and the uniform lower bound.  The
essential word here is **uniform**: the constants and thresholds must be
independent of the permissible row, deep cover and component after all family
parameters have been quantified.

At the audited top interface these inputs enter

```text
Gram + recursion + truncation + bad set
     + lambda + size + core + low bound
  -> CovolumeBoundOfX.
```

The resulting pointwise inequality is not vacuous.  The recorded bound is

```text
lcv / D <= mainT + (C1 + C2 + 1) * unitE,
```

with bad-rank proportion at most `3*exp(-x^(ez/7))`.  The interior low-bound
error is `2*(CF+CU)+9`, where `CU = 2*(3*C1+C2+4)`, and the terminal/interior
case split yields `max CD (2*(CF+CU)+9)`.

These formulas establish a genuine normalized covolume rate at the pointwise
assembly layer.  They do not by themselves establish that every deep
proportionality supplier has the same parameter independence required by the
entire tower.

## 2. Reusable mechanism

### 2.1 Already covered by II2 and the real-place chain

The following mechanisms should be imported into III2 rather than counted as
new III2 closure.

1. **Common determinant line.**  For one rational subspace, a lattice basis is
   evaluated by the product of complex-place Gram determinants divided by its
   relative index in the saturated lattice.  A common integral refinement
   makes Gram scaling and finite index scaling cancel by the CM norm/product
   formula.
2. **Saturation before slope.**  Harder--Narasimhan extrema, quotient size,
   duality and same-rank monotonicity are formulated on saturated submodules
   and quotient metrics.  This prevents relation directions from being paid
   repeatedly.
3. **Exact-sequence calculus.**  Intersection/sum adapted bases, index
   supermultiplicativity and the reverse Gram inequality give submodularity of
   height.  Complicated flags can therefore be decomposed without recomputing
   every absolute covolume.
4. **Finite/archimedean division of labour.**  Smith or relative index controls
   finite-place content; Gram/Pluecker controls the archimedean quotient norm;
   the product formula removes the common basis scale.
5. **Real-place metric infrastructure.**  Coordinate decompositions,
   rescaling by block Gram determinants, Haar covolume comparison, trace-dual
   lattices and finite real covolume have been audited in their own chains.

These results answer how to define and transport the normalized covolume.
They do not answer how fast the geometric degree grows down the III2 cover
tower.

### 2.2 III2-specific mechanisms already audited at main interfaces

Later audits have gone materially beyond the old `not started` entry.

1. `CovolumeBoundOfX` is assembled from eight eventual conditions, with one
   common threshold absorbing
   `exp(-x^(eps/7))*(x^A+x^B+C1+C2+1)`.
2. Recursion identifies row degree with base degree and applies a scaled
   covolume-per-rank inequality on a spanning good lattice.
3. Truncation is an orthogonal group-algebra idempotent; one group-cardinality
   multiple preserves the integral lattice, so its logarithmic cost is paid
   once.
4. The measure row proves upper and lower bounds for the normalized covolume
   ratio and combines them with the exact one-measure identity, including the
   zero-factor case.
5. Deep existence/goodness, tensor-swap flat degree, cover degree and component
   share are connected in the correct dependency order.  The Hilbert--Samuel
   row carries the explicit constant `10000 + 2*Cp`; the height row carries
   `C4 + C6 + C7 + C0*C7`; flatness carries `11*CA+83`.
6. Jointly injective descent maps use a summed squared-norm budget, with
   `|G|^3 * exp(C*z^9)^2 <= exp(2*b)` from `z^12 <= b`, rather than multiplying
   an inverse-norm cost at every level.
7. The terminal row and every interior row are separated exhaustively, and
   finitely many eventual predicates are intersected by taking a maximum
   threshold.

Thus the reusable III2 pattern is:

```text
geometric proportionality at each cover
  + one saturated determinant line
  + normalization per rank
  + joint descent-map energy budget
  + exponentially small bad-rank share
  + one maximum threshold
  -> a tower-candidate uniform slope bound.
```

Calling it a **tower-candidate** is deliberate: the final two uniformity checks
below remain open.

### 2.3 III2-specific uniform rate still to audit

The missing audit is not another abstract determinant identity.  It is an
exact quantifier and dependency check for the geometric suppliers.

1. **Parameter independence.**  For every constant in compactification
   proportionality, top-Chern/volume comparison, nef lower/upper bounds,
   twisted-bundle degree, short sections and component Hilbert--Samuel, record
   whether it depends on the base datum only or also on row index, cover level,
   component, field extension, weight length or signature.
2. **Normalization compatibility.**  Verify that degree, volume, flat degree,
   component share and rank are normalized by the same cover degree and Haar/
   Petersson conventions before they enter `lcv/D`.  A correct formula at each
   level is insufficient if normalization changes with the level.
3. **Tower composition rate.**  Substitute the actual admissible number of
   theta/cover steps, including the roughly `sqrt(X)` scale appearing in the
   architectural ledger, into the displayed pointwise error.  Prove that no
   hidden threshold, component count or proportionality constant is multiplied
   by the chain length.
4. **Branch uniformity.**  Check terminal and all interior branches, all good
   components, and zero/nonzero measure-factor cases under one outer choice of
   constants.  Existence of a suitable constant after fixing a row does not
   prove family uniformity.
5. **Deep supplier closure.**  Reconcile the imported short-section,
   compactification/nef, deformation, arithmetic Hilbert--Samuel and Hodge
   declarations statement by statement, then obtain compiled dependency
   closure for the active consumer path.

Until these five checks are complete, the exact III2 tower-uniform rate is an
open audit obligation.

## 3. Failure boundary

Several weaker facts must not be reported as III2 completion.

- Basis independence of one covolume does not imply uniformity along a tower.
- A pointwise `CovolumeBoundOfX` after fixing family data does not show that its
  threshold is independent of row, cover and component.
- Compactification proportionality at one level does not establish that the
  proportionality factor cancels the chosen flat/cover degree at every level.
- A normalized measure estimate does not control a change of Petersson,
  Tamagawa, Haar or integral-lattice convention between suppliers.
- Taking a maximum of finitely many thresholds is valid only after the index
  set is uniformly finite and every threshold's parameter dependencies are
  exposed.
- Exponentially small bad rank absorbs polynomial loss only when the polynomial
  exponent and its coefficient are uniform over the same family.
- Joint injectivity prevents a common kernel, but it does not repair a drifting
  determinant line or a cover-dependent metric.

If any of these checks fails, the conclusion is an unpaid or nonuniform
arithmetic cost.  It is not automatically a geometric symmetry, an invariant
subobject, or a contradiction.

## 4. Migration asset

The III2 audit yields a stricter transfer contract than the generic II2
determinant-line calculus.

For the Schanuel certificate/quotient program, a proposed adjacent-window or
Rees cancellation may inherit the RH covolume method only after it supplies:

1. one saturated rational quotient and one compatible Gram metric across all
   windows;
2. an exact finite/archimedean determinant-line ratio, not separate Smith and
   Hadamard estimates with unrelated bases;
3. a level-independent normalization of rank, degree and volume;
4. explicit dependence of every constant on the global parameters;
5. one maximum threshold valid over the complete finite cover of charts;
6. a proof that the number of filtration steps does not multiply a local
   denominator or Gram loss;
7. a small-rank exceptional part whose decay dominates the worst uniform
   polynomial height loss.

The transferable paradigm is therefore not merely "average slopes are better
than operator norms."  It is:

```text
prove proportionality in the same normalized determinant line,
expose all parameter dependencies,
and compose the entire tower before declaring the rate uniform.
```

For T4 specifically, a primitive exterior ratio and Rees bulk cancellation
cover only the first two items.  They do not inherit III2's tower-uniform
conclusion until chart count, degree normalization, metric compatibility and
total filtration length satisfy items 3--7.

## Status update and acceptance test

The conservative status replacing the old ledger row is:

| Item | Status | Evidence still required |
|---|---|---|
| II2/real-place determinant-line and covolume calculus | audited at source-chain level; shared compiled foundations still tracked globally | no new III2 claim |
| III2 pointwise covolume orchestration and explicit error constants | audited at main-source interfaces | retain deeper supplier provenance |
| III2 arithmetic proportionality suppliers | partially audited | parameter-dependency table and statement-level reconciliation |
| III2 exact tower-uniform rate | open | normalization, branch, threshold and full-tower composition proof |
| III2 corpus-wide/compiled closure | open | active transitive dependency and proof-term closure |

III2 may be marked complete only when a single theorem-level ledger displays:

```text
outer family parameters
  -> constants and one threshold independent of row/cover/component
  -> normalized proportionality at every admissible level
  -> full tower composition with the stated final rate.
```

No local determinant, pointwise cover formula or explicit constant is a
substitute for this final quantifier check.

### F14 actual-consumer refinement

The fixed-file audit in `RH-III2-F14-L3-TERMINAL-CONSUMER-AUDIT.md` now
locates the actual record consumer.  `row_rRows_of_parts_alt` stores the two
relevant inputs independently:

```text
covol  := hL3 ... i
miStar := hM  ... i
```

It only takes maxima of eventual thresholds.  The direct route therefore has
no explicit L3 row sum, but it also has no chain-indexed determinant line,
`m(X)` bound, cross-cover normalization, joint energy, terminal substitution,
or once-paid charge owner.  F14 remains open as a terminal omission.  In
particular, absence of a multiplier in the assembler or this consumer is not
a proof of lossless full-tower composition.

## Sources

- `RH-LEAN-FULL-AUDIT.md`, old III2 ledger and the architectural tower rate.
- `RH-LEAN-TOP-CHAIN.md`, “Theta/covolume to every character,” II2 slope
  closure, and the final theta/covolume assembly audit.
- `RH-LEAN-FINAL-PACKAGE-FIELDS.md`, pointwise covolume inequality, concrete
  `ThirdPlaceSeries` suppliers and uniform lower bound.
- `RH-PROOF-METHODOLOGY-PARADIGMS-TOOLS.md`, determinant-line/Smith/Gram
  separation and the explicit warning that III2 remains unaudited in full.
- `RH-THETA-COVOLUME-METHODOLOGY-AUDIT.md`, row/cover amortization and its
  failure boundaries.
- `RH-III2-F14-L3-TERMINAL-CONSUMER-AUDIT.md`, fixed 12-file binding of the
  pointwise L3 field to its actual row-record consumer.
