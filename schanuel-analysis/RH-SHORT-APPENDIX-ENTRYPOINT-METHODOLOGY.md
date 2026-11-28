# RH short proof: Appendix and entrypoint methodology audit

Status: source-complete audit of the nine modules below `src/New/Appendix` and the three public
entrypoint modules `src/New/Main.lean`, `src/Main.lean`, and `src/Statements.lean`.

Source root: `E:/schanuel/sources/grh-lean-short/grh-lean-main/grh/src`.

Audited inventory: exactly 12 modules, comprising 4,596 physical lines.  The appendix is a
quantitative Archimedean supplier for the main proof; the entrypoint files define public statements
and assemble already-proved results.  This audit makes no claim that any missing Schanuel gate is
closed.

## 1. Executive result

The appendix develops a reusable **stationary-period certificate**:

```text
small matrix exponentials
  -> dimension-free second-order expansion of one principal minor
  -> Gaussian approximation to a discrete-series coefficient
  + localization away from maximal compact subgroups
  -> cone control and Laplace lower bound for a period
  + explicit stationary position from polynomial residue identities
  -> nonzero/large period at a bounded point.
```

Its key innovation is not the existence of a critical point alone.  The chain simultaneously
provides:

* an explicit stationary position;
* a phase identity;
* a positive-cone estimate preventing cancellation near that position;
* decay/localization outside it;
* a quantitative period lower bound with tracked dimension/weight dependence.

The three entrypoint files add no new determinant, theta-lift, or spanning mechanism.
`Statements.lean` defines four propositions. `New/Main.lean` converts the half-plane theorem
`New.grh` to zero-on-the-line formulations via functional equations. `Main.lean` exports public
theorem names.

## 2. Appendix dependency chain

### 2.1 Foundational contracts

`New/Appendix/DiscreteSeries/SteepParameters.lean` defines `IsSteep`, `IsLaplaceDatum`, the phase,
and the Laplace integrand.  This is a typed contract: it records the alternating steep weights,
phase additivity/pure-imaginarity, and group map needed later.  It also proves a polar decomposition
for invertible complex matrices.

`New/Appendix/DiscreteSeries/Positions.lean` defines a position of a smaller unitary group in a
larger one, the flag-lowering predicate, induced action, and stationarity.  Its terminal identity
`IsStationary.trace_eq_and_phase_eq` computes both the ordinary trace and weighted phase after
compression.

### 2.2 Constructing an actual stationary position

`New/Appendix/DiscreteSeries/StationaryPosition.lean` realizes weights as multiplication by the
polynomial variable.  Residue/Lagrange identities construct vectors whose alternating Gram matrix
has the required form.  Quantitative node-separation bounds control their norms.  The terminal
theorem `IsSteep.exists_isStationary` produces an actual position and proves the stationary
identities, rather than postulating a critical point.

The assumptions are strong: the weights lie on opposite sides of zero, alternate in sign, are
strictly separated, and satisfy the exact rank difference `2d+1`.

### 2.3 Dimension-free minor expansion

`New/Appendix/DiscreteSeries/MinorSecondOrder.lean` expands

```text
log det(1 + Q (exp A1 exp A2 exp A3 - 1))
```

for an orthogonal projection `Q`.  The remainder is cubic in the matrix size and quadratic in the
crossing blocks.  Holomorphic scaling of the crossing part plus Schwarz's lemma produces a bound
independent of ambient dimension.  The terminal theorem
`exists_det_one_add_proj_mul_eq_exp` is the exact supplier used downstream.

`New/Appendix/DiscreteSeries/OneMinor.lean` specializes this to principal minors near identity and
to the reduced exponential.  `exists_principalMinor_conj_reducedExp_eq_cexp` identifies one minor
with the exponential of a linear trace plus a positive quadratic commutator term and controlled
error.

### 2.4 Gaussian shape and localization

`New/Appendix/DiscreteSeries/GaussianShape.lean` multiplies the one-minor estimates over weight
level sets.  It proves a lower bound for the lowest-K-type normalization and the terminal local
approximation `exists_norm_dsCoeff_div_cexp_sub_le`: near identity, the normalized discrete-series
coefficient is a phase times a Gaussian, up to explicit error.

`New/Appendix/DiscreteSeries/Localization.lean` supplies the complementary global estimate.
`norm_dsCoeff_pow_four_le` makes a large-gap coefficient small when its noncompact part is large;
`IsLaplaceDatum.exists_laplaceIntegrand_eq_and_norm_subOnePair_le` moves a point with small
noncompact parts to an equal-integrand point near identity.  Thus local Gaussian control and global
tail control cover the whole group.

### 2.5 Period lower bound and final consumer

`New/Appendix/DiscreteSeries/Periods.lean::IsLaplaceDatum.laplace_method` combines:

* Gaussian approximation near identity;
* positive-cone control for the complex phase;
* localization/decay away from compact subgroups;
* properness and volume comparison.

It bounds the volume of a reference ball by a controlled power of the parameter times the norm of
the period integral.  This is the noncancellation owner.

`New/Appendix/DiscreteSeries/PositionGroup.lean` turns a stationary position into a closed group,
an induced smaller-unitary-group homomorphism, and an additive character.  It proves
`IsStationary.isLaplaceDatum`, then applies the Laplace theorem.  Its terminal theorem
`IsSteep.exists_volume_le_mul_norm_integral_dsCoeff` supplies a quantitative nonzero period.

There are two audited downstream uses outside the appendix:

* `New/Spanning/Bessel/LargeFunction.lean` consumes `IsSteep.exists_isStationary` to construct a
  Bessel function large at a bounded stationary point;
* `New/Determinant/AuxiliaryForms/DeepLevelVanishing.lean` consumes
  `IsSteep.exists_volume_le_mul_norm_integral_dsCoeff` for an Archimedean period lower bound.

## 3. Entrypoint chain

`Statements.lean` defines:

* `RiemannZetaZerosOnLine`;
* `DirichletLNonvanishingRightOfHalf`;
* `DirichletLZerosOnLine`;
* `PrimitiveDirichletLZerosOnLine`.

These are definitions only; they do not prove analytic continuation, a functional equation, or
nonvanishing.

`New/Reduction/OneSidedBound.lean` (outside this 12-module inventory) proves
`New.grh : DirichletLNonvanishingRightOfHalf`.  `New/Main.lean` imports it and proves:

```text
New.grh
  -> New.zeros_on_line     (Dirichlet functional equation and symmetry)
  -> New.zeta_zeros_on_line (completed-zeta symmetry).
```

`Main.lean` exports:

```text
riemannHypothesis
riemannZeta_eq_zero_re
LFunction_ne_zero_of_half_lt_re
LFunction_eq_zero_re
LFunction_eq_zero_re_of_isPrimitive.
```

The proof of `riemannHypothesis` is short because every difficult supplier lies under the import of
`New.grh`; short entrypoint length is not evidence that the global proof has been analytically
simplified to a few lines.

## 4. Ownership ledger

| Obligation | Owner | Exact contribution | Boundary |
|---|---|---|---|
| Small determinant expansion | `MinorSecondOrder.lean` | dimension-free linear/quadratic term and controlled remainder | requires small matrices and an orthogonal projection |
| Principal-minor geometry | `OneMinor.lean` | crossing-block quadratic form and reduced-exponential formula | one minor near identity, not arbitrary orbit nonvanishing |
| Gaussian coefficient shape | `GaussianShape.lean` | phase times positive Gaussian with explicit error | discrete-series/Flensted--Jensen coefficient and large gap |
| Tail/localization | `Localization.lean` | decay from noncompact distance and reduction to a near-identity representative | unitary-group compact/noncompact block structure |
| Actual critical point | `StationaryPosition.lean` | explicit polynomial-residue construction of a stationary position | alternating/opposite separated nodes and exact rank relation |
| Phase compatibility | `Positions.lean` | trace and weighted-phase identities at a stationary position | depends on flag-lowering and induced-action predicates |
| Noncancellation | `Periods.lean` | positive cone plus Laplace lower bound for complex period | properness, Haar measure, integrability and large-gap bounds |
| Group realization | `PositionGroup.lean` | closed subgroup, character, induced homomorphism and terminal period lower bound | specialized unitary position group |
| Public propositions | `Statements.lean` | definitions of four RH/GRH formulations | no proof content |
| Half-plane to line | `New/Main.lean` | functional-equation symmetry excludes both half-planes | assumes `DirichletLNonvanishingRightOfHalf` |
| Public aliases | `Main.lean` | stable theorem names at repository root | inherits all imported assumptions and proof obligations |

## 5. Transferable tools for Schanuel

### A1. Dimension-free projected determinant expansion

The pair `MinorSecondOrder`/`OneMinor` gives a useful template for an actual Schanuel Gram or
Plucker coordinate near a model configuration:

```text
log Delta(actual perturbation)
 = linear phase + positive crossing energy + controlled remainder.
```

Because the remainder is controlled by the perturbation size times the square of the crossing
commutator, it can remain useful as ambient dimension grows.  A valid transfer requires an actual
orthogonal projector, a proven near-identity chart for the actual orbit, and identification of the
minor with the current `D_B tau_B` or `det(F Z_B)` consumer.

### A2. Construct the stationary point rather than assume it

`StationaryPosition` uses interpolation/residue identities to solve the Gram and compression
constraints simultaneously.  For Schanuel, this suggests constructing a transverse auxiliary
frame from interpolation nodes attached to exponential weights, then proving the required Gram
identities algebraically.  The current orbit does not yet have the opposite-node/alternating-sign
structure, so the construction is a paradigm, not an instantiated theorem.

### A3. Phase-times-positive-amplitude separation

`GaussianShape` explicitly separates an oscillatory phase from a positive Gaussian amplitude.
This could make a Schanuel determinant or period resistant to cancellation if its logarithm admits
the same local decomposition.  It would complement, not replace, the actual-orbit nonzero seed.

### A4. Local main mass plus global tail

The Appendix never relies only on a stationary-phase formal expansion.  It pairs local positivity
with a global decay theorem and a properness/volume comparison.  Any Schanuel period construction
should have the analogous four owners: local chart, positive main region, tail bound, and common
normalization/height budget.

### A5. Typed Laplace contract

`IsLaplaceDatum` is a reusable design pattern: collect all phase, properness, weight, and
integrability hypotheses before invoking a lower-bound theorem.  A Schanuel version would prevent
mixing a formal critical point with an unproved global period or height estimate.

## 6. Non-transferable boundaries

The following cannot be imported into Schanuel without new proofs:

* existence and integral formulae for unitary discrete series and their lowest-K-type coefficients;
* Flensted--Jensen square-integrability and reproducing properties;
* maximal compact subgroups, their probability Haar measure, and compact/noncompact block
  decomposition;
* alternating large-gap Harish--Chandra parameters;
* the exact `2d+1` rank difference and opposite-node polynomial-residue construction;
* proper maps between the position group and the stationary subgroup;
* Archimedean Haar-volume lower bounds used by the Laplace theorem;
* Dirichlet-L and completed-zeta functional equations used by `New/Main.lean`;
* the theorem `New.grh`, which is imported from the entire preceding proof and is not reproved in an
  entrypoint.

In particular, a Gaussian local model shows that a period is large only after a nonzero normalized
coefficient, a valid stationary position, and a global tail estimate have all been supplied.

## 7. Complete module coverage (12/12)

| Module | Role and principal dependencies | Transfer assessment |
|---|---|---|
| `New/Appendix/DiscreteSeries/GaussianShape.lean` | Imports Flensted--Jensen square integrability and `OneMinor`; proves normalization and Gaussian approximation of `dsCoeff`. | Transfer phase/amplitude separation and accumulated-minor error accounting; not the discrete-series formula. |
| `New/Appendix/DiscreteSeries/Localization.lean` | Imports square integrability and `SteepParameters`; controls noncompact decay and moves small-noncompact points near identity. | Transfer local-main/global-tail architecture; unitary block decomposition is specific. |
| `New/Appendix/DiscreteSeries/MinorSecondOrder.lean` | Imports matrices-near-identity tools; proves dimension-free second-order projected determinant expansion. | Strongly transferable after an actual near-identity Gram chart is proved. |
| `New/Appendix/DiscreteSeries/OneMinor.lean` | Imports Casimir/Flensted--Jensen identities and `MinorSecondOrder`; specializes to principal minors and reduced exponentials. | Transfer crossing-energy control; does not prove the current actual minor is nonzero. |
| `New/Appendix/DiscreteSeries/Periods.lean` | Imports block embeddings, `GaussianShape`, and `Localization`; proves the Laplace-method period lower bound. | Transfer noncancellation contract; measure/properness/discrete-series inputs need replacements. |
| `New/Appendix/DiscreteSeries/PositionGroup.lean` | Imports `Periods` and `StationaryPosition`; realizes the position group and terminal period lower bound. | Transfer closed-group/character organization; specialized unitary realization is not portable. |
| `New/Appendix/DiscreteSeries/Positions.lean` | Imports Witt theory and `SteepParameters`; defines positions, induced action, stationarity, and trace/phase identities. | Transfer typed stationary constraints and Gram bookkeeping. |
| `New/Appendix/DiscreteSeries/StationaryPosition.lean` | Imports residue sums, holomorphic-family tools, and `Positions`; constructs the stationary position from separated nodes. | Transfer interpolation/residue construction paradigm, conditional on finding Schanuel-compatible nodes. |
| `New/Appendix/DiscreteSeries/SteepParameters.lean` | Imports matrices-near-identity tools; defines steep parameters, phase, Laplace datum and integrand. | Transfer the typed contract pattern; alternating Harish--Chandra weights are specific. |
| `New/Main.lean` | Imports `New.Reduction.OneSidedBound`; derives Dirichlet and zeta zero-on-line statements from half-plane nonvanishing. | Only the functional-equation closure step transfers; it contributes no Schanuel estimate. |
| `Main.lean` | Imports `New.Main`; publishes RH/GRH theorem aliases and primitive-character specialization. | Packaging only; no independent mathematical supplier. |
| `Statements.lean` | Imports Mathlib; defines the four public RH/GRH propositions. | Interface design only; definitions are not evidence of a proof. |

## 8. Audit verdict

All 12 requested modules are covered exactly once.  The appendix contributes a serious,
quantitative method for turning an explicitly constructed stationary configuration into a nonzero
period with dimension-aware error control.  The most plausible Schanuel use is a local expansion of
the actual Gram/Plucker determinant plus a typed Laplace lower-bound contract.  No current evidence
identifies the actual Schanuel orbit with the required unitary stationary-position geometry, so
CRC-1, Gate I, and the proof status of Schanuel remain unchanged.
