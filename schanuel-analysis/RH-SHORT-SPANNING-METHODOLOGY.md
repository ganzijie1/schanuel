# RH short proof: Spanning methodology audit

Status: source-complete audit of `New/Spanning` in the short GRH Lean tree.

Source root: `E:/schanuel/sources/grh-lean-short/grh-lean-main/grh/src/New/Spanning`.

Scope: all 91 Lean modules (54,113 physical lines).  This document audits the mechanism ending in
`New.Data.isSpread_goodPoincare`; it also follows the single downstream use in
`New/Reduction/ShortAndEnough.lean` to `New.Data.enough_forms`.  It does not treat a module name or a
green Lean build as evidence that an analytic hypothesis has been transported to Schanuel.

## 1. Executive result

The spanning argument is a **certified-frame construction**, not merely a large-dimension count.
Its reusable abstract core is:

1. build a map `P : X -> Y` whose matrix coefficients admit an exact orbit expansion;
2. isolate a model operator `r(s)` supported on a structured subgroup and prove `P* rho(s) P`
   is close to `r(s)` in total Hilbert--Schmidt energy;
3. project away rare spectral types while keeping a quantitative near-isometry;
4. combine a target-dimension bound with the total second moment;
5. use `isSpread_of_second_moment` and a greedy codimension contraction to select few translates.

The exact terminal chain is

```text
Petersson/unfolding
  -> HasAmplitudeBlocks(scaledPoincare)
  -> sum_secondMoment_le
  -> sum ||P* rho(s) P||_HS^2 <= (1 + 9/b^4) mainSecondMoment
  -> targetDim * that sum <= |Gamma| (1 + 9/b^4) sourceDim^2
  + rare central idempotent types
  -> IsNearIsometry(e0 P, 5/b^4)
  -> IsSpread(goodPoincare, (3/2)(8 b^2)^-1)
  -> greedy few-translates lemma
  -> enough_forms.
```

For Schanuel, the most valuable new pattern is the separation of three logically different
certificates:

* **actual-orbit energy:** a global sum-of-squares certificate;
* **local transversality:** nonzero minors force membership in controlled open cells;
* **spectral multiplicity transport:** trace equality transfers dimensions between inner forms.

None of these by itself proves the presently missing actual-orbit Plucker nonvanishing.  In
particular, positivity of a second moment cannot manufacture a nonzero seed when every actual
evaluation could vanish.

## 2. The theorem-level chain

### 2.1 Bessel seed, normalization, and local Gram geometry

`Bessel/LargeFunction.lean` produces a discrete-series Bessel average which is large at a bounded
stationary point and is reproduced by the discrete-series kernel.  `Bessel/CutTailBound.lean`
turns it into a full/cut pair with an explicit tail.  `Bessel/Orthonormality.lean` proves
`BesselSystem.orthonormal`; this is the normalization that makes the diagonal model operator an
actual identity, rather than an unknown positive scalar.

The geometric coordinate is the frame Gram map

```text
gamma |-> Z(gamma) = F* J gamma F.
```

`Bessel/GramSection.lean` constructs a measurable/differentiable section `gamma_Z` on the open cell
and gives polynomial norm/derivative bounds.  `Bessel/MeanValue.lean`, `SobolevBound.lean`,
`OpenCellBound.lean`, and `OpenCellPairing.lean` convert this coordinate into integrable kernel and
pairing bounds.  This is the first transferable motif: replace a moving orbit by a Gram coordinate,
but retain an explicit section and Jacobian/derivative budget.

### 2.2 Exact unfolding owner

`Unfolding/PoincareSeries.lean` defines the source coordinates and proves the Petersson inner-product
formula. `Unfolding/SeriesPeriod.lean` identifies the Poincare map with the Bessel-series map.
`SecondMoment/SpanningTheorem.lean::hasAmplitudeBlocks_scaledPoincare` then packages the exact block
identity:

```text
<rho(s) P e_(c',j), P e_(c,i)>
  = unipotentCovolume^-1 * amplitudeSum(full,c,s,c')_(i,j).
```

This is an equality, not an asymptotic.  `Unfolding/AmplitudeSums.lean` owns convergence,
cutoff-independence, covariance, and vanishing when the characters disagree.  The integrability
and absolute summability statements are indispensable uniformity owners.

### 2.3 Model subgroup and second moment

`Unfolding/Moments.lean` defines `besselTranslate(s)` from terms in the Bessel subgroup and proves:

* `HasAmplitudeBlocks.hilbertSchmidtNorm_sq_eq_secondMoment` turns operator HS norm into the block
  second moment;
* `HasAmplitudeBlocks.hilbertSchmidtNorm_sub_besselTranslate_sq` identifies the error with the
  complement of the Bessel subgroup;
* left/right covariance and unitarity propagate one error estimate across a coset;
* `HasAmplitudeBlocks.hilbertSchmidtNorm_sub_one_sq_le` gives
  `||P*P-1||_HS^2 <= sourceDim/b^12`;
* `HasAmplitudeBlocks.sum_hilbertSchmidtNorm_sq_le` gives
  `sum_s ||P* rho(s) P||_HS^2 <= (1+9/b^4) mainSecondMoment`.

The numerical owner is `Unfolding/MomentBounds.lean::sum_secondMoment_le`.  Its proof partitions
reductions into scalar-coset, non-open, and open parts.  The scalar and non-open parts are handled
by positive-type/stabilizer bounds; the open part is handled by the main-term energy estimate.

### 2.4 Positive type and singular minors

`SecondMoment/PositiveType.lean::card_mul_sum_det_eq_zero_le` is the cleanest portable lemma in this
subtree.  For a nonnegative positive-type weight `Theta`, it bounds the weighted mass of group
elements for which `det(A1^T rho(s) A0)=0`.  The proof:

1. counts the left kernel using an additive character;
2. uses orthogonality to expose singularity;
3. applies Cauchy--Schwarz;
4. reduces the error to weighted stabilizer masses of nonzero vectors.

`Frames/FixedLines.lean` supplies those stabilizer-mass bounds in the actual finite local groups.
`Unfolding/MomentBounds.lean::sum_leadingMinor_eq_zero_le` and
`sum_not_isOpenElement_le` instantiate the abstract lemma.  Thus positive type owns a **rare bad
minor** statement, not direct nonvanishing of a prescribed minor.

### 2.5 Main open-cell contribution

The `Frames` tower recursively disintegrates Haar measure by floors, shells, depths, and quadrics.
The core objects are positive-semidefinite Gram/fiber pairings.  `Frames/TopFloor.lean` proves
nonnegativity of the top density and identifies it with an integral over the last-entry quadric.
`Frames/TopCorrelation.lean` unfolds the finite Bessel vector. `MainTerm/SiegelTopBound.lean`
uses a Siegel mean-value formula to dominate class sums by the last-entry density.

`MainTerm/GlobalSieve.lean` and its local suppliers perform one-sided Poisson summation with a
positive sieve. `MainTerm/EnergyEstimate.lean::linkSecondMoment_isOpenElement_le` is the terminal
open-cell estimate.  It combines the positive top density, finite-place sieve, real band limits,
and exact normalization constants.

### 2.6 Remaining terms

The 23 `RemainingTerms` modules do not prove positivity.  They prove that all off-model terms cost
less than the main budget.  Their chain is:

```text
term data and cell rank
 -> link and integral lattices
 -> nonzero bordered minors / gauges
 -> discriminant and denominator bounds
 -> Siegel-lemma short shared vectors
 -> frame counts over low-discriminant lattices
 -> Schur test per real place and per orbit
 -> same-link / different-link sums
 -> secondMoment_remainingTerms_le.
```

The decisive nonvanishing owner inside this branch is
`RemainingTerms/BorderedDeterminant.lean::HasCellRank.subframeMinor_ne_zero`; it is conditional on
`HasCellRank`.  The branch never proves an arbitrary actual orbit has that rank; `Climbing.lean`
derives a cell rank only for terms already satisfying the character-agreement/common-vector
conditions.

### 2.7 Multiplicity equality

The multiplicity chain is separate from the analytic second moment:

```text
HeckeEigensystems: commuting spherical Hecke algebra + simultaneous eigenparts
 -> EqualMultiplicities.exists_rallisTerm_eq_inner
 -> one common Hecke operator represents the Rallis series on two inner forms
 -> trace_mul_tupleIdem_eq (cuspidal trace comparison)
 -> trace_heckeOnGood_eq
 -> charpoly_heckeOnGood_eq
 -> det_heckeOnGood_eq and det_rallisOnGood_eq
 -> projector onto one eigensystem
 -> finrank_goodForms_inf_eigenPart_eq
 -> targetDim_eq_finrank_goodForms_spaceW.
```

This is literal equality of automorphic eigensystem multiplicities across inner forms.  It is not
the “effective multiplicity” accumulated by an iterated theta-lift chain.  The proof depends on a
spherical Hecke algebra away from the level, a primitive label making a test function cuspidal at a
split place, a trace-comparison theorem, large-gap discrete-series parameters, and convergence of
the Rallis series.

### 2.8 From second moment to `enough_forms`

`SecondMoment/FewTranslates.lean::isSpread_of_second_moment` is the abstract bridge.  Its hypotheses
are a near-isometry for the projected map and a total HS second-moment bound scaled by target
dimension.  `SpanningTheorem.lean` supplies them:

* `targetDim_le_card_mul_besselDegree_mul_mass`;
* `isNearIsometry_e0_comp_scaledPoincare` with defect `5/b^4`;
* `targetDim_mul_sum_hilbertSchmidtNorm_sq_le`.

Hence `isSpread_goodPoincare` has spread parameter `(3/2)(8b^2)^-1`.
`IsSpread.exists_few_le_finrank_iSup_range` greedily contracts the missing codimension.  In
`New/Reduction/ShortAndEnough.lean`, `exists_le_finrank_iSup_range_normalizedPoincare` restricts to
ramified source forms and pays their codimension; `enough_forms` concludes:

```text
0 < targetDim,
exists t,
  #t * dim(ramifiedSourceForms) <= 5 targetDim log(1+2b^2),
  (1-4/b^2) targetDim <= dim(span_{s in t} range(normalizedPoincare s)).
```

## 3. Ownership ledger

| Obligation | Exact owner | What is proved | What is not proved |
|---|---|---|---|
| Positivity of local weights | `Frames/TopFloor.lean`, `MainTerm/SieveSystem.lean` | PSD head sums, nonnegative fiber densities, positive sieve products | positivity of a prescribed Schanuel Plucker coordinate |
| Positive type | `SecondMoment/PositiveType.lean`; instantiated in `MomentBounds.lean` | singular-minor locus has small weighted mass from stabilizer bounds | an individual named group element has nonzero determinant |
| Bessel nonzero seed | `LargeFunction.lean`, `Orthonormality.lean` | a normalized Bessel average exists and has orthonormal coordinates | an analogous nonzero exponential-relation period |
| Open-cell nonvanishing | `EnergyEstimate.lean::IsOpenElement.leadingMinor_ne_zero` | reduction-open implies every required leading minor is nonzero | actual Schanuel orbit is reduction-open |
| Conditional bordered minor | `BorderedDeterminant.lean::HasCellRank.subframeMinor_ne_zero` | cell rank gives a nonzero minor | unconditional actual-orbit rank |
| Exact unfolding | `PoincareSeries.lean`, `SeriesPeriod.lean`, `SpanningTheorem.lean::hasAmplitudeBlocks_scaledPoincare` | exact block identity after scaling | an exponential auxiliary determinant identity |
| Cut/tail error | `CutTailBound.lean`, `AmplitudeSums.lean`, `RemainingTerms/Sum.lean` | explicit summable tails and complement bounds | bounds uniform in an unrelated Schanuel height parameter |
| Main open contribution | `EnergyEstimate.lean::linkSecondMoment_isOpenElement_le` | controlled open-reduction link energy | lower bound for an actual orbit evaluation |
| Global second moment | `MomentBounds.lean::sum_secondMoment_le` | total energy `<= (1+9/b^4) mainSecondMoment` | pointwise control without averaging |
| Spectral bad types | `MainTerm/BadTypes.lean`, `Moments.lean` | small coefficient of complementary central idempotents, near-isometry | algebraic independence of surviving forms |
| Multiplicity equality | `EqualMultiplicities.lean` | equal traces/charpolys/determinants/eigenpart dimensions on inner forms | growing multiplicity under repeated theta lift |
| Uniformity | `FillingAdmissible.lean`, `FillingData.lean`, `Setup.lean` plus every `IsAdmissible`/`Fits` hypothesis | all constants are functions of the declared data and large-parameter inequalities | parameter-free universality |
| Few translates | `FewTranslates.lean` | deterministic greedy spanning from near-isometry + second moment | either analytic hypothesis |

## 4. Transfer to Schanuel

### 4.1 Directly reusable abstract tools

**Tool S1: positive-type bad-minor sieve.**  Let an actual relation orbit carry a unitary
representation and a nonnegative positive-type weight.  If stabilizers of every nonzero source and
dual vector have small weight, `card_mul_sum_det_eq_zero_le` gives a quantitative supply of
transverse orbit points.  This is stronger than checking finitely many sample matrices and is the
best candidate for the current central criterion `rank(K_B U_B)=2`.

Required Schanuel suppliers: a finite quotient of the actual orbit; an additive character;
positive-type weights tied to the actual relation lattice; uniform stabilizer bounds; and an
identification of the determinant in the lemma with the actual compound/Plucker coordinate.

**Tool S2: Gram-section plus energy.**  Parametrize actual orbit evaluations by a Gram map, construct
a measurable local section, and prove an `L2` energy inequality.  This can turn the current exact
Gram telescope into a robust neighborhood statement.  It cannot replace the initial proof that
the actual Gram/Plucker point lies in the open cell.

**Tool S3: model operator subtraction.**  Find a structured model `r(s)` whose diagonal is exactly
known, prove covariance, and estimate `P* rho(s) P-r(s)` instead of `P* rho(s) P` directly.  For the
Common--Roy chain, the natural model is the stable Rees/actual-line contribution already isolated;
the error should be the transverse complement.  This directly matches the existing need to keep
actual endpoint labels visible.

**Tool S4: spread-to-few-witnesses.**  Once a Schanuel auxiliary evaluation map is a near-isometry
in mean and has a total HS bound, `isSpread_of_second_moment` yields finitely many orbit translates
whose evaluations span almost all target directions.  This may replace a brittle single-witness
choice by a certified small family.

**Tool S5: trace/characteristic-polynomial transport.**  If two auxiliary realizations admit one
commuting operator algebra and trace equality for all powers, then equality of characteristic
polynomials transfers determinant nonvanishing and eigenspace dimensions.  The algebraic skeleton
is portable; the automorphic trace comparison is not.

### 4.2 A concrete proposed Schanuel contract

For each scale `B`, seek finite `Gamma_B`, Hilbert spaces `X_B,Y_B`, an actual evaluation map
`P_B`, a unitary action `rho_B`, a model action `r_B`, and a projector `e_B` such that:

```text
(A) ||e_B P_B pr_U||_HS^2 >= dim U - eps_B dim X_B  for every U <= X_B;
(B) dim Y_B * sum_g ||P_B* rho_B(g) P_B||_HS^2
      <= |Gamma_B| (1+delta_B) dim(X_B)^2;
(C) eps_B + delta_B -> 0;
(D) one coordinate of e_B P_B is exactly the actual D_B tau_B / bottom F Z_B consumer;
(E) all normalization and height costs are included in the same metric.
```

Then `FewTranslates` supplies a small family of actual orbit points.  Condition (D), not (A)--(C),
is the present missing bridge: without it, the span may live entirely in an auxiliary quotient and
never activate the Common--Roy endpoint.

### 4.3 Non-transferable assumptions

The following must not be silently imported into Schanuel:

* compact/finite-volume unitary automorphic quotients and Petersson inner products;
* discrete-series Bessel models, formal degrees, and large-gap Harish--Chandra parameters;
* strong approximation for the Bessel unipotent and the exact principal-level reduction map;
* finite-field groups `GL_r(F_q)` with primitive additive characters and explicit stabilizer sizes;
* Siegel mass/mean-value formulae and one-sided Poisson summation on the relevant quadrics;
* Rallis inner-product series, seesaw identities, and a cuspidal trace comparison between inner
  forms;
* central idempotents labelled by allowed primitive finite-field polynomials;
* the special numerical hierarchy encoded by `IsAdmissible` and `HasLogBound`.

These are not cosmetic hypotheses: each owns a main-term identity, a nonvanishing seed, or a
uniform error budget.

## 5. Complete module coverage (91/91)

The classification codes are: `S` seed/normalization, `G` Gram/local analysis, `F` frame geometry,
`M` main term, `R` remainder, `U` unfolding, `2` second moment/spanning, `E` multiplicity equality.

### Bessel (12)

| Module | Class | Audited role |
|---|---:|---|
| `Bessel/Average.lean` | S | Bessel graph `U H`, Haar measure, period integral coordinates. |
| `Bessel/Basic.lean` | S/G | Length, Gram--Schmidt frame, lattice basis, frame discriminant, link, abstract Bessel-system contracts. |
| `Bessel/CutTailBound.lean` | S | Discrete-series decay, cut function, explicit `L2` tail. |
| `Bessel/FillingData.lean` | S/U | Builds actual Bessel systems and filling data from admissible data; matches levels. |
| `Bessel/GramSection.lean` | G | Explicit section of frame-Gram map on open cell; differentiability and polynomial bounds. |
| `Bessel/LargeFunction.lean` | S | Large stationary Bessel average and reproducing-kernel identity. |
| `Bessel/MeanValue.lean` | G | Mean-value inequality after disintegration over the Gram matrix. |
| `Bessel/OpenCellBound.lean` | G | Open-cell kernel bound from Gram section, discriminant and `L2` contraction. |
| `Bessel/OpenCellPairing.lean` | G | Product-place open-cell pairing and compact-support/integral bounds. |
| `Bessel/Orthonormality.lean` | S | Exact orthonormal normalization of full Bessel coordinates; cut-pair integral bounds. |
| `Bessel/SchurBound.lean` | G | Schur representation bounds and derivative control for the Bessel function. |
| `Bessel/SobolevBound.lean` | G | Sobolev evaluation at `gamma_Z` and unfolded `L2` bounds. |

### Frames (22)

| Module | Class | Audited role |
|---|---:|---|
| `Frames/BesselVector.lean` | F | Finite-place Bessel vector and its transformation/integrability properties. |
| `Frames/Correlations.lean` | F | Scales, near points, partial correlations and pairing kernels. |
| `Frames/Densities.lean` | F | Densities as integrals over frame pairs; nonzero correlation implies geometric nearness. |
| `Frames/Depth.lean` | F | Recursive depth filtration and weights. |
| `Frames/FiberMeasures.lean` | F | Fiber measures and disintegration of the top quadric by last entry. |
| `Frames/FiniteDepth.lean` | F | Finite-place heads, depths, far positions and their bounds. |
| `Frames/FiniteShells.lean` | F | Finite shell decomposition, decay and shell mass. |
| `Frames/FixedLines.lean` | F/2 | Small mass for subgroups fixing prescribed nonzero vectors; positive-type supplier. |
| `Frames/Gains.lean` | F | Separation gains and recursive majorants for two frames. |
| `Frames/Lengths.lean` | F | Balanced frame lengths and comparison of size notions. |
| `Frames/Levels.lean` | F | Place/floor data, congruence levels, measures and depth infrastructure. |
| `Frames/OneFrame.lean` | F | One-frame integral estimates feeding the recursive floor analysis. |
| `Frames/QuadricPlancherel.lean` | F/M | Plancherel identity on quadrics. |
| `Frames/QuadricVolumes.lean` | F/M | Quadric/section volumes and normalization factors. |
| `Frames/RealBandLimits.lean` | F/M | Normalized cell integral and real-place band/local bounds for cut Bessel functions. |
| `Frames/RealPlaceGauge.lean` | F | Haar/floor measures and real-place gauges with explicit comparison constants. |
| `Frames/RealShells.lean` | F | Integrates real local estimates over shells. |
| `Frames/Shells.lean` | F | Sums shell contributions. |
| `Frames/StandardLevel.lean` | F | Constructs finite-place datum/gauge from the integral lattice and standard level. |
| `Frames/TopCorrelation.lean` | F/M | Unfolds scaled finite Bessel orbital integrals on the top floor. |
| `Frames/TopFloor.lean` | F/M | PSD head sum, fiber pairing, last-entry density, and top-floor positivity. |
| `Frames/TwoGauges.lean` | F | Compares two gauges; connects minors, heads and lengths. |

### Main term (10)

| Module | Class | Audited role |
|---|---:|---|
| `MainTerm/BadTypes.lean` | M/2 | Counts disallowed polynomial labels and bounds the bad spectral share. |
| `MainTerm/EnergyEstimate.lean` | M | Terminal open-reduction link second-moment bound; tracks all constants. |
| `MainTerm/FillingLevel.lean` | M | Levels attached to place sets, orbit sums and admissible entry sets. |
| `MainTerm/FiniteSieveSystem.lean` | M | Instantiates the sieve system at finite places. |
| `MainTerm/Frequencies.lean` | M | Frequency decomposition and character sums. |
| `MainTerm/GlobalSieve.lean` | M | One-sided Poisson summation and global positive sieve. |
| `MainTerm/GlobalToLocal.lean` | M | Converts class sums to local orbit sums and unfolds at selected primes. |
| `MainTerm/KloostermanSum.lean` | M | Identifies finite orbital integrals with Kloosterman sums. |
| `MainTerm/SiegelTopBound.lean` | M | Siegel upper bound; dominates class sums by top last-entry density. |
| `MainTerm/SieveSystem.lean` | M | Abstract product sieve, positivity and lower semicontinuity. |

### Multiplicities (2)

| Module | Class | Audited role |
|---|---:|---|
| `Multiplicities/EqualMultiplicities.lean` | E | Trace/charpoly/determinant equality and equal Hecke-eigensystem dimensions across inner forms. |
| `Multiplicities/HeckeEigensystems.lean` | E | Spherical Hecke algebra, commuting actions, eigenparts and simultaneous projectors. |

### Remaining terms (23)

| Module | Class | Audited role |
|---|---:|---|
| `RemainingTerms/BorderedDeterminant.lean` | R | Link metric, positive-definite Gram, conditional nonzero bordered minors and gauges. |
| `RemainingTerms/Box.lean` | R | Geometric/height box containing near terms. |
| `RemainingTerms/ColumnLattice.lean` | R | Covolume of the column lattice. |
| `RemainingTerms/Count.lean` | R | Counts pairs of near terms. |
| `RemainingTerms/Cut.lean` | R | Converts link-lattice cutoffs to vectors common to two links. |
| `RemainingTerms/Data.lean` | R | Typed data for one term and a pair of terms. |
| `RemainingTerms/Denominators.lean` | R | Integral bases and denominator control for quotient lattices. |
| `RemainingTerms/Discriminants.lean` | R | Lattice discriminants and sums over sublattices. |
| `RemainingTerms/FrameCount.lean` | R | Short shared vectors, moves between frames, and counting. |
| `RemainingTerms/FrameParts.lean` | R | `X0` parts of frames, moves, and lattice lifts. |
| `RemainingTerms/FramesOverLattice.lean` | R | Counts frames above a low-discriminant lattice. |
| `RemainingTerms/Gain.lean` | R | Discriminant gain for a common lattice over one block. |
| `RemainingTerms/LatticesOfCorank.lean` | R | Sums lattices of fixed corank and bounded discriminant. |
| `RemainingTerms/LinkLattice.lean` | R | Constructs and controls the integral lattice attached to a link. |
| `RemainingTerms/LinkVectors.lean` | R | Distinguished link vectors `z+` and their inverse-link images. |
| `RemainingTerms/OneRealPlace.lean` | R | One-real-place Schur weight. |
| `RemainingTerms/OrbitSize.lean` | R | Per-orbit near-term, tail, and open-cell bounds. |
| `RemainingTerms/OrthogonalLifts.lean` | R | Orthogonal lifts and isotropic lists of a link. |
| `RemainingTerms/SchurOrbit.lean` | R | Schur test on one orbit. |
| `RemainingTerms/SchurTest.lean` | R | Abstract Cauchy--Schwarz/iterated-integration Schur test. |
| `RemainingTerms/SiegelLemma.lean` | R | Short sublattice vectors and height zeta bounds. |
| `RemainingTerms/Size.lean` | R | Amplitude block size and second moment of a term set. |
| `RemainingTerms/Sum.lean` | R | Same-link/different-link summation and terminal remaining-term second moment. |

### Second moment (3)

| Module | Class | Audited role |
|---|---:|---|
| `SecondMoment/FewTranslates.lean` | 2 | HS identities, near-isometry, spread lemma, greedy few-translates theorem. |
| `SecondMoment/PositiveType.lean` | 2 | Additive-character/Cauchy--Schwarz bound for weighted singular-minor loci. |
| `SecondMoment/SpanningTheorem.lean` | 2 | Instantiates dimension, near-isometry and second-moment bounds; proves `isSpread_goodPoincare`. |

### Unfolding (19)

| Module | Class | Audited role |
|---|---:|---|
| `Unfolding/AmplitudeSums.lean` | U | Absolute summability, cutoff invariance, covariance and character-agreement vanishing. |
| `Unfolding/BesselFormula.lean` | U/S | Expresses the Bessel function as the product-place period integral. |
| `Unfolding/BesselLevelStructure.lean` | U | Level subgroup, Eichler maps, character compatibility and strong approximation. |
| `Unfolding/Climbing.lean` | U/R | Residue lifts/common flag vectors; character agreement forces cell rank and nonzero leading minors. |
| `Unfolding/CutoffIntegral.lean` | U | Bessel kernel and exact class-cutoff integral/covolume. |
| `Unfolding/FillingAdmissible.lean` | U | Proves the constructed filling data satisfy all standing quantitative hypotheses. |
| `Unfolding/FrameMass.lean` | U/M | Exact products of sphere/frame masses and normalization constants. |
| `Unfolding/Link.lean` | U/R | Link of an isometry, link isometry, and unipotent invariance. |
| `Unfolding/MomentBounds.lean` | U/2 | Partitions reductions and proves the global second-moment inequality. |
| `Unfolding/Moments.lean` | U/2 | Model Bessel translates, HS/second-moment identities, trace estimates and good-form near-isometry. |
| `Unfolding/Packing.lean` | U | Class cutoffs and packing/counting frame points in boxes. |
| `Unfolding/PoincareSeries.lean` | U | Poincare series, Petersson unfolding and source-coordinate isometry. |
| `Unfolding/ReducedGroups.lean` | U | Finite reductions of unipotent, compact and Bessel subgroups. |
| `Unfolding/ReducedPoints.lean` | U | Eichler unipotents, coloring and reduced-point selection. |
| `Unfolding/SeriesPeriod.lean` | U | Identifies the Poincare map with the Bessel period series. |
| `Unfolding/Setup.lean` | U | Core filling data, terms, amplitudes, second moments and admissibility contracts. |
| `Unfolding/SquareExpansion.lean` | U/2 | Expands squares, isolates Bessel subgroup, scalar cosets and complement. |
| `Unfolding/Terms.lean` | U/R | Frames, cell ranks, near terms and integrality predicates. |
| `Unfolding/TermStructure.lean` | U/R | Algebraic structure and invariants of a term. |

## 6. Audit verdict

The 91-module subtree closes its stated spanning contract.  Its strongest Schanuel contribution is
an architecture for replacing pointwise transversality by a positive-type bad-minor sieve plus a
small certified family of orbit translates.  The transfer remains conditional on an actual-orbit
supplier satisfying (D) in Section 4.2 and on uniform stabilizer/height bounds.  Therefore this
audit does **not** change CRC-1, Gate I, or the status of Schanuel's conjecture.

