# RH short proof: geometric and representation-theoretic supplier methodology

## Status and scope

This audit covers every module in the ten assigned `Lib` domains from
`RH-SHORT-LIB-SUPPLIER-MAP.json`:

| domain | modules | lines | directly imported by `New` |
|---|---:|---:|---:|
| `Adelic` | 54 | 27,345 | 14 |
| `Base` | 1 | 17 | 1 |
| `Cohomology` | 30 | 20,590 | 1 |
| `DiscreteSeries` | 40 | 24,620 | 17 |
| `General` | 68 | 28,299 | 31 |
| `GLn` | 13 | 8,353 | 4 |
| `LocalGL` | 13 | 9,565 | 4 |
| `SiegelWeil` | 27 | 14,943 | 11 |
| `Speed` | 1 | 77 | 0 |
| `Weil` | 59 | 34,175 | 30 |
| **total** | **306** | **167,984** | **113** |

The requested estimate of about 276 modules is therefore not the coverage authority: the named
domains contain 306 modules.  The exhaustive per-module classification, local declarations,
direct import edges, and all-`New` unique-identifier consumers are in
`RH-SHORT-LIB-GEOMETRIC-MODULE-AUDIT.json`.  This document is the semantic synthesis of that
complete inventory.

Current mathematical verdict:

* These suppliers expose a coherent theta-chain, seesaw, Rallis, local-Hecke, positivity, and
  determinant toolkit used by the short RH proof.
* They do **not** presently imply Schanuel's conjecture.  No audited interface attaches an
  arbitrary tuple `(z_i, exp z_i)` to the required automorphic tower, and no supplier proves a new
  independent multiplicity/valuation increment for such a tuple.
* Multi-level theta lifting is nevertheless a serious architecture for a Schanuel attack once an
  arithmetic seed and a per-level gain theorem are supplied.  It preserves and transports a seed;
  it does not create the seed.

## Evidence discipline

There are four distinct evidence levels in this audit.

1. **Defined:** a declaration occurs in a `Lib` source file.
2. **Imported:** a `New` file directly imports that module.
3. **Textually consumed:** a declaration identifier unique among local `Lib` declarations occurs
   in comment/string-stripped `New` code.  This includes transitive consumers and is stronger than
   a direct-import map.
4. **Mathematically validated:** the formal statement, its hypotheses, and its relation to the
   cited literature have been checked independently of this repository.

The audit establishes levels 1--3.  It does not infer level 4 from compilation or import.  Common
identifier names are deliberately not attributed to one supplier; notation and typeclass-driven
uses may consequently be undercounted.  The JSON records these as unresolved import edges rather
than invented theorem dependencies.

## Complete domain classification

Every one of the 306 records has exactly one family tag.  The main families are:

* `Adelic`: adelic local/global infrastructure (6), automorphic forms and periods (9), Hecke and
  class sums (2), quotient measures and unfolding (4), reduction/lattices/volume (4), relative
  trace formula (19), unitary forms and levels (6), Witt/Iwasawa geometry (3), and one hermitian
  local-global module.
* `Cohomology`: etale (7), Hodge/fixed-point/cup-product (7), point-class nonvanishing (4),
  projective-line/Chern classes (4), proper base change (4), and four singleton infrastructure
  families.  Its only direct `New` import is `Lib.Cohomology.Etale.Basic`; the direct edges have no
  uniquely attributable local declaration reference, so this audit does not call cohomology an
  active RH mechanism merely from that import.
* `DiscreteSeries`: Bessel period analysis (4), Bruhat orbit geometry (8), character/formal-degree
  multiplicity (4), Flensted--Jensen localization (6), holomorphic kernels (4), theta branching
  (5), and nine supporting modules.
* `General`: commutative algebra/length (15), linear algebra/determinants/lattices (14), arithmetic
  fields/valuations/covolumes (11), algebraic geometry (9), analysis/Fourier estimates (6), measure
  operators (6), groups/congruence (5), topology (1), and combinatorics (1).
* `GLn`: Schur modules/polarisation (10), branching/integral models (2), and duality (1).
* `LocalGL`: Green/Hall algebra (4), the spherical Hecke chain (1), and eight local representation
  modules.
* `SiegelWeil`: tower/Tate/functional-equation modules (9), one-vector mass and quadrics (6),
  formula/zero terms (3), Rallis inner product (2), singular coefficients (2), unramified series
  (2), mass (1), reproduction (1), and one support module.
* `Weil`: dual pairs/theta kernels (14), Weil construction/theta jets (12), Bessel periods and
  unfolding (11), mixed models/zero terms (10), Fock analysis (4), unramified transfer (3), compact
  lifts (2), lift edges (1), seesaw transport (1), and tame Gauss sums (1).
* `Base` and `Speed` are foundational/elaboration infrastructure, not mathematical gain mechanisms.

## The actual theta amplification pipeline

The short proof's reusable pipeline has five typed stages.  Keeping these stages separate prevents
the phrase "theta raises multiplicity" from hiding a missing implication.

### 1. A legal edge and kernel

`Lib.Weil.Lift` supplies `ParamsCorrespond`, `jointHarmonic`, and the edge formalism.  Its exact
consumer `New.UpperBound.Objects.Parameters` uses these to construct compatible source and target
parameters.  `Lib.Weil.CompactLift.ThetaKernelDefs` supplies `Kernel`, `Kernel.omega_omega`, and
`Kernel.integrand_mem_smoothInvariants`; `New.UpperBound.Objects.LiftChains` consumes these.

This stage proves that a proposed lift is typed and equivariant.  It does not prove that the lift is
nonzero.

### 2. Tensorized chains without expression explosion

The `New` consumer builds `chain`, proves `chain_equivariant`, and represents an endpoint value as a
linear map applied to a pure tensor via `exists_linearMap_chain_eq_apply_pure`.  Joint invariance
then turns the chain into a sum over double-coset tuples, and
`apply_kernelProduct_le_prod_mul` makes the analytic cost a product of one-step costs.

The supplier contribution is the kernel/jet action and tensor-chain linear algebra, notably
`Lib.General.LinearAlgebra.TensorChains`.  The methodological gain is **compressed iteration**:
store one tensorized chain and local transition laws, not a fully expanded nested theta sum.  This
is also the correct low-memory representation of a multi-level amplifier.

### 3. Nonvanishing preservation by Rallis

`Lib.SiegelWeil.RallisInner.Doubling` proves the doubling and inner-product formula in Weil's range.
`Lib.SiegelWeil.RallisInner.SharpData` packages it for sharp finite data.  The load-bearing exported
interface is `rallis_inner_product_cosetTerm`: it bundles injectivity of the lift with a convergent
coset expansion of its Gram pairing under `2 * rank(source) < rank(target)`, edge, level, sharpness,
and rapid-decay hypotheses.

Unique-identifier consumers include:

* `New.Determinant.Norms.AdjointThetaLift`, which derives `singleLift_injective` and the Rallis-term
  Gram expansion;
* `New.Determinant.Chain.TriangleLifts`, which uses the same formula in a chained determinant;
* `New.OneLift.ComparisonOperator.ThreeExchanges` and
  `New.OneLift.HeckeValues.CharacterLiftNorm`, which use the corresponding convolution and norm
  formulas.

Rallis supplies **faithfulness** (`L_j x = 0 -> x = 0`) and a norm identity.  It supplies no new
vanishing order and no additional algebraic multiplicity by itself.

### 4. Seesaw transport

`Lib.Weil.Seesaw` supplies two distinct interfaces:

* `IsEdgeFamily.petersson_lift_eq_mul_inner_modTransposedLift` moves a Petersson pairing through a
  lift to its transposed lift, up to a scalar uniform in the finite data;
* `Exchange.seesaw_periods` transfers a proportionality statement between matched families of
  periods when the two kernels agree after inserting their moderate weights.

The former is consumed by `New.Determinant.Chain.ChainNorms` and `TriangleLifts`; the latter is
consumed by `New.Determinant.AuxiliaryForms.DiagonalTurns`.  This transitive use was invisible in a
direct-import-only audit.

Seesaw is therefore a **consumer alignment** operation: it moves a nonzero or proportional period
to the side where it can be evaluated.  It is not a nonvanishing theorem unless one side is already
known nonzero, and it is not a multiplicity theorem.

### 5. Arithmetic gain and pruning

The gain is supplied outside Rallis/seesaw by additional arithmetic consumers:

* `Lib.Weil.Construction.ThetaJets.Space.jetSeries` feeds
  `New.Derivatives.FormalGroup.Resolution`.
* `Lib.Weil.Unramified.HeckeTransfer` feeds Hecke-polynomial transfer into
  `AdjointThetaLift`, `FalseLifts.HyperbolicPlaneStep`, and
  `UpperBound.Divisibility.ValuationAtNonSplitPrimes`.
* `Lib.LocalGL.SphericalChainLemma` exports `Patching.HasRootChain`,
  `Patching.isRoot_chain_of_norm`, and `Patching.pairing_aeval_heckeCoset_eq_zero` to the first-order
  congruence chain.
* `Lib.Weil.Periods.DescentVanishing.DescentsVanish` and its transport through Schrodinger data
  prune false/below-first-occurrence lifts in `New.OneLift.FalseLifts`.
* `Lib.DiscreteSeries.Theta.BlockRule` supplies centered-block branching constraints to
  `New.UpperBound.Objects.InsertBlock`.

Thus an effective multiplicity increase has the logical form

```text
nonzero seed
  -> injective theta transport
  -> a new, independently certified local jet/valuation constraint
  -> seesaw/Hecke transport to a common endpoint
  -> sum the certified increments over levels.
```

Deleting the third arrow leaves only repeated nonzero copies, not increased multiplicity.

## Positivity and determinant tools

Three complementary positivity mechanisms appear.

### Gram--Rallis positivity

Rallis turns each legal lift into a Gram pairing with a nonzero scalar and an explicit arithmetic
series.  `Lib.General.LinearAlgebra.GramDeterminant` then supplies `det_gram_comp`,
`posSemidef_formGram`, `norm_det_formGram_le`, and `norm_det_pairing_sq_le`, consumed by
`New.Reduction.Lattices.TwistedLattice`.  This separates:

* positivity/nonnegativity of the metric;
* nonvanishing/injectivity of the transported vectors;
* determinant and covolume cost.

For Schanuel this suggests a **Gram--Rallis sandwich**: use an arithmetic lower bound on a nonzero
determinant and a positive-semidefinite Gram upper bound on the same object.  The current gap is the
arithmetic realization of the Schanuel relation, not the Gram inequality.

### Positive-type singularity sieve

`Lib.General.Analysis.FiniteFourier.sum_addChar_dotProduct` and
`Lib.General.LinearAlgebra.IntegralLattices.invTransposeGL` are consumed in
`New.Spanning.SecondMoment.PositiveType`.  That consumer proves `card_mul_sum_det_eq_zero_le`: under
positive-type and stabilizer-mass hypotheses, the weighted mass of group elements producing a
singular matrix is bounded.

This yields a genuinely portable selection principle:

```text
if q * total admissible mass > explicit axis error + stabilizer error,
then some admissible group translate has nonzero determinant.
```

It can replace an impossible pointwise nonvanishing proof by an abundance argument.  For the
current Schanuel determinant bottlenecks it is useful only after constructing (i) a finite group
action on the actual endpoint matrix, (ii) a positive-type weight, and (iii) uniform stabilizer
bounds.  None of those three suppliers is currently proved for the actual exponential tuple.

### Trace and local representation positivity

`Lib.Adelic.TraceFormula.CuspidalComparison.trace_eq_of_isCuspidalAt` is consumed by
`New.Spanning.Multiplicities.EqualMultiplicities`.  Green/Hall interfaces such as `card_GL_eq_prod`,
`Hall.mul_apply`, and `Hall.one_apply` feed elementary-divisor counts.  These tools control label
multiplicities and local orbit sizes, but their positivity lives on automorphic/local-
representation labels; it cannot be transferred to arbitrary exponentials without a label map.

## Other portable supplier patterns

* **Length instead of coordinates.** `Lib.General.Algebra.FittingIdealsAndLengths` exports
  `relLength`, `length_quot_span_eq_addVal`, and related maps to
  `New.Reduction.Lattices.Colength`.  This is the right invariant language for accumulated local
  divisibility.
* **Covolume as a common currency.** `Lib.General.NumberTheory.LatticeCovolumes` exports index,
  discriminant, and preimage-lattice formulas to the Siegel-lemma remainder analysis.  It connects
  local colength gain to global determinant cost.
* **Orbit unfolding in stages.** Adelic quotient-measure and Weil-period modules provide staged
  unfolding (`integral_besselGroup_unfold`, quotient movement, finite representative sets).  The
  reusable principle is to expose one orbit variable at a time and attach a vanishing or size
  theorem before unfolding the next.
* **First-occurrence pruning.** `DescentsVanish` is more useful than a generic multiplicity-one
  slogan: it gives a typed reason that illegal lower lifts contribute exactly zero.
* **Uniform finite-data scalars.** The edge-family seesaw formulas keep their real convolution
  scalar independent of finite data.  Such uniformity is essential when summing many arithmetic
  rows.
* **Consumer-first audits.** Following unique identifiers into all of `New` distinguishes a theorem
  that merely exists from one on the active proof path.  It also exposes import-only edges and
  prevents cohomological or geometric vocabulary from being mistaken for an active mechanism.

## A typed Schanuel amplifier contract

A legitimate migration should instantiate the following data, not merely cite theta lifting.
For levels `j = 0,...,L-1`, require:

```text
V_j          witness space carrying the hypothetical Schanuel relation
L_j          V_j -> V_(j+1), a legal lift/transport
inj_j        L_j(v)=0 -> v=0 on the active subspace
lambda_j     an integer/local functional measuring jet or valuation order
gain_j       lambda_(j+1)(L_j v) >= lambda_j(v) + delta_j
cost_j       a norm/height/covolume bound for L_j
align_j      a seesaw or comparison identity carrying all rows to one endpoint
eval_L       a terminal functional known not to annihilate the active endpoint
```

The contradiction budget is

```text
sum_j delta_j  >  initial arithmetic allowance + sum_j cost_j + terminal error.
```

The audited RH suppliers cover analogues of `L_j`, `inj_j`, parts of `cost_j`, and `align_j`.
They do not cover a Schanuel-specific `V_0`, `gain_j`, or `eval_L`.  Calling the chain a
"multiplicity amplifier" is justified only after these three missing fields are filled.

## Hard gaps for Schanuel

The following are theorem-sized gaps, not formatting or formalization tasks.

1. **Automorphic realization gap.** Construct, functorially from a hypothetical algebraic relation
   among algebraically independent candidates `(z_i, exp z_i)`, a nonzero automorphic/adelic seed
   satisfying the edge, level, and rapid-decay hypotheses.
2. **Per-level gain gap.** Prove a strictly positive and independent jet/valuation increment at each
   theta level.  Rallis injectivity only preserves a witness.
3. **Range and sharp-data gap.** Maintain `2 rank(source) < rank(target)`, sharp finite data, and
   controlled mass throughout a chain long enough to beat the height cost.
4. **Seesaw matching gap.** Produce the exact kernel identity and moderate weights needed by
   `IsSeesawMatched` for the Schanuel endpoint, including a nonzero terminal period.
5. **Label gap.** Give arbitrary exponentials a compatible Hecke/local-representation label so that
   Hecke transfer and false-lift pruning say something about the original relation.
6. **Determinant nonvanishing gap.** Either prove the actual endpoint determinant nonzero, or
   instantiate the positive-type singularity sieve with a finite group action and stabilizer bounds
   on that exact determinant.
7. **Gain-versus-cost gap.** Show the accumulated local length is strictly larger than all
   Archimedean norm, denominator, class-number, and covolume losses.  A formal product estimate alone
   does not give the needed sign.
8. **External-validation gap.** The local Lean interfaces and their internal proofs have been
   audited; their cited literature has not thereby received independent line-by-line validation.

## Immediate research consequences

The strongest new route from this supplier audit is not to apply theta directly to Schanuel.  It is
to attack the current endpoint nonvanishing problem with the positive-type singularity sieve while
keeping the theta contract ready as a second-stage amplifier:

1. Identify a finite quotient acting on the actual determinant/Pluecker endpoint.
2. Realize its correlation kernel as a positive-type function.
3. Bound stabilizers of nonzero source and dual vectors.
4. Obtain one nonzero seed by abundance rather than pointwise sign control.
5. Only then use an injective theta chain, with separately proved local increments, to amplify that
   seed.

This route respects what the audited tools actually prove: positivity selects a seed, Rallis keeps
it alive, seesaw aligns its consumers, and local jet/valuation theorems supply the multiplicity.

## Audit artifacts

* `RH-SHORT-LIB-GEOMETRIC-MODULE-AUDIT.json`: all 306 module records and all exact lexical evidence.
* `build_rh_short_lib_geometric_audit.py`: reproducible extraction of declarations and consumers.
* `check_rh_short_lib_geometric_methodology.py`: independent coverage and evidence checker.

Final status: the supplier methodology is fully classified for the assigned domains; the Schanuel
migration is a precise open contract with eight explicit gaps.  This is not a proof of Schanuel's
conjecture.
