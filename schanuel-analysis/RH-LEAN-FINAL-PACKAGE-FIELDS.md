# RH Lean final package field ledger

This ledger tracks the record fields assembled in
`EveryCharacterOfLiteratureOfVWin.lean`.  Status codes:

* `A`: the supplier and its mathematical descendant chain are audited in
  `RH-LEAN-TOP-CHAIN.md`;
* `M`: the exact supplier is mapped, but some mathematical descendants still
  need field-level audit;
* `P`: not yet mapped.

The adapter has no `P` fields: every field is mapped to a named Lean theorem.
The remaining work is to turn all `M` entries into `A` without treating a
record constructor as mathematical validation.

## Record projections

The three-field `OpenLiteratureStatements` record is projected only as
follows:

| Field | Use | Status |
|---|---|---|
| `localLanglandsExists` | seed for reconstructed LLC | A |
| `galoisRepOfPolarizedPairLit` | polarized-pair Galois row | A |
| `caraianiLocalGlobalDual` | dual local-global row and automorphy package | A |

## `published_results_eigen` (60 fields)

Mapped fields:

`clozelCohomological`, `greenCuspidal`, `heckeLAdicCharacter`,
`chebotarevDegreeOne`, `galoisRepOfPolarizedCuspidal`,
`baseChangeDefiniteUnitary`, `bhattScholzeCrystallineLattices`,
`heckeLAdicCharacterAbove`, `cuspRapidDecay`,
`weilSiegelFormulaUnitary`, `siegelWeilUnitaryConvergent`, `doublingMethod`,
`unramifiedDoublingGL`, `bernsteinZelevinskyFiniteness`,
`formalDegreeCompactDual`, `bernsteinUnitaryProductIrreducible`,
`geometricLemmaFiltration`, `unlinkedProductIrreducible`,
`depthZeroJacquetInjective`, `jacquetShalika`, `automorphicFormsFiniteGL`,
`localGlobalAboveL`, `regularAlgebraicPurity`, `globalArtinReciprocity`,
`heckeLAdicParameterAbove`, `deRhamPotSemistable`, `harishChandraFinite`,
`greenRegularCharacters`, `zelevinskyPolynomialRing`, `rayClassFieldSt`,
`rayCharacterArtin`, `genericUnitaryDualGL`, `standardCosocleGL`, `cheb`,
`discreteSeriesCover`, `harishChandraModules`, `casselmanWallach`,
`weilRepresentationUnitaryPair`, `discreteSeriesExists`,
`discreteSeriesClassification`, `strongApproxSU`,
`siegelWeilUnitaryConvergent2`, `harishChandraAnalyticity`,
`cuspTraceClass`, `dixmierMalliavinFactorisation`, `flathFactorisation`,
`cMCurveGoodOutsidePrimeSt`, `weberRayFieldSt`,
`discreteSeriesCoverExists`, `siegelWeilUnitarySchrodinger`,
`siegelEisensteinContinuation`, `siegelEisensteinSimplePole`,
`schurOrthogonalitySquareIntegrable`, `litN`, `toHypothesesX`, `nLink`,
`depthZeroSupport'`, `localFiniteness`, `localTateDuality`,
`localEulerChar`.

Status: `A` for `litN`, `nLink`, `localFiniteness`, `localTateDuality`,
`localEulerChar`, `chebotarevDegreeOne`,
`galoisRepOfPolarizedCuspidal`, `localGlobalAboveL`, and
`regularAlgebraicPurity`, `globalArtinReciprocity`, and
`heckeLAdicCharacter`, `heckeLAdicCharacterAbove`,
`heckeLAdicParameterAbove`, `deRhamPotSemistable`, `cuspRapidDecay`, and
`bernsteinUnitaryProductIrreducible`, `bernsteinZelevinskyFiniteness`,
`geometricLemmaFiltration`, `formalDegreeCompactDual`, `discreteSeriesExists`,
`harishChandraModules`, `discreteSeriesCoverExists`, `cuspTraceClass`, and
`flathFactorisation`, `cMCurveGoodOutsidePrimeSt`, `weberRayFieldSt`, and
`siegelWeilUnitarySchrodinger`, `siegelEisensteinContinuation`, and
`siegelEisensteinSimplePole`, and `schurOrthogonalitySquareIntegrable`; `M` for
the other 30 fields.

### `cuspRapidDecay` descendant closure

The `cuspRapidDecay` field is supplied by `GlobalTheory.RapidDecay.cuspRapidDecay`,
which proves `CuspDecayBound` and then applies `cuspRapidDecay_of_bound`.  Its
active chain has been followed through the quotient-height comparison and all
five direct geometric/analytic suppliers.  Every adelic point is first put at
a controlled cusp scale by finite adelic reduction and a quantitative Mahler
criterion.  If the scale is small, a short integral vector produces a rational
isotropic subspace and its unipotent radical; strong approximation then gives
the required rational translates.  Cuspidality makes the constant term over
the compact unipotent quotient vanish, so the value is bounded by variation
along that radical.  A local matrix logarithm, proved from Mathlib's inverse
function theorem for the matrix exponential, converts near-identity
translations into Lie derivatives with a linear norm bound.  The elementary
iteration lemma repeats this one-scale gain enough times to obtain arbitrary
powers of the quotient height.

The supporting preservation theorem for right derivatives is also proved in
the repository: it differentiates the constant-term integral under a compact
probability measure and separately preserves automorphy, finite level,
smoothness, moderate growth, central finiteness, and K-finiteness.  The
`NearCuspScale` adapter was traced through its actual implementations of the
positive first minimum, rational conjugacy of unipotent radicals, short-vector
cusp cover, and quantitative Mahler reduction.  No `sorry`, `admit`, local
`axiom`, or projection of `CuspRapidDecay` itself was found on this active
path.  This closes the field's mathematical descendant chain at the same
immediate-supplier boundary used for the other `A` fields; the imported
general reduction-theory libraries remain part of the repository-wide
all-lemma audit.

### `bhattScholzeCrystallineLattices` active frontier

This field remains `M`.  The final adapter first proves
`BhattScholzeIntegral` by `GlobalTheory.BSP.bhattScholzeIntegral`, then applies
the concrete coefficient-restriction theorem `bhattScholze_coeff`.  The latter
is not a cast: it restricts a finite-extension coefficient lattice to
`Z_l`, proves finite generation and torsion-freeness, clears denominators to
show that its `Q_l`-span is all of the representation, and proves that
crystallinity is unchanged by restriction of scalars.

The integral theorem has two real clauses.  Existence transports a crystalline
`Z_l`-lattice to an etale realization of a prismatic F-crystal.  Full
faithfulness constructs an F-crystal morphism from a Galois-equivariant lattice
map and proves uniqueness after etale realization.  Model independence is
proved explicitly by mutually inverse morphisms between any chosen Ainf model
and the canonical Ainf object.  The Breuil--Kisin datum is constructed from a
uniformizer, its Eisenstein polynomial, the Witt residue field, an evaluation
map into Ainf, and the equality between the Eisenstein ideal and the kernel of
Fontaine theta.  Its Frobenius period is built from compatible roots of unity,
a Teichmuller element, and an Ainf unit solving a Frobenius equation.

The remaining unclosed descendants divide into two large groups.  The first
builds a seed from a crystalline representation: invariant Bcris periods,
Frobenius over Witt vectors, integral Acris periods, de Rham filtration
generators, a Breuil--Kisin modification, and finally bounded disc periods.
The second turns that seed into a stratified phi-module and then a framed
prismatic F-crystal; the full-faithfulness direction additionally lifts an
equivariant period-matrix intertwiner over the Breuil--Kisin ring and descends
the resulting morphism over prism covers.  Their immediate constructors have
been read and contain no local proof placeholders, but their numerous
`...Statement` descendants have not all been reconciled with implementations.
Accordingly no status promotion is made yet.

One apparent published boundary inside the seed construction has already been
removed.  `tied_regular_and_onto` invokes the `FontaineBcris` interface, but
the active argument supplies it with the repository theorem
`fontaineBcrisBasicTheorems_proof`.  That theorem derives the package from
injectivity of `Om_l tensor Bcris -> BdR`; the injectivity proof uses linear
disjointness and a Gauss-norm argument.  The remaining Fontaine clauses are
then proved internally: the fundamental exact sequence, surjectivity of its
map, surjectivity of `1 - phi` by adic lifting and denominator clearing, and
regularity of Galois-stable Bcris lines via a finite-inertia character and an
unramified Ainf period.  Thus `FontaineBcris` is not a new terminal literature
assumption on this path, although the lower period-ring lemmas used by these
proofs are still included in the active frontier.

## `published_results_first` (53 fields)

Mapped fields:

`greenSeriesSt`, `linnik`, `complexMultiplicationJSt`, `cuspidalMirabolic`,
`weylBranching`, `bernsteinUnitaryProductIrreducible`,
`zelevinskyPolynomialRing`, `bernsteinZelevinskyFiniteness`,
`cuspTraceClass`, `flathFactorisation`, `weilSiegelFormulaUnitary`,
`rallisInnerProductConvergent`, `doublingMethod`, `unramifiedDoublingGL`,
`hermitianLocalGlobal`, `quadraticClassFieldTheory`, `borelCasselman`,
`radfordShufflePolynomial`, `dixmierMalliavinFactorisation`,
`schurOrthogonalitySquareIntegrable`, `heckeLPartialContinuation`,
`logDerOne`, `kFiniteVectorsUnitary`, `discreteSeriesLowestKType`,
`holomorphicDiscreteSeries`, `gKGlobalisation`, `cuspBounded`,
`strongApproxSU`, `heckeLEntireAndNonzeroAtOne`,
`realMetaplecticRepresentation`, `cuspDecayBound`, `gLHoweDuality`,
`kudlaSplittingSplitUnitary`, `metaplecticRepresentation`,
`harishChandraModules`, `discreteSeriesCover`,
`idealInvariantsOneOrbitSt`, `hermitianHassePrinciple`, `stoneVonNeumann`,
`discreteSeriesUpqExists`, `formalDegreeCompactDual`,
`thetaRationalInvariance`, `discreteSeriesHermitianUnique`,
`discreteSeriesExists`, `harishChandraFinite`, `cuspRapidDecay`,
`weilRepresentationUnitaryPair`, `discreteSeriesCoverExists`,
`cuspDecaySobolev`, `casselmanWallach`, `howeDualityReal`,
`siegelSetUnitary`, `weilRepresentationExists`.

Status: `A` for `greenSeriesSt`, `siegelSetUnitary`, `heckeLEntireAndNonzeroAtOne`,
`heckeLPartialContinuation`, `logDerOne`, `linnik`, `complexMultiplicationJSt`, `cuspidalMirabolic`, `weylBranching`,
`cuspBounded`, `cuspDecayBound`, `cuspRapidDecay`, `cuspDecaySobolev`, and
`bernsteinUnitaryProductIrreducible`, `zelevinskyPolynomialRing`,
`bernsteinZelevinskyFiniteness`, `formalDegreeCompactDual`, `discreteSeriesUpqExists`, and
`discreteSeriesExists`, `harishChandraModules`, `discreteSeriesCoverExists`, `cuspTraceClass`, and
`flathFactorisation`; the other 30 fields are `M`.  The top theta
data flow is audited, and the full Siegel-set/rapid-decay supplier has now been
reconciled, but the remaining individual analytic/local representation
suppliers still require field-by-field descendant reconciliation.

## `published_results_arithmetic` (28 fields)

| Field | Supplier wrapper | Status |
|---|---|---|
| `p1` | `toroidal_compactification_of_literature` | M |
| `p2` | `vol_ge_of_literature` | M |
| `p3` | `vol_nef_of_literature` | M |
| `p4` | `ar_calc_of_literature` | M |
| `p5` | `abelian_de_rham_of_literature` | M |
| `p8` | `ray_class_field_st_of_literature` | M |
| `p12` | `semistable_reduction_st_of_literature` | M |
| `p13` | `strong_approx_su_of_literature` | M |
| `p14` | `green_series_st_of_literature` | M |
| `p16` | `good_chern_weil_of_literature` | M |
| `p19` | `landherr_st_of_literature` | M |
| `p20` | `hasse_norm_st_of_literature` | M |
| `p22` | `semi_abelian_hom_extension_of_literature` | M |
| `p23` | `induced_simple_lowest_alcove_of_literature` | M |
| `p25` | `principal_polarisation_one_section_of_literature` | M |
| `p26` | `ab_mul_n_st_of_literature` | M |
| `q1` | `grothendieck_messing_of_literature` | M |
| `q4` | `prismatic_dieudonne_hodge_of_literature` | M |
| `q6` | `kawamata_viehweg_of_literature` | M |
| `q7` | `nef_numerics_of_literature` | M |
| `q8` | `l2_extension_log_canonical_of_literature` | M |
| `q9` | `arith_hilbert_samuel_of_literature` | M |
| `q10` | `chow_form_exists_of_literature` | M |
| `q11` | `cycle_heights_of_literature` | M |
| `q13` | `serre_holomorphic_sections_of_literature` | M |
| `q15` | `nadel_vanishing_and_non_klt_divisor_of_literature` | M |
| `q16` | `principalisation_of_literature` | M |
| `q18` | `formal_algebraisation_of_literature` | M |

The composition from these fields to `CovolumeBoundOfX` is audited; the
remaining `M` work is the mathematical descendant audit of each supplier.
For `p1`--`p4`, the exact proposition strengths and their main constructions
are now audited: smooth/SNC/log-KS toroidal models, seven-part arithmetic
intersection calculus, Hilbert--Samuel volume lower bound, and its nef
consequence.  They remain `M` only at the imported primitive layer (integral
compactification/blowup separation, Poincare--Lelong, resolution,
principalisation, nef numerics and ample Hilbert--Samuel).

For `p5`, `p8`, `p12`--`p14`, `p16`, `p19`--`p20`, `p22`--`p23`, and
`p25`--`p26`, the exact proposition strengths and principal constructions are
also audited.  These cover abelian de Rham comparison/duality, the ray-class
projection of global Artin reciprocity, potential semiabelian reduction,
special-unitary strong approximation, Green-series construction from finite
GL cusp labels, good Chern--Weil reduction to polynomial representations,
Hasse norm and Landherr, semiabelian homomorphism extension, lowest-alcove
simplicity, the one-dimensional principal-polarisation section space, and the
`n^(2g)` torsion count.  They remain `M` only because the deepest imported
classification, comparison, approximation, norm, extension, and growth
primitives have not yet been reconciled declaration by declaration.  The
route `p5 + AbelianLifting -> GrothendieckDeformation -> q1` has also been
identified.  The main construction paths for all remaining `q` fields are now
also audited: prismatic Dieudonne data, Kawamata--Viehweg descent and base
change, nef numerics, L2 extension, arithmetic Hilbert--Samuel,
degree-normalized Chow forms, cycle heights, Serre analytic/algebraic section
comparison, Nadel/non-klt output, closed principalisation, and formal
algebraisation.  Consequently all 28 fields have an exact package-level
ledger.  Their statuses remain `M` while the deepest imported primitives are
still being reconciled individually.

## Intermediate packages

`literature_local` has 19 mapped fields; all are `M` except the LLC seed and
Brauer/class-field inputs already covered in the main ledger.

`literature_automorphy` has 16 mapped fields.  The two record-backed fields
`gal` and `car` are `A`; the remaining local/global automorphic suppliers are
`M` pending reconciliation with the earlier Galois and trace-formula audits.

`literature_cohomology` has 12 mapped fields.  Poitou--Tate, global/local
Euler characteristics, local finiteness, local Tate duality, Greenberg--Wiles
and unramified orthogonality have all been traced in the main ledger; this
package is `A`.

## Final consumers

The following package-to-conclusion transitions are audited:

The `weilRepresentationExists` descendant used on the theta side has now
been reconciled through its main construction: hyperbolic-plane removal,
rational Darboux coordinates, almost-everywhere self-dual lattice vacua, the
lattice Heisenberg representation, auxiliary-character twisting, and
transport to the unitary Schwartz/doubling realization. It remains `M` only
under the ledger's strict all-descendants convention, since several imported
CM/adelic lattice primitives still require individual entries.

1. `theoremK_head2` produces both `ThetaIntegralsAgree` and `LocalMatching`.
2. `topCovolSlim2_use_alt_alt` produces `CovolumeBoundOfX` through the
   covering/height/truncation chain.
3. `nonempty_hyps_definite_side_of_closed_bound` combines the six packages
   into the nonempty final hypothesis bundle.
4. `every_character_of_theta_integrals_local_matching` combines that bundle,
   Green regularity and `VWin` to prove `EveryCharacter`.

The direct final-consumer layer has now been separated from an older parallel
adapter.  `EveryCharacterE` contains the earlier `HypothesesUE`/`CovolX`
version of the same maximum-of-two-threshold construction, whereas the active
final theorem uses the strengthened `UnitaryGroupThirdPlaceHypotheses`,
`CovolumeBoundOfX`, and `RecTExists` statements in
`SiegelEisensteinSecondTermHypotheses`.  Thus the former is not being counted
as an independent proof of the active conclusion.

Three active theta-side descendants have also been audited.  The short
`FunctionalsSeparateOfHoweUnramOfSiegelWeil` adapter invokes the real
functional-separation theorem with the local input package, unramified Howe
duality, convergent Siegel--Weil, and the explicit real-place input.
`TestVectorAtDatumOfJoin` is a genuine assembly: it derives twisted Weil
convergence, local matching and equality of theta integrals, packages the
theta-lift row properties, obtains nonvanishing from the Hecke functional
equation, and combines functional separation, cuspidality, local factor
ratios, tower identities and an extension field into the required rational
row test.  `EvaluationGridOfJoin` constructs an eventually valid evaluation
grid from a Weil--Deligne realization, separated linear functionals, twisted
base/constant choices, number-field control of all characters, jets and
ratios, and the finite carry/transfer data.  Their own direct suppliers remain
part of the strict descendant frontier.

Four more direct imports of the active final-hypotheses file are resolved.
`TopPlug` is the last logical bridge: a nonempty closed/link hypothesis bundle
and Green plus `VWin` give zero-freeness for all primitive characters, and the
imprimitive reduction gives `EveryCharacter`.  `At23OfAll` obtains the family
bound by combining the separately constructed nonnegative constants at rows
two and three, then wraps the universally closed family statement into the
linked-row predicate used by the final hypotheses.  `Prm1` is definitional:
the dependence parameter is the parameter package attached to the chosen
extension list, empty selector extension and unrestricted geometry.  `RowGood`
defines the six row predicates (ties/labels, goodness, geometry, multiplicity,
kappa and defect) and proves that an already available row can be inserted
into `LinkedAt` by the trivial large-base property and predicate strengthening.
The mathematical suppliers of the row-two/row-three constants and of the
final shape theorem remain below this layer.

The next four files clarify where construction stops and specification begins.
`ColumnChoiceWithTies` defines the selected spectral, row-side, height and
square-integrable-column data, packages them into `BundleCondition`, and gives
the canonical projections from any raw selection.  `Hyps` is the full final
hypothesis record: it stores bounded realization rows, twists, primitivity,
lambda/divisor/decomposition conditions, counting and irreducibility data,
selected spectral estimates, definite-side bounds, service/zero-locus data,
mass formulas and the requested closed family property.  It is a contract,
not a proof that these fields exist.

Likewise, `CountsIrreducibilityConstants` defines the exact nonnegative
counting constants and irreducibility-count condition consumed later; their
existence is supplied elsewhere.  `BoundAtTwoThreeFamilyFon` defines the
function-parametrized setup and proves only the sound projection
`BoundAtTwoThreeFamily -> BoundAtTwoThreeFamilyFonAlt`, using the setup's Sha,
canonical family and killing fields.  Therefore the genuine analytic frontier
remains the producers `exists_nonneg_twoC_constants_of_prints` and
`exists_nonneg_threeC_constants_of_prints`, together with the constructor of
the `HypsAlt` record.

Four further final-row modules are classified.  `DefiniteSideCondition`
defines the exact universal implication expected on the definite side: from
primitive-link covolume/onto/isometry data, pass conditions, numerical facts
and division compatibility it demands tied division data, equality with the
selected division object, and all row bounds.  `ExportSt` similarly defines
the eventual point, two-run, record-object, export/maximality, geometry,
twist/share/bad-place/exponent/page and surjectivity statements.  Neither file
asserts those definitions automatically.

`LeafInfinitePlaceBound` does contain a substantive assembly theorem.  It
defines sixteen leaf conditions and proves their closure under conjunction and
change from the trivial tie.  Taking maxima of all grid and numerical
thresholds, it combines them with function existence, scale and bundle data,
then applies the numeric functional-lower-bound theorem after checking the
kernel, root-of-unity and height-map substitutions.  This yields
`ConstantFunctionFits`.  `FourierCoefficientFitOfJoin` feeds that closure
through `fittedFunction_at_zero_close_alt`, unpacking the five join components
and adding theta equality, local matching, functional separation and the
lambda lower bound.  The individual sixteen leaf suppliers and the fitted
zero theorem remain transitive dependencies.

The realization/extension layer is now mapped.  `Realised` constructs a
`PtAt` from an indefinite realization plus normalization and recursion data,
records the exact compatibility and point conditions, and supplies an
induction principle that transports facts from the constructed point to an
abstract realized point.  In particular it recovers the recursive frame,
character valuation and compatible additive-character choice.  Eventual point
properties are combined by taking maximum thresholds.

`SurjectiveAndLowWeightOfUnramifiedExponents` is an explicit two-branch
package theorem.  Its onto branch combines Green/Clozel, l-adic Galois and
base-change/crystalline inputs with the reconstructed local Langlands package;
its low-weight branch combines rapid decay, Siegel--Weil, doubling,
unramified doubling, Bernstein--Zelevinsky finiteness and formal degree.
`NormChoiceOfExtension` defines the full norm-realization witness, including
Galois/frame compatibility, height-one primes, rationality and depth, and
turns an extension family into the required existential `NCondition`.
`SettingsFormsExistList` adds list pins to `extensionWithLaw` and precisely
states the successive settings/forms, series, moduli and finiteness lifting
obligations.  These latter files define the witnesses and obligations; the
theorems producing `extensionWithLaw` and the successive intermediate levels
remain below them.

The remaining direct extension modules of the active final file have now been
read.  `GeometricWeakTies` and `CoreAltAltBis` define the twelve-component open
parameter package and its parameter/reciprocity linkage, including exact
spectral, Galois, character and geometric compatibility fields.
`ExtensionWithAtProperty` and `ExtensionWithOrigin` strengthen an existing
norm-choice extension by product with, respectively, an arbitrary point
property and origin/list/saturation/kept data; they do not manufacture the
underlying extension witness.

`OpenOrbitOfUnramifiedExponents` is the actual open-package assembly.  It
constructs primitivity and decomposition rows, tie and selection-jump rows,
main third-place multiplicity inputs, division and lambda/kappa rows,
Langlands-good and label rows, geometric weak ties and the definite-side row,
using the real-group, Harish--Chandra, theta/doubling and LLC suppliers.  It
then fills all twelve `OpenParameterStatements` fields.  `RowFunAtGridA`
intersects the needed open rows, chooses a compatible summand selection,
derives the seven duties and point rows, and applies the eventual constant-
function fit above a common grid threshold.

`OpenAndLinkedOfStrongerExtension` proves monotonic transport of every linked
row and all twelve open fields from a stronger extension by the fewer-cores
map.  `LinkedBundlesL3OfOpen` intersects primitivity, division, goodness,
geometry and class-sum rows and applies the covolume theorem to produce the
eventual `L3` row.  `SameGaloisLevelExists` defines the successive Galois,
rational/cuspidal, settings, series, moduli and strict-Henselian character
levels and the default extension with its local law; this file specifies the
stage-existence statements rather than proving all of them.

Finally, `HypothesesNonemptyOfUnramifiedExponents` performs the real record
construction.  It obtains large unramified-exponent bundles, geometric/Galois
inputs, onto and lambda bounds, the open package, and the cohomological norm
row; transports open and norm rows to the point-decorated origin extension;
builds all remaining rows; and passes them to `nonempty_hyps_of_allRows_alt` to
produce `Nonempty (HypsAlt ...)`.  `CohomologicalCsdTempered` itself imports
only `Mathlib` and contributes no theorem.  `IsRecTOfIsRec` defines the
strengthened LLC law and proves ordinary `IsRec` implies `IsRecT` only after
adding `DepthZeroTypeInertia`; its extra laws include dimension, segments,
cuspidality, twists, central character, duality, injectivity, tame depth and a
finite-field type law.  Thus `RecTExists` is not being silently identified
with bare LLC existence.

All project imports directly listed by
`SiegelEisensteinSecondTermHypotheses.lean` now have named audit entries.  The
strict remaining frontier is their transitive theorem suppliers, especially
the row-two/row-three bounds, the twelve open-row producers, intermediate
extension existence, leaf estimates and the all-rows constructor.

The two previously isolated local-bound producers are now audited at their
main implementation layer.  `NRowTwo` and `NRowThree` both choose the explicit
nonnegative constants `A = 6000` and `B = 30000`.  For row two, the proof
derives primality and membership in the host's small set, excludes the two
auxiliary `g` primes, obtains the local split conclusion, extracts the required
cover/weight/zero data, proves the needed two-adic level divisibility, and
applies the cyclotomic small-prime bound.  For row three it additionally
excludes `q` and the discriminant prime, obtains the split alternative and
Jacobi symbol, proves the local level is one, and applies the level-equality
version of the same bound.  In both cases elementary floor and size estimates
close the numeric side, and threshold zero makes the conclusion uniform over
the family.  The shared `conclusion_split_alt`, row declarations and
small-prime-bound implementations are now the lower frontier.

That shared layer has now been opened.  `ConclusionSplitOfHub` is a large
admission proof, not a wrapper: it derives admissible parameter jumps, point
and ambient data, de Rham/crystalline decompositions, nonzero jump sets,
lifted exponent bounds, invariant-length and block conditions, character-
polynomial relations, closed-family duality, residual admissibility,
Bloch--Kato annihilators and local Tate finiteness; these fill the complete
`admitted` record consumed by the split-case Sha-bound theorem.

`NumRow` explains the numerical constants.  The generic split bound gives
`costC L (6*c) (30*c) l` after combining finite Sha length with the explicit
split estimate.  The cyclotomic specialization chooses `c = 1000`, proves the
cyclotomic exponent, `cBL`, `eL`, logarithm and level estimates from the host
size bounds, and normalizes `6*1000` and `30*1000` to `6000` and `30000`.
The second variant derives the needed level equality from small-prime
membership.  Thus the published constants have a visible arithmetic origin;
the remaining lower frontier is `NumSplit`, `NumCost`,
`CyclotomicWeightExponentLe`, and the split-case Sha-bound theorem.

The first three numerical descendants are now resolved.  In
`CyclotomicWeightExponentLe`, `lamN` is bounded by three copies of the base
lambda function; this gives explicit `eL`, weight-exponent and `cBL` estimates.
The intermediate constants are at most `540` and `720`, so the common `1000`
is a deliberately uniform slack constant, not an assumed asymptotic.

`NumCost` proves the later global cost majorant from prime-factorization,
rank and logarithm bounds.  It controls the conductor level by taking logs of
`2^v <= n^2`, bounds `log_b(2h)`, and absorbs all polynomial factors into
`x^C` under the displayed explicit lower bound on `C`.  `NumSplit` proves the
local arithmetic estimate itself: primes above `l` are finite, the sum of
their ramification-times-inertia degrees is bounded by the global degree,
cardinality is bounded by that degree sum, and the valuation/row/column terms
are split into six explicit inequalities.  Summing them yields coefficients
`6` and `30`; `boundSplit_le` substitutes the actual row/column and invariant
data.  No new proposition-valued interface is introduced in these three
files.  The remaining branch below the constants is now the theorem that
produces `EmbeddingTypes.ShaBoundTheoremB` from the admitted split data and
its cohomological inputs.

The split-case theorem entry has also been checked against its implementation.
`SplitCaseBoundAtPointOfAdmittedItemsStatement` imports and delegates to the
concrete `SplitCaseBoundAtPointOfAdmittedItems` theorem.  The implementation
extracts jump and row-length bounds from `admitted`, reconstructs the needed
`admG5` and specialized `admG2` conditions, then invokes the global lattice-
index theorem with Artin reciprocity, local Tate duality/Euler characteristic,
Bloch--Kato annihilators, local finiteness, tame/block, unramified and
Fontaine data.  `length_bound_of_theorem` converts that output into
`ShaBoundTheoremB`.  The active frontier on this numerical branch is therefore
the Selmer/local length theorem underlying
`globalLatticeIndexTheorem_of_lengthBoundAtPlaces`, not a statement-only
placeholder.

The Selmer/global-lattice implementation below that entry is now audited.
`SelmerLengthBoundAtPointStatement` delegates to the concrete
`SelmerBoundAtPoint.main`.  That theorem creates two explicit typeclass facts:
the local-duality/class-field core assembled from Artin reciprocity, local Tate
duality and Euler characteristic, and the finite-invariants core.  It then
calls `theorem_n5_from_inputs` with every local length, lift, Fontaine,
Bloch--Kato, continuity and tame input.

`StatementOneBFromUnramified` proves the latter closure rather than assuming
it.  It shows wild inertia acts trivially by comparing a `p`-power kernel with
an `l`-power torsion exponent, constructs the self-good and q-power inputs,
normalizes the representation, proves the rho/TB/character/first-local/row-tie
open conditions, and supplies the missing scalar-tower instance.
`StatementOneBChangedOfOpen` then builds normalized ring data, packages those
open conditions as `SelmerInequalityThree`, and uses the display/G2 theorem to
obtain the global lattice-index conclusion.

Both finite-invariants branches are constructive.  `LengthInvariantsLtTop`
uses finite-dimensional descending intersections to select finitely many group
elements, a left inverse over the fraction field to clear denominators and
produce a nonzero killer, and finite DVR quotient length to bound the invariant
submodule.  `FiniteLengthInvariantsNegTwistKmodO` obtains a killer directly
from an inertia element whose cyclotomic value is
`1 + l^s`, then embeds the killed submodule into a cyclic fraction-field
quotient.  `LocalDualityClassFieldFactsOfArtinTateEuler` explicitly fills all
thirteen fields of the local core from decomposition-group, integral/rational
duality, cohomology-shape, unramified, topology and elementary suppliers.
The next frontier is the four direct modules used to turn the open conditions
into `SelmerInequalityThree` (`BKaClause`, `ColLx`, row tie and unramified
input), plus the display/G2 theorem below `selmer_inequality_three`.

Those open-condition suppliers are now checked.  `BKaClause` transports the
Bloch--Kato annihilator through the local row lattice and de Rham comparison
to the required cup-product vanishing, and derives the row tie from the
placewise length bound.  `ColLx` constructs the controlling column lattice by
combining crystalline and negative-weight comparisons, Tate finiteness and
orbit continuity.  `RowTieInOf` assembles row submodule, orbit, matrix,
topological and finite-generation clauses from the finite-free row lattice.
`UnramifiedInputOfAdmitted` maps the admitted trivial unramified H1 condition
through an explicit cocycle functor to finite cocycles (including the zero
fallback), and proves the normalized de Rham and row-tie comparison.

The display/G2 path has also been followed two layers lower.
`TheoremFromNormalizedOpenThree` adds the two lift conditions and reduces the
third open package to `SelmerInequalityTwo`; `TheoremFromNormalizedOpen`
adds the finite-place cover, no-fixed-vector and row/column separation data.
`SelmerInequalityOfInputs` then constructs all topology and tensor-lattice
instances, instantiates the abstract `RealDisplayAllK` theorem with the actual
column/row local conditions, extracts its Selmer inequality and valuation
parameter, and assembles `SelmerLengthInequality` together with row lengths,
the DVR valuation, first-block cardinality and invariant-display matching.
The next frontier is therefore the implementation supplying `RealDisplayAllK`
and its finite-class/continuous-lattice machinery, rather than any of these
already explicit adapters.

The `RealDisplayAllK` supplier is now followed through the ramified-block
ring and display layers.  `normalized_ring_data` invokes
`ring_objects_exist`, obtains the actual block algebra, and feeds its
`displayFree` conclusion to `realDisplayAllK_of`; the latter constructs the
row and column lifts, all higher and first-block local conditions, the class-
number contribution, and finally applies `LocalToDisplayFree`.  Thus this
layer is an implementation, not an exported proposition field.

`ring_objects_exist` is a short assembly over the 576-line
`ring_objects_of_matrix_data`.  That proof constructs the split-root parameter
space, pulls the coefficient algebra to it, defines an integral specialization
by clearing the fraction-field evaluation, proves block triangularity, and
builds every block representation.  A polynomial in the perturbed corner
produces a rank-one quasi-idempotent `E`; evaluation at the distinguished
point makes it zero on block zero and all blocks at least two, and scalar by
`delta` on block one.  Residual absolute irreducibility gives surjectivity of
the zero block, while one-dimensionality gives surjectivity of every other
block.  The proof also establishes Noetherianity, the scalar towers, the
finite split cover and all fields of `RingTop`.

The display inequality itself is decomposed rather than postulated.
`free_of_bound` calls `top_length_bound_via_splitting`, which transports the
rho and chi open packages through `bridgeRho`, `bridgeChiOne`, and
`bridgeChiC`.  `length_bound_via_splitting` first applies the global column
bound and then uses `collectAlt` to add the block-zero, block-one and higher-
block budgets.  The three budgets are supplied by `blockRhoLat`,
`blockChiOneLat`, and `blockChiCLat`; all are adapters to concrete full proofs.

The concrete counting core has also been checked.  `globalConcrete_of`
chooses a generic finite matrix, proves its determinant vanishes on the target
fibres by a nonzero coker functional, descends that determinant to the base
coefficient algebra, and factors its valuation by block triangularity.  The
rho proof identifies the column-relation kernel, proves coboundaries are
killed by the square of the scalar parameter, and bounds the remaining kernel
by embedding it into products of local invariant kernels and scalar-
multiplication kernels.  The chi-one and chi-c proofs similarly embed their
kernels into explicit products, combine row/Selmer quotient bounds, and close
with elementary extended-natural arithmetic.  The current lower boundary is
the direct suppliers used inside these concrete proofs (`descent`, `vccSpan`,
generic finite presentation, determinant-kernel length, and the local
selection/relaxation lemmas), plus the still-open theta/Galois/covolume side of
the final package.

The theta fitted-function branch is now audited through all sixteen leaf
suppliers used by `FittedFunctionAtZeroClose`.  The statement files merely
rename concrete implementations.  Minimal mass is obtained from the fitted
test; the unique-map proof constructs and normalizes a root-of-unity tuple,
uses theta evaluation and nonzero convolution coefficients, and descends a
complex matrix to the rational tuple.  The kernel proof separately shows the
kernel of the value matrix is exactly the prescribed `U`, using `Pq`
surjectivity, function separation and the same nonvanishing formula.

The finite/away fixed-point and infinite-height suppliers merge eventual
thresholds and apply their placewise formulas.  The infinite-place bound is
an explicit numerical proof: it bounds `Lp`, the representation dimension and
the scale constant, then feeds the resulting lower estimate to the
infinite-place probe.  The square-root, density, integrality, archimedean and
theta-height rows all unpack the fitted square data and transport their exact
inside/outside or denominator/norm estimates to the leaf records.  The weight
row proves both the linear and logarithmic bounds from `maxWt <= 10*b`.

The final four no-tie leaves are concrete too.  `desHLeaf_alt` derives the
lattice and rank hypotheses from page-window inequalities.  The rank-gap proof
uses explicit thresholds including `20480`, derives lower/upper bounds for the
design rank and scale, and closes through the tree arithmetic theorem.  The
ramified-sum proof uses the prime-power norm of every ramified place and the
global sum of log norms.  Polynomial descent expands the full polynomial cost,
uses threshold `13000000000*C^4`, and absorbs it into `X^CH` under the explicit
`CH` lower bound.  The lower frontier of this theta branch is now the direct
DivisorProofs identities and local-type joined estimates consumed by these
sixteen implementations; the Galois norm and covolume rows are separate open
branches.

The remaining suppliers below the counting core are now resolved to library
foundations.  `genericFin` uses Smith normal form to isolate the relevant
minor and a multivariable-polynomial degree bound to choose one residue-field
point where every block minor is a unit.  `finPres` gives an actual finite
presentation of the column module, and the coker/Hom equivalence identifies
its block Hom lengths with matrix kernels.

`lenKer` and `lenCoker` prove both determinant cases.  For nonzero determinant
they identify the kernel or coker with the expected DVR quotient and compute
its length by Smith normal form.  For zero determinant they normalize a
nonzero null vector at a coordinate of minimal valuation and, for every
natural `k`, embed or quotient onto `O/(pi^k)`; this proves length `top`, not
merely a loose bound.  `descent` expands a split-cover coefficient and uses
fibrewise injectivity to put every base coefficient in the congruence ideal;
`vccSpan` is the resulting valuation monotonicity under span operations.
`lenChain` and `selRelax` are exact-sequence and restriction-map arguments.

Finally, the two generated-looking lemma files used here are substantive:
`SecondBlockLemmaA.goal1` proves additivity of the DVR valuation on finite
products by induction, while `AddValuationProducts.goal1` derives the
finite-free quotient-length/determinant formula from Smith normal form.
`RightMulEpsAlgebraMap` proves the needed Matlis-duality length identity by
decomposing finite-length DVR modules into cyclic summands.  This closes the
project-level dependency chain below the `RealDisplayAllK` counting engine;
the active final-package frontier is again theta, Galois and covolume.

The Galois norm row has now been expanded below `CFinal`.  `PreAtMem` builds
the full pointwise `GaloisPreconditions`: theta/local inputs give admissibility
and the first provision, the three-prime theorem gives residual
irreducibility and tame eigenvalues, multiplicity reduction gives the `Z`
condition, and the remaining fields supply weights, blocks, unramified/depth-
zero data, coincidence, largeness, finite triples and common twists.
`CFacts` restricts these data across a good cut, reconstructs de Rham weight
jumps and G5/G6, and assembles `NormChoiceFacts`; compatibility ties survive
the eigen-restriction.  `LinkNFam` then chooses such cuts pointwise, builds the
family facts, applies the explicit row-two/row-three bound, and transports the
result to a linked `LinkN` row.  The remaining Galois frontier is the direct
Hecke-Galois criteria below `FactsOfPre`/`LinkNOfGd` and the many pointwise
suppliers imported by `PreAtMem`.

The covolume row is also traced through its selection layer.
`LinkedBundlesL3OfOpen` combines primitive, divisor, goodness, geometry and
class-sum rows, chooses a compatible summand, proves the seven duties, and
constructs `RowPointSummands`.  `EvWPRowsOfRows` obtains those rows from
primitive frames, divisor data, the class-sum pin and compatibility.
`EventualL3OfCovolume` applies the tied on-point theorem to `CovolumeBoundOfX`
and `RecTied`, yielding the actual `L3` row.  `LinkedTies` constructs the
required class-sum pin and `RecTied` property from extension readings and ray-
field data.  The next covolume frontier is therefore
`EventualL3OfCovolumeTied`, `EventualRowsOfClassSums`, and
`ClassSumDivisorAll`, not the already explicit linkage wrappers.

The three named covolume frontiers are now audited.  `eventual_L3_of_covolume`
specializes `eventual_points_of_row_ties`; that generic theorem intersects the
closed hypotheses, takes the maximum of the row/point thresholds, and
substitutes the selected point into the guarded pointwise estimate.
`evW_pRows_of_rows` obtains representation inputs, normalized class-sum parts
and all row properties by the same explicit threshold mechanism.

`ClassSumDivisorAll.linked_ties` constructs the exponent reader, obtains the
part-tie row over a ray field, transports witnesses across linked bundles,
and performs induction over the built bundle.  In the terminal case it
combines `TwAllAt`, divisor goodness, exponent reading, class-sum divisibility,
`RecTied`, and `More`.  Exponent reading proves equality of the packed side
with an updated side by dependent/HEq transport.  Class-sum divisibility
derives `ClassSumPin` from the theta evaluation identity, divisor rows, and
the nonempty height-counting package.  The remaining covolume frontier is
therefore below the pointwise `CovolX` estimate and the representation/divisor
suppliers, not these family wrappers.

The Hecke--Galois cut comparison is quantitative.  `eta_le` compares original
and cut local Hecke-module lengths using a base-changed endomorphism acting by
the finite rest-row group cardinal; the error is its DVR valuation.  `etaJ_le`
sums over kept locations and proves omitted locations contribute zero.
`sum_val_le` expands `log N` by prime factorization and uses the admissible
mean condition, so `etaSum_le_add` gives exactly the cut eta sum plus
`d * log N`.

`linkN_of_gd` bounds that group-cardinality logarithm by the polynomial
parameter theorem and absorbs `x^C` into the exponential budget `b` using
`ev_pow_le_exp`, proved from the little-o relation between `log(x^C)` and
`x^eps`.  The parameter theorem chooses one maximum exponent controlling
local constants, K/N/T sizes, class number and rest-row cardinality.  Thus the
remaining Galois frontier is existence/goodness of the cut and the
residual/type-locus inputs that create its preconditions.

Good-cut existence is now checked as well.  `exists_good` defines `keep i` by
nonemptiness of `Zgood i` and defines the cut set by existence of an
automorphic type vector on which `e0` acts nontrivially.  The good/bad
separation follows from the eigen-action theorem.  A central element is built
as a finite sum of tensor products of local cyclotomic idempotents; on good
eigenspaces it acts by `restRowsFiniteGroupCard`, and on points outside the
cut it acts by zero.  This supplies the exact operator used in `eta_le`.

The `nice` field of the cut is constructive too.  A nonzero `e0` action is
expanded into a good tuple of monic squarefree polynomials; a finite-sum
nonvanishing argument chooses one local label at every place.  The tuple
conditions exclude the two forbidden character roots, and `nc_of_label`
converts that label into the required local `Nc`.  Transport to another point
in the same fibre uses permutation of the automorphic parameters.

Cut preservation is fieldwise.  `Tie0CutOfTie0` proves equivalence of points,
parameters, good loci and residual representations under restriction, then
rebuilds rows, admissibility, localization uniqueness, largeness and the cut
record.  `CompatibilityTiesEigenRestriction` descends the central algebra
action to the quotient module and proves the eigen-span identity there via
the quotient map.  Thus good-cut existence and preservation are no longer an
open Galois field; the next boundary is the original residual/type-locus and
three-prime input used to form `Pre`.

The three-prime residual-irreducibility implication is now open end to end.
Degree/rank identities and good-signature separation force the parameter list
to have one cuspidal summand.  Since the two auxiliary-prime bad sets are
disjoint, at least one prime is usable at every residual characteristic.  The
good-tuple theorem proves irreducibility on the full image and on each
relevant solvable finite quotient; a finite-order prime-to-p root argument
then excludes the two forbidden tame eigenvalues.

`residual_irreducible_of_theorem` compares an arbitrary residual Hecke
representation with the reduction of the constructed integral one.  It
proves the latter kernel open from continuity of matrix entries, extends
Frobenius characteristic-polynomial equality from a dense split-place set by
closedness, and applies the Brauer--Nesbitt irreducibility input.  The same
characteristic-polynomial equality transports the tame non-root condition.
Thus this implication has no missing step; the remaining leaf is the original
construction of the label-degree/tame-eigenvalue hypotheses.

The pointwise covolume inequality is now identified too.  `CovolumeBoundOfX`
is assembled from eight eventual conditions: Gram, recursion, truncation,
bad-set, lambda, size, core and low bounds.  `lcv_le` feeds them into an
explicit good-lattice slope estimate.  The asymptotic absorption is proved
directly: `exp (-x^(eps/7)) * x^A` tends to zero, so one common threshold
makes the full loss term at most one.  The constants combine as
`C1 + C2 + 1`, and monotonicity in the final `C` yields `L3`.

`TopCovolG` constructs those eight inputs from the covering descent, height,
Hilbert--Samuel, Gram and measure chains.  This is a dependency graph rather
than a bundled axiom.  The active covolume frontier is now the direct
implementations of these covering, height and low-bound suppliers.

The first covolume input group is now checked below its assembly files.
Recursion identifies the row degree with the base degree, proves the chosen
finite basis spans the good lattice, compares majorant and Petersson norms,
and invokes the scaled covolume-per-rank slope inequality.  Truncation builds
the group-algebra idempotent projector, proves idempotence and orthogonality,
shows the group-cardinality multiple preserves the integral lattice, and
uses the explicit log-cardinality bound.

The host/size row is numerical rather than declarative.  `eventually_scale`
simultaneously forces all powers, iterated logarithms and exponential budgets;
`hostNum_of_sizes` derives the field degree, discriminant, auxiliary-prime,
parameter and room inequalities.  `sizeAt_of` bounds the main term through
the actual weight sum and proves the quotient condition.  Its key estimate
constructs divided weights, bounds a product of Vandermonde ratios near one,
and obtains `rho*h0 <= 6*f*r^3*T`; the constants `6400`, `100`, and the final
`A+2` are all proved by explicit arithmetic.

The core term is also concrete: a semilinear realization identifies the
type lattice with the span of an integral lattice, the measure comparison
gives a norm distortion `exp(C*unitE)`, and the slope-under-extension theorem
yields `CoreAt (2*C)`.  The low term uses a descent-family inequality for a
half-rank sublattice, then a separate numerical lemma absorbs the error into
`2*(CF+CU)+9`; the zero-denominator case is handled separately.  The final
level uses the low-defect input, while lower levels choose a deep cover and
apply all nine cover properties.  Remaining covolume work is the production
of those deep-cover, measure, flatness, height/share and uniform-lower inputs.

Those cover suppliers have now been expanded through their ThirdPlaceSeries
implementations.  The measure row proves matching upper and lower logarithmic
bounds for the normalized covolume ratio and combines them with the exact
one-measure identity.  The lower bound handles zero factors explicitly and
otherwise uses the Tamagawa product estimate, dimension-product bound and
discriminant budget.  Rationality identifies integral forms with the span of
integral rational forms via the character-times-inverse-unitary algebra-map
lemma.

Deep existence selects a good cover at a sufficiently large split level.
Deep goodness combines shifted good reduction, domain-lattice regularity,
positive negative-weight rank and finite components.  Flat degree is obtained
from the tensor-swap isomorphism.  Cover degree uses compactification
proportionality, top Chern equals volume and birationality of the weight map;
share then applies the nef lower and upper estimates to both components.

The Hilbert--Samuel row is fully numerical at this layer.  It builds the
weight parameter, proves all base/PP/length inequalities, combines twisted
bundle degree, rank and share data, and invokes the explicit component-degree
claim with constant `10000 + 2*Cp`.  The height row similarly composes short
sections, geometric comparison, an integral frame, the Bergman-kernel section
bound and the common error budget; its final constant is
`C4 + C6 + C7 + C0*C7`.

The descent-map supplier constructs a short integral vector and character of
the finite level group, proves both lattice-preservation directions, and
absorbs `|G|^3 * exp(C*z^9)^2` into `exp(2*b)` using `z^12 <= b`.  Ring,
cover-rank, minimal-generator and flatness rows are likewise constructive:
they use the good-cover lattice slope, rank-growth estimate, minimal-level
generators and the split-cover flat estimate (constant `11*CA+83`).

Finally, uniform lower bound is not merely an aggregation record.
`UniformLowerBoundOfSums.core` instantiates the formal mean-height descent
inequality with degree/share/height/Hilbert--Samuel inputs and derives the
exact coefficient `2*(3*C1+C2+4)`.  The remaining covolume boundary is now
inside the imported geometric/Hodge statements used by these suppliers
(short sections, compactification/nef comparisons, deformation and
Hilbert--Samuel component estimates), rather than any family-level wrapper.

The direct `DivisorProofs` supply chain of the theta fitted-function theorem
is now closed as well.  The archimedean, denominator and integrality files
rewrite the fitted square parameters into their exact formulas; the
integrality proof constructs the nonarchimedean defect from the bottom pairs
and proves monotonicity from `CF` to the chosen `C`.  The one-square theorem
builds the standard character and transports every inside/outside datum.
The theta-bound treats both branches, including the zero outside value, while
the multiplicity leaf derives the signed-Harish--Chandra weight spread and
applies the largest-slope test-lattice theorem.

The map and kernel leaves are genuine linear algebra.  Theta evaluation gives
the matrix identity; surjectivity/injectivity makes the normalizing scalar
nonzero; the complex matrix is descended to a rational tuple; and the kernel
proof establishes the exact equality `ker (V.mulVecLin) = U` by function
separation.  The finite-place formula localizes the lattice after choosing a
scalar with controlled valuation, converts the finite support and local
floors into an ideal-smul inclusion, and proves the global defect budget.
The infinite-place identity obtains the quotient metric norm equality from a
coisometry and transports the height map through the quotient matrix.

The remaining numerical leaves also contain their own estimates.  The
lambda-low proof establishes `La <= 3*L`; the weight proof obtains
`maxWt <= 10*b` and `675 <= b`.  Polynomial descent bounds every factor by
`Q = x^(T+9)`, proves the explicit core bound
`13000000000*C^4*Q^16`, and lets the chosen exponent `CH` absorb it.  The
fifth ramified estimate turns page-window/rank bounds into its two design
inequalities, including the `x^377 <= t` room condition, then invokes the
proved tree-leaf parameter arithmetic.  The seventh estimate bounds the sum
of ramified log norms through the norm of a product of pairwise coprime prime
ideals, obtaining `21*f*log b`, and derives both the prime-power modulus and
`LeafCS` conclusions with threshold `C >= 42`.  Thus all sixteen direct theta
dependencies, including the final aggregator
`ZetaDenominatorsFitFunction`, have now been checked in implementation; the
next theta boundary, if pursued, is indirect local-type/geometric input rather
than an unexamined fitted-function field.

The previously open origin of the Galois label-degree/tame hypothesis is now
traced too.  `ImportsBisSide.main` constructs
`LabelDegreeHypotheses` from the rows' `tie0`, `adm2`, `adm5` and `LabTame`
data.  It extracts Galois realizations away from the bad set, Frobenius
density and local characteristic-polynomial laws; strong multiplicity one
turns equality at almost all places into equality of global parameters, which
then proves twist invariance.  The point-parameter lemma combines this with
conjugate self-duality and the explicitly integral half-weight shift.

The final tame sum is not assumed.  At a chosen auxiliary place,
`tameFixed_of_cuspidal` compares the inertia characteristic polynomial with
the full-degree label, reduces its roots through a Teichmueller embedding,
and proves the Frobenius-conjugation power law after killing a unipotent wild
element; openness of the residual kernel is used essentially.  The direct
place theorem proves the required characteristic polynomial and character
value, with exponent `1` or `-1`.  For a conjugate place the proof transports
the valuation and tame generator, kills the product of the residual
representation and reduced character on wild inertia, selects a coprime
power in the finite image, and builds an injective order-preserving power
endomorphism of the algebraic closure of the prime field.  This transports
both the matrix polynomial and cyclotomic character value.

The first-character wild triviality is proved separately from continuity,
the prime-to-auxiliary-prime exponent, and the local twisting-family tame
law.  Consequently `CoreFacts.main` obtains the `g3p` field constructively
and feeds it to the already audited three-prime theorem; the old Galois
frontier is closed at this level.  The remaining lower boundary is now the
imported local-global inertia compatibility, Teichmueller reduction,
wild-unipotent killing and tame-generator finite-image lemmas.

Those local Galois leaves have now been checked in their implementations.
The Teichmueller reduction map is constructed by passing to the integral
closure, choosing a prime over the maximal ideal, embedding its quotient into
an algebraically closed residue field, and restricting to the finite-order
Teichmueller elements; prime-to-residue injectivity is then proved from order
calculations.  Residual-kernel openness is proved entrywise: the preimage of
the open maximal ideal under every continuous matrix coefficient is open.

Wild-unipotent killing is a fixed-field argument.  If a wild element has an
`l^n` power in an open kernel, coprimality with the residue characteristic and
a valuation telescoping sum force the element itself into that kernel.  The
characteristic polynomial `(X-1)^n` supplies exactly this power relation.
For two tame generators, each image lies in the other's cyclic subgroup;
finiteness of the quotient by the open kernel gives finite order, and equality
of the two orders makes the connecting exponent coprime.

The required order-preserving power endomorphism is constructed rather than
postulated.  Compatible exponents modulo `M*j!` are chosen recursively; on a
field element the map raises it to the exponent indexed by its multiplicative
order.  The congruences prove multiplicativity, injectivity, preservation of
order, and agreement with `x |-> x^n` on the `M`-torsion.  Finally, conjugate
inertia compatibility proves a cyclotomic-twisted inverse characteristic-
polynomial identity first on a dense set of Frobenius elements and extends it
by continuity; a parallel density argument proves the character identity.
Thus the new Galois boundary is below `inertia_charpoly_eq` and its local
automorphic/Galois compatibility inputs, not in the reduction or conjugation
machinery.

`inertia_charpoly_eq` is now audited too.  `GalAway` supplies a continuous
comparison Weil--Deligne representation.  After deleting the finite set of
places over the residual prime, the automorphic and Galois characteristic
polynomials agree on a dense Frobenius set; continuity of all matrix
coefficients extends the equality to the requested inertia element.
`wdOf_ine` and the local twist identity then identify the result with the
target `inePol`.  The remaining source boundary is therefore the construction
of the row-level `GalAway` and `FrobDense` inputs, not any subsequent
inertia-polynomial transport.

The pre-leaf theta assembly has now been opened.  `SquareTopStatementsOfInputs`
constructs twelve square-top rows: nonvanishing and upper bounds for Hecke
values, toric and denominator existence, theta height, bottom-pair existence
and nonvanishing, the one-square valuation formula, triple existence and the
matching tower.  `ThetaIntegralRowStatements` similarly joins convergence,
Howe local matching and the Minguez theta-integral formula into the five row
claims used by the fitted-function theorem.  `SumSizeFiniteAwayInfinite`
combines dictionary depth with separate scalar, form, pair, coefficient,
gamma, tensor, count and class estimates to produce the finite, away and
archimedean size rows.

`FieldDataExistenceOfSums` is a threshold-maximizing construction, not a
record projection.  It synchronizes six eventual pointwise claims and a
`GBig` package, builds the Hida setting and recursion data, invokes toric,
denominator, bottom and field-data witnesses, chooses a minimal polynomial,
and constructs the truncated local valuation function appearing in the final
tie.  `SetAtOfSizeAt` proves finiteness of the type tuple and fills every
field of `HidaSetting`; scaling uses the actual little-o bound
`log x <= 2*x^eps`; and the log-derivative row is exactly the family parameter
bound.

The denominator and rationality subchains are explicit.  The class-sum
denominator proof enlarges the bad-prime support to the prime divisors of
`M`, `Q`, the original support and `d`, defines `expo_vp` prime by prime, and
uses the factorization formula for `log` to prove the total explicit
`intBound`.  Local theta-pair valuation bounds then yield coordinate
integrality.  The square-ratio theorem chooses a bottom triangle, uses
definite theta-integral rationality and the Hecke-L ratio formula, and checks
that every numerator and denominator factor lies in the target field before
forming the quotient.

Finally, `SizeAtHolds` derives the entire `SizeRows` record numerically.  It
bounds the cloud length and gap, proves the Hodge-coordinate windows, converts
the family rank windows into `m >= 44`, degree/discriminant/conductor and
auxiliary-prime estimates, and supplies the final gap budget.  Its eventual
threshold is the maximum of `44^4` and `8^(4/eps)`.  Hence these thirteen
theta intermediate implementations contain no statement-only jump; their
remaining boundary is the imported analytic/local-dictionary and CM-theta
theorems they aggregate.

The local-dictionary size factors have now been followed one layer lower.
`DictionaryBoundOfInputs` chooses a minimal coset-indicator expansion depth,
compares it with the gcd of that depth and any candidate level, and uses
minimality to force equality.  Thus the chosen depth divides every candidate
level and its `padicValNat` is genuinely bounded.  The finite row/top files
transport this depth through their rational lattices; the infinite row/top
files combine it with product norms, mean log-area bounds and a finite-
embedding averaging argument.  The form, pair, tensor, class, datum, gamma
and psi files separately account for their losses rather than hiding them in
the final record.  In particular gamma uses a faithful finite subgroup action
on an integral lattice, obtains divisibility by `8^r*(2r)!`, and proves
`log mk <= 30*f*N^2`; the class bound uses a common vertex-class count and
the explicit absorber `144`.

The large finite-coefficient factor is constructive.  It defines a band
filtration and upper-unipotent group, proves the required nilpotence, and
shows that if a prime-to-residue-characteristic power is integral then the
element itself is integral.  Relative indices are consequently residue-field
powers.  The local coefficient becomes a product of inverse volumes; away
from the relevant primes its valuation is zero, while at the remaining
primes the exponent is bounded by `m^3*N*cosExp`.  Summing gives
`2*m^3*N*sig`, which is absorbed into `m*bOne` for `C >= 2`.

The scalar factor derives its finite valuation loss and archimedean norm from
one common product-of-square-roots exponent bound.  Counts of the `AA` and
conjugate-`AA` fractional ideals are controlled by the log discriminant, and
the chosen scalar is explicitly expressed using those square roots.  The
finite-sum denominator theorem then clears a finitely generated lattice by a
finite product of local coefficients, proves finite support of the delta
form and stabilizer, and expands `vCore` through coefficient, gamma, datum,
top/row transition, final-pair and form losses.  Eight budgets sum to
`8*m*B`; eleven eventual factor thresholds are synchronized after evaluating
each at `C/16`.  Hence this finite denominator conclusion is not an assumed
global denominator estimate.  The remaining file in this batch is the
archimedean large-data aggregator.

That archimedean aggregator is now closed as well.  It first constructs a
rational finite representative and proves the delta-form support finite by
injecting it into a finite stabilizer set.  `RatLe` is then developed as an
actual number-field lift with norm bounds stable under products, finite sums
and integer inverses.  Linearity of class sums, `vCore` and `vPair` expands
the large expression into separately bounded rational summands.

The analytic step is substantive.  Every complex embedding of the totally
complex coefficient field has dense range, and the product embedding is
dense in the full complex coordinate space.  Quadratic-form inequalities on
number-field points therefore extend to all complex vectors.  The proof
identifies the Hermitian form with a squared Euclidean norm, derives a dual
Gram inequality, proves positivity, and converts the result into a continuous
operator-norm bound.  Block decomposition relates the abstract pairing to
the matrix Gram form; the sum over test blocks is controlled with
`sq_sum_le_card_mul_sum_sq` and the explicit class/count bounds.

At the final stage, the local pair estimate propagates top and row norms
through `m` transitions, while scalar, tensor, count, class, psi and form
factors supply the remaining terms.  Taking the mean of logarithmic squared
operator norms over all infinite places uses total-complexity to identify the
normalization and the top/row mean bounds to absorb both transition
functions.  The zero map and nonzero map are treated separately so that the
log is only taken after strict positivity is proved.  The resulting estimate
is exactly `InfAt ... (16*C)`, and `infK_of_factors` synchronizes the eleven
factor thresholds at `C/16`.  Thus the complete finite/away/infinite SumSize
aggregation is implemented; its next boundary is the four imported rational
adelic, projection, jet-operator and discrete-Hermitian foundations plus the
individual factor suppliers already identified.

The direct foundations used by this aggregator have also been classified.
`RationalUnitaryConjSplitSupportedFiniteAdelicPoi` constructs the rational
unitary point by coefficientwise adelic inclusion, proves its finite matrix
is the expected coefficient embedding, and proves conjugation preserves the
chosen support.  `OfInfProjInfMulOfFinProjFin` defines `ofFin` as the
`(0,y)` tensor-component group embedding and proves
`projFin (ofFin y) = y` (and the vanishing infinite projection) through the
generic `mapH/extH` component lemmas.  The jet-operator file proves basis
pairings commute with the coefficient embedding, computes the derivative
degree from `StepWeights`, transports `jetMap`, and hence descends the complex
operator-norm inequality to the coefficient-field `CoefOpLe` statement.

The other two direct imports are not semantic leaves of this proof:
`DiscreteSeriesHermitianUnique` is an import/record hub for the automorphic
published-results package, and the rank-zero curve-coordinate file is a
transitive definitions provider.  In particular, the final route does not
silently assume the large `FunPr.Hypotheses` record here.  At the actual final
entry, `OpenLiteratureStatements` has only three fields: two copies of the
same Galois row and local-Langlands `RecTExists`.  `everyCharacter_of_row`
fills them with `galoisLocalGlobalStrong_recParameter`, `recTExists`, and the
same row again.  All the numerous `..._of_literature` projections then point
to repository theorems.  This field-level trace agrees with the independently
recorded kernel result that the exported RH theorem uses only `propext`,
`Classical.choice`, and `Quot.sound`; no literature hypothesis remains as a
custom axiom in the final proof term.

The CM-theta norm package has now been opened at its 22-field constructor.
Eleven fields have been checked through their implementations.  The induced
CM type is obtained from the Galois automorphism equivalence: restriction to
the quadratic field, the trace-as-sum-of-automorphisms identity and the
permutation of embeddings are all proved.  Admissible characters are built
from the explicit Heisenberg cocycle; one-dimensionality and unitary
intertwiners force the triple scalar, and the reverse intertwiner proves its
eighth power is one.

The unitary translation theorem represents every allowed lattice by a
spanning matrix set, proves finite relative quotients by clearing integral
denominators, identifies the theta action with a Hermitian sesquilinear
representation, and applies Haar averaging between self-dual lattices.  The
conjugate-curve theorem uses Dedekind ideal approximation to replace an ideal
by a comaximal representative, controls its absolute norm, reconstructs the
period lattice from its `g2/g3` invariants, and preserves the discriminant
while making the norm coprime to a prescribed integer.

The Galois-data field expands a rational lattice element as a finite sum and
chooses a conjugate star point term by term.  Galois rationality first
restricts to a finite-level nonzero theta average, pads into an orthonormal
frame, changes rational basis and lifts torsion points to a deeper level;
the finite Galois-conjugation identity is then pulled back through the
padding.  A countable-set extension of the coefficient embedding reconciles
the auxiliary conjugation with the original one.

The two-torsion field takes half of an odd ideal norm and proves it cannot lie
in either lattice by integrality and parity.  Split-prime vanishing uses
Hensel lifting of a square root, constructs the split idempotent `(1,0)` in
the completed CM order by density, and evaluates the formal group identities
at that idempotent.  Torsion-translate integrality uses a periodic
parallelogram law to show the normalizing scalar has p-adic norm one before
transporting the integral series.  Normalized jets are assembled from the
proved cube relation, integral-norm/conjugation laws and the one/two-jet
formal identities.

Finally, the vacuum norm theorem transports an orthonormal product theta
through a Galois-conjugate self-dual lattice and evaluates its mean square as
the product of one-dimensional norms.  It constructs an automorphism of the
CM field from the embedding permutation, extends the coefficient field to
contain the algebraic closure, and treats both the fixed and conjugate-fixed
CM alternatives.  No norm formula is assumed at this layer.  Eleven CM-theta
fields, including the final exact-equivariance field, remain to be expanded.

Three more CM-theta fields are now expanded.  `use1` proves algebraicity by
showing every complex automorphism fixing `Qbar` fixes the translated-theta
Taylor coefficient.  It identifies the conjugate lattice from `g2` and `g3`,
uses a Galois-conjugation formula for normalized translates, and proves that
two admissible half-periods differ by the lattice through an explicit parity
argument.  Extending a coefficient-field embedding to a complex
endomorphism then gives the full embedding-conjugation law for every
normalized even-theta coefficient.

The two-adic field starts from the isogeny-fibre theta identities.  It builds
integral and bounded power-series witnesses, controls the model coordinate
`xAt` at torsion points, and first proves integrality of squares.  A proved
sup-norm multiplication estimate for p-adic complex power series then
deduces coefficientwise integrality of the series itself.  The constant or
linear coefficient has norm one, so a hypothetical common strict bound is
excluded.  The final `atTwo` statement also derives integrality of the formal
logarithmic inverse, rather than assuming it.

Complex-conjugation compatibility is measure-theoretic as well as algebraic.
The coordinate involution `vBar` preserves product Haar measure; the
Gaussian density is invariant under lattice translation and transforms
exactly under conjugation.  Integer-valuedness of the CM Hermitian quadratic
form makes both lattices discrete, allowing fundamental-domain averages to
be compared and yielding `normSq_bar`.  Finally `fixK_or` analyzes the two
images of the imaginary-quadratic generator and proves that either the given
embedding or its complex conjugate fixes the CM base field.  These two cases
supply the complete `useBar` record.  At this point seven, not eight,
CM-theta fields remained: the earlier count had included the already audited
`use1` field twice.

The final seven CM-theta fields have now been expanded.  For `alg`, the file
defines a germ class generated by algebraic constants, analytic one-variable
functions with algebraic iterated derivatives, and addition/multiplication.
It proves that every iterated Frechet derivative on the coordinate basis is
algebraic.  Self-duality of the period lattice makes the Hermitian pairing
integral on lattice generators and rational on their saturation; hence all
translation phases are roots of unity.  The resulting `Good` predicate is
closed under rational translations, finite sums, scalar normalization and
the finite averaging operator `Iop`, which supplies every component of
`useAlg`.

For `conj`, `GalRel` explicitly relates vectors in an original lattice to
vectors in its Galois-conjugate lattice, is closed under subtraction, and
transports each twisted translate through Taylor-coefficient conjugation.
The fixed-CM case is built from torsion maps and the Galois formula for the
canonical odd theta function; the conjugate-fixed case is reduced to it by
`rhoBar` and coordinate conjugation `cBar`.  Finite-index representative
sums have normalization constants with equal squares, leaving exactly a
sign `+1` or `-1`.  An algebraic-closure embedding extension then proves the
statement over every coefficient field, rather than only over `Qbar`.

The `odd3` implementation realizes every inert-prime lattice-neighbour step
by an adelic unitary transvection and inducts on the self-dual-lattice distance
`lenQ`.  The theta-triple constant at a step is proved to be the appropriate
power of `-1`; row and column inductions are then combined using the Weil
representation's Heisenberg-intertwining law.  The `eqv` implementation
computes the complementary exact rational action: it factors an arbitrary
rational unitary matrix into two factors with nonvanishing `det (1 - gamma)`,
computes row and column constants, and cancels relative-index signs, Hecke
characters and embedding phases by an explicit scalar identity.  Thus
`oddEq` is exact equivariance, not equivariance modulo an unspecified scalar.

For `odd4`, prime-by-prime divisibility first recovers global lattice
containments and a multiplicative relative-index formula.  A Peirce idempotent
splits an adelic unitary element into split and inert supports.  The split
part is controlled by Hecke characters, the inert part by `odd3`, and a
finite-representative Heisenberg calculation proves that the total vacuum
scalar is their product.  Squaring removes the sign, while a separate local
argument proves that the scalar is a unit under every required p-adic
embedding.

The `rep` field constructs genuine representatives.  It first avoids the
finitely many determinant-zero values in local Artinian quotients using an
infinite norm-one family.  Number-field weak approximation then corrects a
finite-adelic unitary matrix by a rational unitary matrix; integrality of the
integer-adele extension keeps both the correction and its inverse integral.
At the unique height-one place over the selected rational prime, an idempotent
local correction makes the final representative congruent to the identity
to arbitrary order.

Finally, `model` proves first-order rigidity over dual numbers, then a
nonarchimedean rigidity theorem from unit root separations, unit derivatives
and unramified Hensel descent.  Odd-order CM torsion points are transported
to the p-adic curve, shown integral and pairwise distinct modulo the maximal
ideal, forcing the Weierstrass invariants into `Wp`.  It produces an integral
unit-discriminant model and proves that every allowed variable-change scale
has norm one.  Consequently all 22 fields of `inp_all` have now been audited
at their implementation files.  This closes the CM-theta constructor layer;
it does not yet close all theorem suppliers imported by those implementations.

The first supplier descent below `model` is also complete.  `FirstOrderRigid`
does not postulate deformation rigidity: it records leading coefficients,
uses coprimality to turn the linearized isogeny equation into polynomial
divisibilities, and compares degrees until the residual polynomial vanishes;
this successively forces the deformation parameter and all four first-order
terms to zero.  `ExistsRelationGradient` proves the complementary descent
criterion.  If the relation gradients failed to span, a separating linear
functional would construct a forbidden dual-number homomorphism.  The
resulting unit-gradient relations drive a nonarchimedean Newton iteration
with quadratic error, and closedness descends the finite coefficient set to
the unramified subring.

The p-adic torsion inputs are likewise proved.  Multiplicativity of the Gauss
norm forces every coefficient of the isogeny numerator to have norm at most
one.  A local parameter `x/y` is approximately additive on points with large
`x`; applying this through an `N`-fold sum with `|N|=1` rules out a torsion
point with `|x|>1`.  For odd torsion, the doubling formula and a discriminant
unit identity give `|y|=1`; applying the addition formula to a point and to
the negative of a second point then proves distinct x-coordinates differ by
a unit.

The CM division-polynomial supplier starts from the Weierstrass-P
multiplication formula.  Coprimality and a monic-square extraction produce
the denominator square, while the separately proved rank-two lattice-index
formula converts multiplication by an element whose square is `-N` into
relative index `N`.  Its roots are traced back to CM torsion points.  Finally,
torsion transport between embeddings is just injectivity of the induced
Weierstrass point map, so no comparison theorem is assumed at that step.

The inert-neighbour geometry beneath `odd3` is now expanded.  A nonzero
finite quotient of lattices contains a simple submodule; lifting its generator
gives a maximal ideal neighbour and decreases module length by exactly one.
Self-duality supplies finiteness and identifies this module length with
`lenQ`.  The neighbour-vector construction then uses Dedekind ideal
factorization, a trace-one integer and conjugation-stable prime data to find
vectors with a deliberately nonintegral Hermitian pairing.  It solves an
explicit norm-one scalar equation while keeping denominators coprime to the
residue characteristic.

The associated rank-one transvection is the concrete matrix
`1 + lambda * w w*`; its multiplication formula and unitarity are proved
entrywise from the scalar equation.  Denominator estimates show it fixes one
neighbour and moves the other.  A finite-adele idempotent, infinitely divisible
at the selected prime and divisible by every coprime integer away from it,
then glues this local matrix to the identity.  Common denominators and a
Bezout argument prove the glued adelic unitary element moves the required
global lattice and is trivial at every other prime.

The two theta-triple constant calculations have now been checked.  In the
distributive case, the lattice decomposition and `Nice` pairing identities
make every surviving cocycle value equal to one.  The cocycle sum is therefore
a nonnegative real number; together with the already proved eighth-root
condition this forces the triple constant to be exactly one.  In the
neighbour case, both finite lattice quotients are explicitly identified with
coordinate copies of the residue field.  Bilinearity factors the cocycle sum
into coordinate Gauss sums.  Each nontrivial conjugate character sum is a
strictly negative integer, so the positive magnitude and eighth-root
condition leave exactly the sign `(-1)^r`.

The common triple layer has also been expanded.  `mu_form` substitutes the
explicit finite-quotient formula for each averaging operator and uses linear
independence of theta translates to identify the triple scalar times the
positive factor `sqrt(index23)*sqrt(index12)/sqrt(index13)` with a finite
cocycle sum.  `Nice` follows by rewriting the cocycle as an exponential of
the Hermitian imaginary part and applying the already proved integral pairing
on self-dual kernel lattices.  Finite indices, self-averaging and existence of
the triple intertwiner are then derived, not supplied as new assumptions.

The distributivity input is likewise concrete.  A matrix projection between
self-dual lattices splits every vector into `P` and `1-P` components.  Left
and right matrix actions are lifted to the theta coordinate space and shown
to preserve the appropriate `La` lattices.  Applying these decompositions to
the three possible lattice configurations proves the required `Dist`
relations term by term.

Both coordinate realizations of `TriDat` have now been expanded as well.  In
the neighbour/column construction, `IL` is the span of CM-different scalars
times lattice vectors.  A generator of the scaled different modulo the
maximal ideal gives an explicit one-coordinate reduction, while the column
theta points satisfy the exact formula
`Hf(ptH x c', ptH b c) = phiH (sum k, c' k * conj (c k))`.
`theta_lattice_image` turns theta-lattice membership into membership in
`IL`; the neighbour presentation then supplies every quotient coordinate and
kernel clause of `TriDat`.  Self-duality converts the remaining pairing
conditions into ideal integrality, and the generator theorem detects the
zero residue class.

The diagonal/row construction is similarly explicit.  It forms `IC` from
different-ideal multiples of conjugate lattice vectors, proves its pairings
with a self-dual lattice are integral, and builds single-row maps whose
Hermitian pairing is exactly diagonal and vanishes off the diagonal.  A
finite sum of these rows reduces an arbitrary point to the intersection of
the two target theta lattices.  The resulting `triDat_rows` fills the whole
diagonal `TriDat` record, with its kernel properties again discharged by
self-duality and the scaled-different generator rather than by a separate
existence assumption.

The scaled-different generator supplier has now been audited down to
Dedekind ideal arithmetic.  For a nonzero fractional ideal `I` and maximal
ideal `P`, it proves `P*I < I`, chooses `t0` in the difference, and shows
`span(t0) + P*I = I` by multiplying by `I⁻¹` and using maximality of `P`.
The strengthened theorem uses invertibility of `I` once more: if a scalar
preserves `I`, it lies in the base ring; Bezout modulo `P` then proves the
extra residue-detection clause.  `Iid` is separately shown fractional and
nonzero before this general theorem is instantiated, so neither conclusion
is assumed specifically for the CM different.

The theta-lattice image theorem is also constructive throughout.  The map
`pt` is proved additive, compatible with base-field scaling, and injective
when `delta` is nonzero.  Induction over the two additive closures proves
both directions of `La = pt(RL)`.  Every matrix is then decomposed into its
columns, or into its rows; the column criterion follows by testing standard
basis vectors, while the row criterion uses the Hermitian description of a
self-dual lattice.  These are exactly the `IL` and `IC` membership statements
used by the two `TriDat` implementations.

Finally, the matrix projection used for distributivity is not postulated.
The sum `L1 + L3` is finitely presented and flat over the Dedekind domain,
hence projective; a section of `L1 x L3 -> L1 + L3` yields a projection on
the lattice sum.  Because the sum spans the ambient vector space, localization
extends it to an `E`-linear endomorphism.  Converting that map to a matrix
gives the required `P v in L1` and `v-P v in L3` clauses, including their
restrictions to each input lattice.

The immediate Hermitian/Heisenberg foundation has been separated from those
suppliers.  `HESmulRight` proves conjugation involutive, the expected
sesquilinearity of `hE`, the self-dual-lattice membership criterion, and the
bicharacter laws for `bc` by direct finite-sum and exponential calculations.
Its remaining declarations are the exact specifications `Nice`, `Trip`,
`Dist`, and `TriDat`; they introduce proof obligations but no theorem asserting
that those obligations hold.  The induced-CM-type file constructs
`Gal(E/K)` as a concrete subgroup of the ambient Galois group, proves the
correspondence bijective, rewrites the embedding sum as the field trace, and
builds the permutation of CM types from the Galois factorization of an
embedding.  This is the identity used in `pt_smulK`.

The adelic lattice supplier behind `SD` has now been read in full.  It defines
`lat g` as the global intersection obtained by pulling the standard integral
adelic lattice through `g`, and uses integral adelic approximation to prove
finite generation and full span.  The unitary equation identifies this
lattice with its Hermitian dual.  Entrywise integrality of `g'⁻¹g` is proved
equivalent to lattice inclusion; applying the statement in both directions
gives the exact equality/stabilizer criterion.  Rational left multiplication
gives equivariance, while clearing all finitely many denominators by a product
coprime to `p` gives equality up to `p`.  The final
`exists_lattice_of_adelic_point` theorem simply assembles these results,
including the standard lattice at the identity and local agreement at every
prime where the adelic point is trivial.

The Galois embedding subdependency used by the induced-type proof has also
been traced to its source.  `hostEmb` fixes one complex embedding, proves that
composition with Galois automorphisms is injective, and obtains surjectivity
from equality of the automorphism cardinality, field degree, and number of
complex embeddings.  `factEmb` merely composes this bijection with the
`Host.gal` equivalence and applies the previously proved `HostCMType`
criterion.  Thus its short proof is an adapter over the Frobenius-orbit
construction, not an independent embedding theorem.

This trace also exposes the correct global boundary.  `D7` is a large record
containing a `Host` plus row, column, local, Galois, lattice, and analytic
data.  The repository contains staged constructors reducing `Nonempty D7` to
`LocalGap` and then rebuilding modified records, but many published-result
fields in this ledger are still `M`.  Closing the CM-theta branch therefore
does not close the full RH audit or authorize crossing the Schanuel phase
gate.

The `HostCMType` theorem underneath `factEmb` has now been expanded.  For a
primitive `2^(e+2)`-th root `zeta`, conjugation sends `zeta` to its inverse;
the file proves that `Q(zeta+zeta⁻¹)` is the maximal real subfield and has
degree `2^e`, exactly half the cyclotomic degree.  For the quadratic generator
`b` with `b^2=-d`, every complex embedding sends `b` to one of
`+i*sqrt(d)` or `-i*sqrt(d)`.  Conjugation swaps these two classes, so a
cardinality argument shows the selected CM type contains exactly half the
embeddings.  The final equivalence identifies membership in that half with
the sign character of the corresponding Galois element being one, i.e. with
membership in `Psi`.  The remaining provenance boundary here is therefore
the construction of `HostGalois` and `HostGalSpec`, not the CM-type split.

That Galois boundary has now been opened through the complete host-field
argument.  Starting from the three-component Galois model of the ambient
layer, the proof chooses the unique automorphism `tau0` that inverts `zeta`
and fixes the two quadratic generators.  It proves `tau0` has order two and
that `hostE = Q(zeta+zeta⁻¹,a,b)` is exactly its fixed field.  The Galois
correspondence then gives the host-field degree and normality.  Normal
restriction and lifting identify `Aut(hostE/Q)` with the quotient of the
three-component ambient Galois group by `tau0`; injectivity explicitly handles
the two possible cyclotomic representatives `u` and `-u`.  Finally,
`HostGalSpec` derives the two sign coordinates from the equations
`a^2=-q`, `b^2=-d`, and the cyclotomic coordinate from equality of
`zeta^u+zeta^-u`.  The next lower boundary is the ambient-layer theorem
`TowerFieldFoundations.layerGalois`.

The ambient `layerGalois` theorem has now been audited at its actual source
(`CentralOrderTwo/Galois.lean`), rather than at the short aggregation file.
The decisive nonsquare lemma uses ramification index one for primes not
dividing the two-power cyclotomic conductor: a hypothetical square would put
the prime ideal in its own square and force ramification index at least two.
It excludes `a`, `b`, and `a*b` from the cyclotomic subfield.  Galois
correspondence then produces automorphisms realizing all four pairs of signs,
so the layer degree is at least four times the cyclotomic degree.  The explicit
map recording the cyclotomic power and the two signs is injective, while its
target has exactly that lower-bound cardinality; hence it is bijective and the
degree is exact.  Normality comes from exhibiting the layer as the splitting
field of the cyclotomic polynomial times the two quadratics.  `layerExists`
constructs such a layer directly as that splitting field and proves it is
generated by the selected roots.  This subbranch therefore terminates in
standard Mathlib cyclotomic, ramification, splitting-field, and Galois
correspondence results, with no remaining project-local assertion.

The separate row-level `GalAway/FrobDense` boundary has now been traced as
well.  In `ImportsBisSide.main`, `GalAway` is projected from
`SumRepresentations.adm2`: its witness already contains a continuous Galois
representation and the away-place Weil--Deligne/local-Langlands equality.
`FrobDense` is projected from the density clause of `adm5`.  Independently,
`SplitFrobDense.frobDense` proves the strengthened split-prime density from
Chebotarev: a Krull neighbourhood is reduced to a finite Galois subextension,
a degree-one prime is forced to split in the CM field using an integral
element not fixed by conjugation, and the resulting Frobenius element is
translated back into the chosen open set.

The two record clauses are themselves produced rather than postulated at
this layer.  `GalClose.main` constructs `adm2`: rank one comes from the
Galois character attached to an algebraic Hecke character, while rank at
least two uses the polarized cuspidal Galois representation; both branches
carry continuity, semisimplicity, away-place WD compatibility, and the
required Hodge-jump data.  The `adm5` constructor derives the cuspidal and
self-dual isobaric strong-multiplicity-one statements from isobaric rigidity,
then supplies its Frobenius-density clause from split Chebotarev.  The
remaining lower boundary is now precisely the corresponding published
inputs (`RegularAlgebraicPurity`, local Langlands, Galois representation,
algebraic Hecke character, and Chebotarev), several of which remain `M` in
this ledger.

The first published input on that boundary, `ChebotarevDegreeOne`, is not an
opaque literature field in the active package.  Its implementation chooses a
prime `m = 1 mod [L:F]` outside the discriminant so that the `m`-th
cyclotomic polynomial stays irreducible over `L`.  A crossing field is formed
as the intersection of `L(zeta_m)` with the fixed field of a cyclic
automorphism whose restriction contains the prescribed Galois element.  At a
prime whose norm has the selected residue modulo `m`, the Frobenius power on
`m`-th roots of unity forces its restriction to equal the requested element.
Restricting that Frobenius to `F` preserves the prime norm and degree-one
property.

The algebraic helpers are explicit.  Cyclotomic irreducibility follows from
linear disjointness: any intersection with the base field has discriminant
dividing both a power of `m` and `disc(K)`, hence degree one.  The crossing
field argument uses Galois correspondence and equality of powers in the
cyclic unit group.  Almost all inertia groups fix a given finite extension
because one integral basis has only finitely many places where one of its
members moves; that finiteness is proved by clearing denominators and bounding
the roots of a minimal polynomial.  The remaining Chebotarev sub-boundary is
the theorem producing a prime of prime absolute norm in a prescribed
cyclotomic residue class.  Its current proof is analytic: assuming no such
prime makes the inverse-norm sum over that class summable, contradicting a
ray-class L-function Euler product that is entire and nonzero at one.

By contrast, `LocalLanglandsGL`, `RegularAlgebraicPurity`, and
`GaloisRepOfPolarizedCuspidal` are, at their defining files, precise `Prop`
interfaces.  They package respectively the full LLC laws and field
compatibility; purity/cohomologicality of regular algebraic cuspidal
representations; and continuous semisimple polarized Galois representations
with local-global, purity, Hodge--Tate, de Rham, semistable, and crystalline
clauses.  Their definitions alone are not proofs, so they remain `M` until
their package suppliers or explicit literature assumptions are completely
traced.

The prime-in-cyclotomic-class analytic supplier is not a black-box
`RayLNonvanishingAtOne` invocation on the active route.  Its
`not_summable_class` lemma proves divergence of every class by character
orthogonality and logarithmic Euler products.  Non-prime absolute norms give
a summable error: each is a rational-prime power of exponent at least two,
with uniformly bounded fibers.  For every nontrivial character,
`exists_continuous_ne_zero_one` constructs the required Euler product from an
ideal character and a smooth norm/sign character; `exists_prime_norm_char_ne_one`
proves nontriviality at a prime using cyclotomic Frobenius generation.

`idealCharacterL_continuation_ne_zero_one` is an implemented analytic chain.
The ideal-character Dirichlet series is continued using class-group
representatives, compactly supported smooth weights, a rapid smoothed ideal-
sum asymptotic, and Mellin transforms.  Nontriviality makes the continued
`(s-1)L(s)` vanish at one.  A separate internal Landau argument combines the
Euler series for zeta squared, `L`, and its conjugate into nonnegative
coefficients and contradicts harmonic-series divergence if `L(1)=0`.
The smoothed asymptotic descends through `IdealSumPeriodicDilate` to a
Z-lattice Poisson/theta inversion theorem plus Schwartz decay.  These files
remain to be checked lemma by lemma, but the exact analytic architecture and
its current lower boundary are now identified.

The previously pending lemma-level check of this analytic architecture is now
complete.  `IdealSumPeriodicDilate` proves the residue-class/lattice-translate
decomposition and computes the covolume constant.  The smooth homogeneous unit
partition is constructed from a compactly supported bump on the Dirichlet unit
lattice and a normalized locally finite translate sum; torsion is handled by
an explicit quotient summation identity.  The smoothed main-term theorem then
parametrizes principal ideals by generator times unit and splits all ideals by
class-group representatives.

`ExistsEntireMellinSmoothedDirichletSum` proves every analytic exchange used:
weight bounds, uniform convergence, Mellin scaling, sum-integral interchange,
and removal of the `R/t` pole model.  `LandauSummableOfExpDirichletSeriesEntire`
and `HasSumLogZetaSqMul` supply the boundary summability contradiction from
explicit tuple expansions and the `-log(1-z)` Taylor series.  The rapid lattice
error is an explicit Poisson summation argument: isolate the zero dual vector
and bound all nonzero vectors by Schwartz decay.  No `sorry`, `admit`, or local
`axiom` occurs in this audited subchain; its only non-Mathlib analytic input is
the theta/Poisson formalism already accounted for elsewhere in the ledger.

The earlier classification of `LocalLanglandsGL`,
`RegularAlgebraicPurity`, and `GaloisRepOfPolarizedCuspidal` can now be sharpened.
They are broad interfaces, but the active final-package route constructs them
from finer top-level literature fields.  LLC comes from the `LitLoc` fields for
existence, the local converse theorem, depth-zero compatibility, Brauer and
Chevalley inputs, multisegment classification, standard cosocles, geometric
lemma, and Bernstein--Zelevinsky finiteness.  The proof explicitly establishes
existence, uniqueness, reciprocity laws, and transport between coefficient
fields.  These finer fields are themselves declared published `Prop`
assumptions in `LitLoc`, which is the honest terminal boundary.

Regular algebraic purity is the direct conjunction of the `LitAut` assumptions
`ClozelPurity` and `ClozelCohomological`.  Polarized-cuspidal Galois
representations are transported from the `LitAut` assumption
`GaloisRepOfPolarizedPair` using `GelfandKazhdanDual`; Caraiani's dual
local-global theorem is transported the same way.  Thus the bridge layers are
proved, while the named Clozel, Gelfand--Kazhdan, polarized-pair, and Caraiani
statements remain explicitly literature-supplied.

For rank one, `ExistsGaloisCharacterOfAlgebraic` has been read in full.  It
integralizes the infinity type by an absolute-value twist, applies global Artin
reciprocity, proves all away-l WD identities, and derives de Rham/crystalline
jumps above l.  Its terminal published fields are
`AutomorphicFormsFiniteGL`, `GlobalArtinReciprocity`,
`HeckeLAdicCharacterAbove`, and `HeckeLAdicParameterAbove`; their definitions
spell out the exact local and p-adic Hodge conclusions rather than hiding them
behind the rank-one constructor.

The rank-one boundary has since moved down.  `GlobalArtinReciprocity` is an
implemented theorem built from the global Artin map, including its open
quotient, kernel, inertia, Frobenius, and decomposition-group laws.
`HeckeLAdicCharacter` is then constructed by factoring the algebraic idele
character through this quotient.  `HeckeLAdicCharacterAbove` is assembled
from de Rham, crystalline, and potential-semistability results, while
`HeckeLAdicParameterAbove` is reduced to `AlgebraicCharacterWD`.

The potential-semistability supplier is not a one-line published assumption:
it reduces a de Rham representation to the matrix p-adic monodromy theorem.
That theorem is proved by a nested induction on dimension and on the squared
Hodge-weight norm, with explicit frame, Lubin--Tate twist, Sen, reducible, and
elementary-modification steps.  The frame and Sen steps have been read in
detail; the remaining transitive boundary is now the lower theorem suppliers
inside those five steps and the separate Hecke-character de Rham construction.

That transitive boundary has now moved substantially lower.  The reducible
step conjugates to block-triangular form, applies strict dimension induction to
both diagonal blocks, and reconstructs the extension through an implemented
Hyodo cocycle theorem.  Hyodo's theorem uses restriction of scalars plus the
already-audited local Tate-duality/Euler-characteristic dimension comparison;
it is not an additional published assumption.  The Lubin--Tate twist period is
constructed from Ainf/Acris/Bcris Frobenius equations, and the irreducible
elementary modification is built from residue independence, a Frobenius-fixed
lattice basis, and an explicit frame-change representation.

The separate Hecke-character de Rham input is also derived internally in the
active wrapper.  `field_outright` combines a constructed tilt-period leaf with
the proved exact-filtration leaf.  The latter forces the product-period weight
to equal one by Sen--Tate character finiteness and infinitude of the
cyclotomic inertia image.  The former is assembled from finite residue-field
Frobenius, Teichmuller approximation, Lubin--Tate iteration, and Galois
compatibility.  Therefore `HeckeLAdicCharacterDeRham` is no longer a terminal
published field in the active final-package dependency classification.

The two previously lower `FrameEx`/`SenStep` boundaries are now classified as
implemented too.  `FrameEx` uses an adapted filtration basis, theta reduction
on the filtration-zero subring, and determinant/adjugate algebra to construct
the framed unit matrix.  `SenStep` proves finite inertia from congruence
filtrations and a no-subgroup-tower theorem; that theorem is reduced to finite
ramification-group bounds and an Ax-type estimate.  It then kills inertia over
a finite extension and constructs the unramified crystalline period.  No new
top-level literature `Prop` field appears in either route.

`AlgebraicCharacterWD` has now been traced through its active implementation:
global Artin reciprocity, Hecke-character de Rhamness, and potential
semistability construct the local rank-one WD model; period-data independence
and local Artin compatibility identify it with the algebraic local character.
The crystalline clause is then derived from de Rhamness, potential
semistability, this WD identity, and unramifiedness.  This closes the active
suppliers for `heckeLAdicParameterAbove`, `heckeLAdicCharacterAbove`, and
`deRhamPotSemistable`, which are therefore promoted to `A` above.

### Bhatt--Scholze seed branch update

The closed-disc seed branch has now been opened substantially further.  The
three analytic inputs used to pass from crystalline periods to a disc seed are
implemented: filtration divisibility is proved by Acris density together with
closedness of multiplication by an Eisenstein power; the image of Fontaine's
`t` is shown associated to the Teichmuller-minus-one period by convergence of
the logarithm partial sums (including the separate `l = 2` bound); and the
bounded map `Acris -> DA` is extended from the divided-power subring through
the `l`-adic completion of the disc unit ball.  Their active proofs contain no
`sorry`, `admit`, or local `axiom`.

`NonemptyDiscPeriodAinfBasisDataOfIsPer` and every one of its immediate
implementation suppliers have also been read in full.  The construction takes
bounded period columns, extracts a nonzero determinant, builds a saturated
integral Witt lattice over an internally proved DVR/PID, proves the period
module closed by an explicit continuous projector, recovers a free Ainf basis
by residue-ring descent and `l`-adic approximation, and finally constructs the
Frobenius matrix after clearing only controlled `l`- and period-powers.  Its
Galois, Frobenius, rational-column, and unit-determinant clauses are proved by
disc-map uniqueness, linear-disjointness, adjugate identities, and saturation;
they are not projections of the desired height statement.

This closes the immediate seed-to-height layer, but not yet the whole
transitive branch.  The current lower frontier is the implementation supply
behind closed-disc coefficient expansions/division by Eisenstein, Ainf/closed-
disc linear disjointness, the bounded phi-equation solver, and the saturation
unit criterion, together with the separate stratified-phi-module/F-crystal
branch.  Therefore `bhattScholzeCrystallineLattices` remains `M`.

The other immediate half, from stratified phi-modules to framed prismatic
F-crystals and back, has now also been read in full.  Values on arbitrary
prisms are obtained by finite-projective descent from a cover receiving the
Breuil--Kisin prism; transition maps descend through the cover equalizer; the
Frobenius map is constructed in coordinates and shown to become a semilinear
base change after localization.  Conversely, a basis of an F-crystal at the
Breuil--Kisin prism yields transition matrices satisfying the stratification
cocycle, and the etale realization is verified coordinate by coordinate for
both Frobenius and Galois action.  Morphisms are descended in the same way and
their Frobenius compatibility is proved by clearing regular Eisenstein powers.

The deepest immediate suppliers in this half are constructive as well.  The
Breuil--Kisin prism coproduct is built from a delta envelope ring and its
universal property, with regularity, completeness, and bounded torsion proved
for the resulting prism.  The linearized Frobenius theorem supplies explicit
uniform power bounds on kernel and cokernel using matrix adjugates and
finite-projective descent.  No proof placeholder was found in this layer.
The field is nevertheless kept at `M` until the newly exposed lower envelope,
cover-descent, coefficient-expansion, and saturation suppliers are checked
transitively.

### Bhatt--Scholze transitive supplier update (2026-11-23 continuation)

- Fully audited the finite-projective descent, stratified-coordinate, hom-defect, prismatic-envelope,
  completion/localization, triangular-basis, and Ainf point-divisibility layers exposed below the previous
  seed audit.
- The implementation chain is substantive: it constructs its delta/completion maps, idempotent lifts,
  descent equalizers, coefficient limits, valuation points, Witt lifts, and Galois sections rather than
  replacing them by local axioms.
- Static placeholder scan on the newly inventoried files found no `sorry`, `admit`, or local `axiom`.
- The eight suppliers exposed by that pass and all further descendants from them have now been read.
  Thus the descent/envelope/Ainf-divisibility subbranch is transitively closed.  Field status nevertheless
  remains **M**, not A, because the independent earlier seed frontier (closed-disc coefficients and
  Eisenstein division, Ainf--disc linear disjointness, bounded phi equations, and saturation/unit control)
  has not yet received the same recursive closure check.

### Bhatt--Scholze seed frontier recursive update (2026-11-23 continuation)

- The independent seed frontier named above has now received the recursive closure check.  All direct
  implementations for closed-disc coefficients, Ainf--disc linear disjointness, bounded phi equations,
  coefficient-ideal principalization, and saturation/unit control were read, together with every newly
  exposed local `InertiaEigenvalues` implementation supplier.
- The proof supply includes explicit topological-basis construction, Gauss-norm multiplicativity,
  completed Weierstrass division, Eisenstein cancellation across radii, contraction solving of the phi
  equation, and Frobenius/Galois descent of kernel vectors.  The recursion terminates in already audited
  Witt-completeness and Ainf-divisibility files.
- No proof placeholder or local axiom was found.  The seed-to-height and descent/envelope subbranches are
  therefore both locally transitively closed.
- Field status remains **M** pending a global reconciliation pass over every independent dependency of the
  published Bhatt--Scholze package.  The reason is no longer an unaudited seed frontier; it is the need to
  verify that the union of audited subbranches exhausts the field's full import/constructor surface.

### Bhatt--Scholze global reconciliation (2026-11-23 continuation)

The pending global pass is complete.  Expanding `...Statement` interfaces to their implementations,
the four active integral-theorem suppliers reach a union of exactly 374 local implementation files.
Their membership pattern is `1` model-change-only, `182` existence-only, `90` shared by existence and
full faithfulness, `71` shared by existence/full faithfulness/uniqueness, `26` full-faithfulness-only,
and `4` uniqueness-only.  The shared sets coincide with the previously closed Breuil--Kisin,
seed-to-height, prism-cover, and descent/envelope branches; the seven direct existence trees coincide
with the seven audited constructor stages.  The 30 files unique to full faithfulness or uniqueness
were re-read individually and contain substantive matrix-integrality, envelope-vanishing, descent,
and injectivity proofs, with no placeholder or local axiom.

Consequently `bhattScholzeCrystallineLattices` is now **A**, not `M`.  This promotion applies only to
this field; the other `M` fields in the RH final-package ledger remain active audit work.

### `heckeLEntireAndNonzeroAtOne` direct update (2026-11-23 continuation)

The active final-package wrapper has been followed to
`HeckeLEntireAndNonzeroAtOne_holds`, and its complete body plus every direct implementation supplier
has been read.  The theorem constructs the ideal character and analytic continuation internally,
then proves nonvanishing by Landau-type nonnegative Dirichlet-series contradictions in both the
non-norm-power and shifted-zeta norm-power cases.  No proof placeholder was found at this level.

Status remains **M** pending recursive reconciliation of the newly exposed smoothed-sum/Mellin,
Landau/log-Euler, ideal-character extension, and dense-Frobenius descendants.  This is the next active
RH field frontier; it is not a transition to the Schanuel project.

### `heckeLEntireAndNonzeroAtOne` semantic-closure reconciliation (2026-11-23 continuation)

The recursive implementation-import closure contains 47 project files, but its import graph is a strict
over-approximation of the theorem's mathematical dependency graph.  Every active proof descendant has now
been read: the smoothed ideal-class asymptotic and Poisson error, Mellin continuation, Landau theorem,
logarithmic Euler expansions, multiplicative ideal-character construction, finite conductor and local-unit
triviality, weak approximation, and dense-Frobenius propagation.  The previously audited degree-one
Chebotarev files were reconciled at the declaration/body level rather than counted only by filename.

The large foundational imports were then checked by incoming symbol references.  The active part of
`UnitaryHeckeCharacterIdele` is the norm-character adapter: finite and infinite idele norms, continuity,
the product formula on principal ideles, local-uniformiser norm evaluation, and `normPow`.  These bodies
have all been read.  From `IsRationalUnitaryDeterminantMapRationalUnitaryTo`, only `unitIdl`, `finPartI`,
and their coordinate identities are active, and those bodies have been checked.  From
`EntireEqOfHalfPlane`, the active surface is just `eulerFactor` and `IsHeckeL`.  The 842-line local-idele
quotient file is used only through `ord_vw_eventually_zero`, whose proof and immediate use in the product
rule were checked.

`NonemptyRayDataOfNeZero` is not a semantic dependency of this field.  It enters because
`CountableIdealSummableAbsNormRpow` imports a file that also contains the independent ray-class L-series
development; the active theorem calls only `summable_norm_absNorm_cpow`, which lies in the pre-RayData
part of that file.  Likewise, the CM-extension and unrelated Euler-product sections of
`UnitaryHeckeCharacterIdele` are broad-import noise for this field.  Static scanning of all 47 files found
no `sorry`, `admit`, or local `axiom`.

The active semantic descendant graph is therefore closed at the repository boundary, and
`heckeLEntireAndNonzeroAtOne` is promoted from **M** to **A**.  This promotion is field-local and does not
authorize entry into the Schanuel phase.

### `heckeLPartialContinuation` reconciliation (2026-11-23 continuation)

This field is now closed.  Its character part does not introduce a second continuation construction:
it takes the audited entire Hecke L-function, removes a finite set of local factors by multiplying by
their Euler polynomials, and proves the resulting function differentiable and nonzero on
`1 <= re(s)`.  The boundary-line argument twists by `normChar K s.im`, identifies the point with the
value at one of the twisted entire L-function, and invokes the already audited nonvanishing theorem.

The newly active local-factor foundation in `NormEulerPolySubOneLe` was read in full.  It defines Euler
polynomials as finite products, proves nonvanishing from the strict norm bound, obtains absolute Euler
product convergence from the ideal-norm summability theorem, and proves holomorphy by locally uniform
convergence.  For a unitary `HChar`, every Satake multiset has cardinality at most one and norm at most
one, giving convergence for `re(s) > 1`; deleting finitely many factors therefore preserves both
differentiability and nonvanishing.

The zeta part uses the audited entire continuation of `(s - 1) * dedekindZeta K s`.  Its value at one is
identified, by two one-sided limits, with `dedekindZeta_residue K`, hence is nonzero.  Off the real point
on `re(s) = 1`, it uses the previously checked shifted-zeta Landau contradiction.  The broad imports of
the ray-class infinitude and noninjective-equal-norm files in the zeta wrapper are not referenced by this
theorem.  No `sorry`, `admit`, or local `axiom` occurs in the active files.

Therefore `heckeLPartialContinuation` is promoted from **M** to **A**.  The promotion reuses the already
closed Hecke-entire descendants but separately audits every newly active finite-factor and zeta lemma.

### `logDerOne` reconciliation (2026-11-23 continuation)

The actual final-package route was checked through
`GlobalTheory.CompanionTheory.An.logDerOne_holds`, not inferred from the separate same-conclusion proof in
`LogDerOneHolds`.  Both implementations were read, and the CompanionTheory theorem is the one used for
this status.

Its main supplier, `logDeriv_LFunction_strip`, is fully implemented.  A local complex-analysis lemma
factors all zeros in a smaller disc with their analytic orders, bounds their total multiplicity by a
Jensen-type argument, and controls the logarithmic derivative of the remaining zero-free factor via an
exact primitive, Borel--Caratheodory, and Cauchy's derivative estimate.  Affine rescaling then applies
this unit-disc result to a disc centered at `2 + i*im(s)`.

The necessary Dirichlet-L bounds are also internal.  The lower bound at the disc center follows from the
absolutely convergent Mobius inverse series.  For the upper bound on the left side of the strip, three
explicit Abel summations replace the periodic character sequence by third finite differences; their
uniformly summable majorant gives analytic continuation and polynomial growth.  The final proof sets
`s = 1`, separates the desired critical-strip zero window from the larger disc, proves
`|1 - rho| >= 1` for every omitted zero, and absorbs the omitted terms into the total zero-count bound.

The `zerosIn`, `zmult`, and `zsum` interfaces are transparent set/order/finsum definitions.  Active-file
scans found no `sorry`, `admit`, or local `axiom`.  Consequently `logDerOne` is promoted from **M** to
**A**.

### `linnik` direct and first-layer audit (2026-11-23 continuation)

The final adapter reaches `UpperTheory.Lit.linnik`; it does not project an open-literature assumption.
The complete 156-line top-level proof and `PrimesInProgressionsRelativeError` assembly have been read.
Given a relative prime-counting estimate with a possible exceptional real zero, it chooses `X = M^A`
with `A` large enough that both exponential error terms are strictly smaller than the corrected main
term.  The exceptional character value at the target residue class is proved to be `+1` or `-1`; in
either case positivity of the corresponding logarithmic-integral main term forces a prime in the class.
Moduli one and two are handled separately.

The first-layer relative-error theorem combines three genuine suppliers: uniqueness and repulsion of an
exceptional Dirichlet zero, a relative explicit-formula estimate for `psi(x;M,b)`, and an Abel-summation
pass from Chebyshev weights to prime counts.  The 155-line exceptional-zero assembly has also been read:
it merges principal, complex, and real zero-free regions with the Deuring--Heilbronn/zero-gap inputs,
proves simplicity of the exceptional zero, and converts the gap to a uniform lower bound of order
`1/(M^2 log M)`.

Status remains **M**.  The active frontier is `SumRpowZerosLe`, `Repulsion`, the Dirichlet explicit
formula, and the 426-line `psi` plus 390-line `psi`-to-`pi` estimates.  No Schanuel work has begun.

### `linnik` exceptional-zero descendants (2026-11-23 continuation)

This subbranch is now audited to its active analytic foundations.  Near-one real-zero uniqueness and
simplicity are proved by a logarithmic-derivative comparison at
`sigma = 1 + epsilon/log(2q)`.  The complex zero-free region separately treats paired conjugate zeros
for real characters at small height and applies the de la Vallee Poussin `3-4-1` combination at larger
height or for nonreal characters.  The primitive/imprimitive transfer explicitly removes finitely many
Euler factors, which are nonzero in the relevant half-plane.

Both local zero-sum estimates instantiate the already audited analytic zero-factorization theorem.
Dirichlet-L growth comes from Mellin transformation of bounded periodic character sums; zeta growth
comes from the fractional-part integral representation.  The principal-character logarithmic
derivative is zeta plus finitely many bad Euler factors, whose total cost is at most `log q`.  The
principal zero-free region uses this local zeta expansion and `3-4-1` for large imaginary part, and
uniform nonvanishing of `(s-1) zeta(s)` on a compact thickening for bounded imaginary part.

The remaining real-zero gap input is also internal: a positive Lambert-series/square-index argument,
combined with Abel control of character partial sums and a limit to `s = 1`, proves
`1/(36q) <= |L(1,chi)|`; a finite Dirichlet-series approximation and Cauchy's estimate bound the
derivative near one.  Their mean-value comparison gives the stated quantitative gap.  The namespace
`Statement` files are transparent theorem adapters, not assumptions.  This exceptional-zero descendant
subbranch is therefore **A**; `linnik` itself remains **M** until the explicit-formula/psi and
psi-to-prime-count branches close.

### `linnik` psi-relative and zero-density progress (2026-11-23 continuation)

The full `ChebyshevPsiProgressionRelativeError` implementation has been read.  It uses character
orthogonality, removes the possible exceptional zero exactly, controls ordinary zeros by a weighted
zero-density sum, and uses repulsion for the exceptional case.  Its choice
`T = exp(8 log M + sqrt(log u))` produces precisely the two exponential relative-error scales in the
published statement.  The exceptional corrected main term is given a proved quantitative lower bound.

`SumRpowZerosLe` is also audited at its assembly and total-count layers.  It decomposes zeros into
`1 - re(rho)` layers, applies one-modulus log-free density near one, and absorbs the remaining total
count using the lower bound on `u`.  Total count comes from the higher-log-derivative nearby-zero formula,
whose proof explicitly subtracts finitely many poles, extends across removable singularities, and uses
Cauchy's estimate; it is not a counting assumption.

The 412-line log-free-density assembly and its small-disc count have been read.  Its mathematical spine
is zero detection by a large derivative, conversion to a large prime-polynomial mean, and an aggregate
character mean-value upper bound.  The detector's Turan power-sum theorem was followed through its full
proof: a Chebyshev-polynomial interval-product estimate and a circle-integral exterior interpolation
construction provide the power-sum lower bound.  `ExistsBoundRight` is imported but unused on this
active path.  Status remains **M** while the large-derivative mean theorem, prime character mean-value
and Brun--Titchmarsh descendants, explicit-formula descendants, repulsion descendants, and psi-to-pi
branch remain open.

### `linnik` zero-density mean-value closure (2026-11-23 continuation)

The large-derivative-to-prime-mean path is now **A**.  Its implementation uses the explicit smoothing
weight `u^k exp(-u)/k!`, proves its two tail estimates, proves summability of the nonprime prime-power
von Mangoldt tail, and applies an in-source Abel formula plus a weighted Cauchy--Schwarz inequality to
obtain the required prime-polynomial L2 lower bound.

The aggregate character mean-value path is likewise **A**.  Gallagher's lemma is proved through
Plancherel and short-interval Fourier kernels.  Character orthogonality reduces the problem to primes in
short congruence windows.  Brun--Titchmarsh is derived from an arithmetic large sieve; that sieve is
proved by finite Fourier orthogonality, CRT induction over squarefree moduli, Farey spacing, and a fully
implemented additive large sieve.  The additive sieve's analytic estimate comes from exponential
orthogonality on a unit interval plus derivative control on disjoint short intervals.  No open theorem
projection occurs in this chain.  `linnik` remains **M** because repulsion, the explicit formula, the
remaining density reconciliation, and psi-to-prime-count still require closure.

### `linnik` zero-repulsion closure (2026-11-23 continuation)

The full zero-repulsion path is now **A**.  Four higher logarithmic derivatives are combined so that
their Dirichlet coefficients are nonnegative.  The possible exceptional pole/zero is removed with
explicit estimates in all character-coincidence and multiplicity cases.  The resulting inverse zero
distances are handled by a proved power-sum lemma: finite-geometric-sum norm positivity gives weighted
Fejer positivity, and a maximal-modulus normalization with `J = ceil(64 L)` gives the required
logarithmic repulsion.  No repulsion statement is left as an assumption.  `linnik` remains **M** pending
the explicit-formula descendants, remaining reconciliation, and psi-to-prime-count closure.

### `linnik` explicit-formula closure (2026-11-23 continuation)

The complete active explicit-formula branch is now **A**.  The truncated Perron kernel is proved by
rectangular contour identities for `exp(Ls)/s`, with separate near and far estimates.  Its application
to the von Mangoldt series justifies termwise interval integration by dominated convergence, divides
the summation into terms near and far from `u`, and bounds the resulting zeta and harmonic sums.  No
Perron or interchange assertion is projected as an assumption.

The contour shift is likewise internal.  A finite-zero rectangular residue theorem is constructed by
subtracting each local Laurent principal part; double-pole terms have zero boundary integral and the
simple-pole integral is evaluated as `2*pi*I` using explicit logarithm branches.  The L-function
integrand is expanded at `1`, at `0`, and at every critical-strip zero.  The left-half-plane zero
classification follows from the functional equation and zeros of the inverse Gamma factor, including
a proof that every relevant trivial zero has analytic order one.

The horizontal edges are controlled by a proved good-height lemma: finite local zero sets and a
pigeonhole separation argument choose `T'` in `[T,T+1]`, after which the local logarithmic-derivative
formula gives the required `log^2(NT)` bound.  The `s=0` regular part is obtained by analytic-order
factorization and a limit from the positive real axis.  The left vertical edge uses the same local
zero formula plus the elementary integral of `1/(|t|+1/2)`.

Finally, open and closed zero boxes are reconciled by a finite avoidance choice.  Functional-equation
symmetry is proved with an explicit analytic nonzero factor, so both zerohood and multiplicity are
preserved.  Unit-height zero counts and a harmonic window decomposition bound the reciprocal zero sum.
Passing from an arbitrary character to its primitive character changes only non-coprime prime powers;
their von Mangoldt weight is bounded directly by `Nat.log 2 N * log q`.  Thus the explicit-formula
descendants used by the psi-relative theorem contain no remaining open projection.  `linnik` remains
**M** only pending the final psi-to-prime-count branch and end-to-end reconciliation.

### `linnik` final closure (2026-11-23 continuation)

The remaining 390-line psi-to-prime-count implementation has now been read completely.  It proves the
logarithmic-integral derivative identities, an exact Abel/partial-summation formula, and the conversion
from prime-power von Mangoldt weight to prime weight using the internal `psi - theta` estimate.  On the
interval `[s^8,s^16]` it transfers the relative Chebyshev estimate through the integral identity and
uses a quantitative lower bound for the exceptional-zero-corrected main term to absorb the lower
endpoint.  The final exponent rescaling is explicit and covers both the ordinary and exceptional cases.

End-to-end reconciliation confirms that the psi-relative theorem has exactly four substantive inputs:
the now-audited exceptional-zero package, zero repulsion, right-half explicit formula, and weighted zero
sum.  The weighted zero sum is closed by the audited one-modulus log-free density theorem plus the
audited nearby-zero total count; its layering and geometric-series summation are implemented in source.
`PrimesInProgressionsRelativeError` only aligns these results and the exceptional character sign with
the psi-to-prime conversion.  The previously audited top Linnik argument then selects a sufficiently
large power and forces a prime in the desired residue class.  Accordingly `published_results_first.linnik`
is promoted from **M** to **A**.  This closes only that field; the many other final-package fields still
marked **M** remain before any Schanuel work.

### Rapid-decay duplicate-field reconciliation (2026-11-23 continuation)

`published_results_first.cuspRapidDecay` and `published_results_eigen.cuspRapidDecay` both invoke the
identical wrapper and ultimately the identical theorem `GlobalTheory.RapidDecay.cuspRapidDecay`; the
already audited descendant chain therefore applies without qualification to both record fields.
Moreover, `published_results_first.cuspDecayBound` is exactly
`GlobalTheory.CuspGeo.cuspDecayBound`, proved in the already audited
`CuspidalModerateGrowthRapidDecay.lean` before that bound is fed to the rapid-decay conversion.  These
two first-package fields are consequently promoted to **A**.  No status is inferred for the separately
implemented `cuspBounded` or `cuspDecaySobolev` fields.

### `complexMultiplicationJSt` Frobenius-isogeny progress (2026-11-23 continuation)

The CM reduction/isogeny side is now **A**.  `FrobeniusAtPrimesIsogeny.lean` derives the norm-`p`
isogeny from the ideal-lattice description of homomorphism constants and excludes the extraneous
degree alternatives using the dual isogeny and inverse-prime-ideal arithmetic.  The Frobenius isogeny
is constructed from coordinatewise `p`-th powers, its function-field range is the `p`-power subfield,
and an inseparable isogeny is factored through it by a generic-point/`RespectsAdd` construction.

The resulting degree-one factor is proved to be a variable change rather than assumed to be an
isomorphism.  The proof uses the `F[X] + F[X]Y` function-field basis, exact pole orders at infinity,
point-valuation pullback, and coefficient comparison in the Weierstrass equation; base change to an
algebraic closure then descends equality of `j`.  The active valuation and ramification suppliers were
read completely, including the divisor proof of `degree = ramIdx * card(ker)` and the proof that
translation carries the infinity valuation to the corresponding finite-point valuation.

`complexMultiplicationJSt` itself remains **M**: its class-field-theoretic and Chebotarev descendants
are still the active frontier.  This update does not change the first-package field count.

### `complexMultiplicationJSt` final closure (2026-11-23 continuation)

The class-field-theoretic frontier is now closed and reconciled with the earlier global class-field
audit.  Modulus one is identified explicitly with the ordinary class group; the corresponding ray
class field is proved everywhere unramified and maximal among finite abelian everywhere-unramified
extensions.  Its Artin equivalence sends a prime ideal class to the arithmetic Frobenius at a prime
above it.

The required degree-one Frobenius primes come from the implemented Chebotarev theorem.  The abelian
case is proved by finite-character orthogonality on an open finite idelic quotient and bounded prime
sums for nontrivial finite-order Hecke characters.  The general case passes to the fixed field of the
cyclic subgroup generated by a chosen element, computes the Deuring-set fibre using the centralizer,
and then decomposes conjugacy-stable sets by conjugacy classes.  Higher residue-degree primes have
Dirichlet density zero because their absolute norms contain the square of the underlying rational
prime, so intersecting with degree-one primes and deleting finitely many bad primes preserves density.

The idelic reciprocity surjectivity used here reduces a hypothetical proper image to a cyclic fixed
field and applies the first inequality.  That inequality, its `S`-unit/`S`-idele Herbrand quotient,
finite and infinite local Herbrand computations, and local norm inputs coincide declaration-for-
declaration with the already audited class-field branch and were rechecked at their CM call sites.

Together with the audited algebraicity/descent and Frobenius-isogeny branches, this closes the proof
that the Hilbert class field is generated by a CM `j`-invariant and that Artin acts through the ideal
class action.  `published_results_first.complexMultiplicationJSt` is therefore promoted from **M** to
**A**.  No Schanuel work begins here.

### `cuspBounded` reconciliation (2026-11-23 continuation)

The field wrapper is exactly
`cuspBounded_of_cuspRapidDecay (cuspRapidDecay_of_bound cuspDecayBound)`.  Both inputs and the complete
rapid-decay descendant chain were already audited.  The remaining conversion theorem has now been read:
it identifies every iterated right derivative with a word derivative, applies rapid decay to that word
derivative, and takes the built-in boundedness consequence.  It introduces no new analytic supplier.
Thus `published_results_first.cuspBounded` is **A**, reducing the remaining first-package `M` fields to
44.

### `cuspDecaySobolev` reconciliation (2026-11-23 continuation)

This field uses the already-A `cuspDecayBound`, but its conversion was audited separately.  Every Lie
matrix is expanded in the standard matrix basis, so an iterated right derivative is a finite linear
combination of `glDer` words.  Induction on the Lie word bounds each term by the defining finite
`growthSob` supremum.  Taking the maximum word length in the finite decay set and summing the finitely
many coefficient constants gives exactly the required Sobolev decay inequality.  The supporting
non-top lemma for right-derivative growth was read in full and uses the same basis expansion and word-
length induction.  Hence `published_results_first.cuspDecaySobolev` is **A**, leaving 43 first-package
fields at **M**.

### `cuspidalMirabolic` active frontier (2026-11-23 continuation)

The restriction-to-mirabolic half is now audited through its active descendants.  The Whittaker
dimension calculation uses explicit pattern subgroups, exchange of additive coordinates, finite
Fourier decomposition, cyclic permutation conjugacy, and diagonal conjugacy to obtain and solve the
dimension recurrence.  The induced representation is handled by explicit coset restriction/extension;
Mackey's obstruction is proved by rank-one unipotent perturbations; equal dimension plus irreducibility
turns the constructed intertwiner into an isomorphism.

The complete Gelfand--Graev multiplicity-one proof has also been checked.  It constructs Bruhat
representatives by upper-unipotent row/column elimination, proves admissible monomial representatives
are fixed by the reversal-transpose Gelfand involution, and constructs a character-changing stabilizer
for every non-admissible representative.  Twisted-idempotent algebra then yields the one-dimensional
generic eigenspace bound.  Dual annihilator arguments and this bound prove uniqueness of Whittaker
functionals.

`cuspidalExists_holds` is a real construction, not an assumption: compatible primitive roots,
Witt-vector Teichmuller embedding, finite-field irreducible polynomials, regular Frobenius root sums,
and transport to the standard finite-dimensional carrier are all implemented.  However, its internal
Mobius-inversion and parabolic-induction suppliers are not yet fully audited.  Therefore the enclosing
`published_results_first.cuspidalMirabolic` field remains **M**, and the first-package count remains 43.

The next character-theoretic layer is now checked as well.  Invariant-subspace Mobius inversion,
subspace/quotient characteristic-polynomial blocks, nilradical averaging, invariant-complement fibre
counts, and parabolic induction over stable-subspace orbits are implemented directly.  Root power sums
become virtual characters through exterior powers and Newton identities in characteristic zero, then
through monomial-basis Brauer lifting and central-by-prime induction in positive characteristic.
Primitivity reduces the inner product to a finite torus sum, where roots-of-unity orthogonality is
proved by a geometric series.  The residual lower-level Brauer-generation and mass-recursion imports
remain to be audited before this field can move from **M** to **A**.

The named residual character-theory mechanisms are now audited.  Central-by-prime Brauer generation
uses commuting prime and prime-to-prime parts, Sylow subgroups in centralizers, Fourier orthogonality,
and a fixed-point count modulo the prime.  Monomial bases follow by induction: an irreducible is either
one-dimensional or induced from a proper subgroup, while reducibles split using Maschke complements.
The endomorphism-mass recurrence is obtained by decomposing an endomorphism along an invariant subspace
and quotient, with the off-diagonal block contributing the expected field-cardinality power.

Two remaining wrappers have also been discharged.  A commuting family over an algebraically closed
field has a common eigenvector by minimal nonzero invariant subspace plus eigenspace stability.  The
induced-character formula is realized by an explicit coset-cocycle representation and a block-
permutation trace computation.  The central-idempotent supplier reduces to Schur scalarity and
character orthogonality; its finite-order trace-conjugation lemma explicitly constructs an averaged
positive-definite Hermitian form.  No assumption or placeholder occurs at these points.  A generated
transitive-import inventory is now being reconciled before changing the field's **M** status or the
count of 43.

### `cuspidalMirabolic` reconciliation (2026-11-23 continuation)

The remaining `cuspidalExists_holds` path is now closed.  Compatible primitive roots are constructed
along factorial-degree finite-field towers and descended to every degree; the Teichmuller embedding is
constructed through Witt vectors; and a monic irreducible polynomial of each positive degree comes
from a primitive element of the corresponding finite-field extension.  The resulting regular
Frobenius root-sum label is proved to be a genuine norm-one irreducible character and its proper
unipotent-radical sums vanish.

Every active local supplier in that character calculation has been checked: invariant-subspace Mobius
inversion, primary decomposition and nilradical conjugacy, stable-subspace fibre counts, endomorphism-
mass recursion, Newton identities, Brauer lifting and central-by-prime induction, monomial bases,
finite-torus orthogonality, irreducible-character expansion, and explicit induced representations on
cosets.  The standard unipotent radical is identified bijectively with its nilradical by `N -> 1 + N`,
using `N^2 = 0`; vanishing of its character sum kills the invariant space and proves cuspidality.

The outer transport is also explicit.  Matrix representations are moved to the standard function
carrier by a linear equivalence; irreducibility is transported through stable submodules; and the
two-block criterion for finite-GL cuspidality is proved by refining an arbitrary nonconstant monotone
block decomposition at its first jump.  The already-audited mirabolic restriction and Gelfand--Graev
multiplicity-one half supplies the other conjunct.  A final scan of the active proof directories found
no `sorry`, `admit`, or local `axiom`.  Therefore
`published_results_first.cuspidalMirabolic` is promoted from **M** to **A**, leaving 42 first-package
fields at **M**.  No Schanuel work begins here.

### `weylBranching` active frontier (2026-11-23 continuation)

The top branching proof is constructive: it assembles nonzero maps from every interlacing lower-rank
Weyl module, proves their direct sum injective from irreducibility and pairwise Hom-vanishing, and uses
an explicit injection of semistandard-tableau indices for the reverse dimension inequality.  Hom into
and out of a finite direct sum is identified by concrete projection/inclusion maps, so the multiplicity
calculation genuinely reduces to Schur orthogonality for the summands.

The lower inputs checked so far include unitary-group polynomial density, highest-weight generation,
automatic extension of unitary intertwiners to GL, diagonal separation of unequal weights, and the
tableau-index injection.  The explicit branch map chooses a tableau lift and applies commuting Capelli
operators; a weight-filter annihilator proves independence of the chosen lift, while the standard
highest-weight lift is the explicit minor product `xiB` with eigenvalue `cCap`.  The 2645-line branch-map
file is still under section-by-section audit, specifically its recursive bideterminant lift,
weight-separation polynomial, and standard-monomial spanning inputs.  Therefore `weylBranching` remains
**M**, and the first-package unresolved count remains 42.

### `weylBranching` closure (2026-11-23 continuation)

The residual branch-map dependencies are now reconciled.  The standard-monomial spanning theorem is a
well-founded induction on the column-lex leading monomial: semistandard peeling constructs a
bideterminant with the same leading exponent and coefficient `1`, and subtraction strictly lowers the
lead.  Its tableau existence, two-column interlacing, peel decomposition, degree control, coefficient,
support, and initial-minor lemmas were all checked down to finite sums and monomial coefficients.  In
particular, the initial minor's unique leading term is proved directly from the determinant expansion
by taking the first index at which a nonidentity permutation moves.

The Capelli part is likewise internal.  Matrix-unit derivations satisfy the required Lie bracket by
checking variables.  Alternation under adjacent transpositions and a telescoping commutator identity
prove centrality of the Capelli determinant; on a highest-weight vector every nonidentity permutation
term vanishes, leaving the stated product eigenvalue.  Last-row weight components are separated by an
explicit integer functional, and finite products of shifted Capelli operators annihilate every
unwanted component.  This makes the recursively chosen lift independent of choices.

The lift filtration is preserved under sums, scalars, products, and embedded row actions by explicit
support calculations.  The two elementary minor lifts are the direct embedded minor and a Laplace
expansion with one last-row variable; in the latter, exactly one term has the top last-row weight and
all others are strictly lower.  The resulting highest lift is `xiB`.  Its nonvanishing follows from
the audited initial-minor leading term, while the Capelli constant is a nonzero product: a zero factor
would contradict the interlacing interval after deleting `sg i`.  The determinant-power shift and
column-extension maps are verified variable by variable and preserve the required row action.

Together with the previously audited irreducibility, Hom-vanishing, tableau-index injection, direct-
sum equivalence, and Hom-dimension computation, this closes the complete active proof path for
`published_results_first.weylBranching`.  It is therefore **A**, leaving 41 first-package fields at
**M**.  No Lean compilation was run in this reconciliation pass, and no Schanuel work has begun.


### `bernsteinUnitaryProductIrreducible` lower-primitives progress (2026-11-23 continuation)

After closing `weylBranching`, the next first-package field was reopened at the residual frontier left
by the earlier eight-module audit.  The actual supplier is `BernAll.lean`: it branches on the residue
characteristic to construct `ThmT`, feeds this through the trace-distribution `ThmA/ThmB` conversion,
then combines unitary derivative positivity, highest-derivative products, and the derivative Leibniz
filtration to obtain Bernstein product irreducibility.

The averaging-lattice primitive is now checked.  A lattice is a compact open additive subgroup
containing a prescribed vector; such lattices are nonempty and directed by subgroup supremum.
Consequently every fixed vector belongs eventually in the at-top lattice filter.  The atom form is not
postulated: its diagonal values form a decreasing bounded nonnegative net, its limit is the infimum,
and polarization constructs the sesquilinear limit.  Cofinality under linear changes of variables
proves the required GL covariance.

The derivative finite-length input is also explicit.  Twisted Jacquet functors preserve a short exact
sequence by a quotient-kernel calculation.  Well-founded induction on subrepresentations and
superrepresentations reduces finite length to irreducible subquotients.  Each irreducible Levi module
is transported to a two-factor tensor product; Whittaker multiplicity at most one embeds the resulting
twisted Jacquet module into one irreducible factor.  At the outer call, ordinary Jacquet finite length
comes from the separate Bernstein-Zelevinsky finiteness theorem, after which equivalence transports the
result to the derivative.

On the trace-distribution side, the immediate localization has been read.  Compact support and local
constancy make a test function invariant under all sufficiently small left/right matrix
multiplications.  An explicit rank-one matrix `sw(w)` realizes every nearby nonzero last row, reducing
nearby conjugation to mirabolic invariance.  A clopen determinant cutoff, chosen around the compact
determinant image and away from zero, extends a GL test function to matrix space and transports
conjugation invariance back exactly.  The transpose action and Haar scaling are verified by direct
matrix and change-of-variables identities.

This closes the named cofinal-lattice primitive and the direct GL localization layer, but not yet the
positive-characteristic finite-dimensional descent, nilpotent-fibre core, or every imported supplier
of Bernstein-Zelevinsky finite length.  Therefore
`published_results_first.bernsteinUnitaryProductIrreducible` remains **M**, and the first-package
unresolved count remains 41.  No Schanuel work has begun.

#### Positive-characteristic orbit/Fourier layer (2026-11-23 continuation)

The positive-characteristic branch has now been reconciled through finite-dimensional descent,
central-fibre localization, quasi-orbit annihilation, and the Fourier/Bezout nilpotent core.  General
dimension embeds into a Frobenius-twisted `p^c`-dimensional space, and closed characteristic-polynomial
pieces pull back with all required invariance and good-piece properties.  The square-sum complexity
decreases fibrewise under primitive-idempotent splitting; equality forces centrality modulo
nilpotents, so the recursive descent is well founded for a concrete reason.

The trace form is assembled from residue-field endomorphism traces over the maximal ideals of the
reduced Artinian centre.  Central idempotents and rank-one maps prove nondegeneracy, while ordinary
trace proves cyclicity and nilpotent vanishing.  Finite frame types give finitely many nilpotent
matrix-vector orbit representatives and explicit diagonal cocharacters.  Compact-open orbit pieces
and relative-index counting prove the one-step modulus relation; an induction removing open orbits
then builds the annihilating polynomial.  The exponent bound comes from a squared determinant
identity and a strict centralizer-codimension inequality.

The partial Fourier transform is defined by Haar integration and has proved support, equivariance,
reflection-square, scaling, and central-translation laws.  Compact-open lattice averages lift by
clopen coset indicators, finite coset decompositions give their exact indices, and scaling produces
the `|t|^(-finrank Z)` shift needed for Bezout separation.  The zero-complexity base case splits by a
primitive central idempotent and uses a norm-contracting scalar plus a compact-open fundamental
region to invoke the orbit-vanishing core.

This closes the architecture but not every imported supplier: the frame construction, determinant
modulus sublemmas, partial-Fourier coordinate package, coset-lift package, and separate Bernstein-
Zelevinsky finiteness theorem remain to be audited directly.  Hence
`bernsteinUnitaryProductIrreducible` remains **M**, with 41 unresolved first-package fields.  No Lean
compilation was run, memory remained near 61 MB working set / 52 MB private, and Schanuel work has not
begun.

#### Harish--Chandra internal closure complete

All 17 local `AnalyticIntertwiners` files are now individually audited.  Beyond the previously
recorded descent and form-uniqueness arguments, the closure proves integral compact weights by
simultaneous finite-dimensional spectral decomposition plus `2*pi` periodicity, extends the real
Casimir scalar from K-finite vectors to the smooth domain using Sobolev density and symmetry,
upgrades finite-dimensional Lie intertwiners to compact-group intertwiners through exponential
series, and constructs the complete GK module by decomposing every complex matrix direction into
two real Lie directions.  The final graph-closure argument extends algebraic intertwiners to
unitary equivalences and uses central parity to reconcile determinant twists.

The top 20-line assembly is consequently transparent, but its external suppliers are not yet all
closed: unitary-group admissibility/Harish--Chandra multiplicity, four Casimir-scalar branches, and
the Sobolev density construction remain active.  `HarishChandraModules` and
`discreteSeriesCoverExists` therefore stay `M`; counts remain 35 and 40.  No Lean compilation was
run, and no Schanuel work has begun.

#### External Casimir and rigidity direct layer

The direct `CasScalar` branches are complete: explicit calculus on smooth convolution vectors;
Casimir additivity, linearity, symmetry, and conjugation invariance via a trace-dual Lie basis;
and the unbounded symmetric Schur argument obtained by shifting to `T+i`, extending a bounded
inverse from dense range, and applying bounded Schur.  The direct-sum rigidity operations,
finite-dimensional compact exponential bridge, and vector-valued Taylor remainder are also fully
read.  Their joint placeholder scan with the local analytic-intertwiner directory is clean.

Their deeper shared imports are not all reconciled.  Active large suppliers include `BridgeCPX`,
the Sobolev approximation construction, unitary-group admissibility, and
`LowestKTypeMultiplicity` (2,858 lines).  Consequently `HarishChandraModules` and
`discreteSeriesCoverExists` remain `M`, with counts 35 and 40.  No Lean compilation was run, and no
Schanuel work has begun.

#### `LocalBesselAndTopKernel` specification boundary

This file is now fully read and placeholder-free.  Its local/global/Siegel--Weil/Bessel/family
layers are proposition contracts; only three small implication/conjunction assembly theorems are
proved locally.  It therefore clarifies the supplier graph but does not independently discharge
the named density, nonvanishing, formal-degree, multiplicity-one, or arithmetic-kernel inputs.

The import-only branch still has three large files open.  Fields remain `M`, counts remain 35/40,
no Lean compilation was run, and no Schanuel work has begun.

#### Regularized phase pairing and differential-word adjointness

`RegularisedPairingViaPhase` is fully read and placeholder-free.  It supplies actual phase
regularization, Hilbert--Schmidt domination, Lie-exponential `CkOn` calculus, Haar integration by
parts, and the iterated differential-word adjointness formula.  The key reusable mechanism is to
derive formal adjoints from measure invariance one generator at a time, then lift the identity to
finite differential operators by integrability-controlled finite summation.

Two files remain in the import-only branch.  Fields remain `M`, counts remain 35/40, no Lean
compilation was run, and no Schanuel work has begun.

#### Theorem-B constant propagation

`TheoremBConstants` is fully read and placeholder-free.  It proves the finite-expansion,
Hilbert--Schmidt, block-end, local-weight, discriminant, rescaling, and exponent-absorption lemmas
that propagate open analytic inputs to explicit numeric bounds.  Its final input and constant
structures keep unproved mathematics separate from verified bookkeeping.

`BridgeCSB` is the only remaining file in this import-only branch.  Fields remain `M`, counts
remain 35/40, no Lean compilation was run, and no Schanuel work has begun.

#### `LowestKTypeMultiplicity` main file

All 2,858 lines of `LowestKTypeMultiplicity.lean` are now individually audited and its placeholder
scan is clean.  The proof builds iterated Lie smoothness, Bessel continuity and measurability;
reduces flag stabilizers to a compact middle block; controls the unipotent exponential and
big-cell quotient kernel; constructs bounded integral Harish--Chandra shifts by `l1` induction;
and combines quotient invariance with compact Schur averaging to make the weighted Bessel form
scalar on the lowest K type.  Compact conjugation transports the complete discrete-series/K-type
certificate, while the explicit flag filtration proves left-S invariance.

Its eight direct imports have not yet all been reconciled, so this is not yet a transitive closure.
The active boundary is `BesselShellMomentBounds`, `BridgeCSchur`, `PlaceDegreeData`, `FinalBF`,
`FinalDS`, `CompactHaarRightInvariantInst`, `RealPlaceAnalysis.FinalF`, and
`AlgebraicIdentityHigherDegree`.  The Harish--Chandra fields remain `M`, counts stay 35 and 40, no
Lean compilation was run, and no Schanuel work has begun.

#### FinalThetaLiftAMFKIndep transitive closure

A renewed import audit closes the enclosing theta-lift supplier end to end.  `Ipindep` and the
statement-only Satake/Hermitian/Fock interfaces terminate at Mathlib; `IsomAct` was already read;
and `FinalNeighbourConstruct`, formerly the sole open proof aggregator, is now transitively closed.
No unexamined project-local proof dependency remains below `FinalThetaLiftAMFKIndep`.

This records supplier closure only.  It does not independently change any final package field, so
fields remain `M`, counts remain 35/40, no Lean compilation was run, and no Schanuel work has begun.

#### HostCorollaries transitive closure

The full 76-file project-local closure below `HostCorollaries` is now source-accounted for and
placeholder-free.  This includes the previously closed Frobenius/tame-inertia modules and the newly
read multi-quadratic CM/Galois, discriminant, residue-class density, Frobenius-density, and auxiliary
orbit/interface descendants.  The dependency boundary is Mathlib.

This is a supplier-level closure under `RankBoundMonotoneInDimension`; it does not close the other
large RankBound aggregators or independently promote a final package field.  Fields remain `M`,
counts remain 35/40, no Lean compilation was run, and no Schanuel work has begun.

#### Positive-characteristic direct-supplier audit (2026-11-23 continuation)

The previously open frame, modulus, Fourier-coordinate, lattice-coset, and principal finite-descent
suppliers have now been checked directly.  Nilpotent orbit frames arise from the Artinian central
idempotent decomposition and residue-field Jordan chains.  A minimal-sum argument for the chosen
vector's chain positions forces the negative-weight vanishing condition; equal frame counts then
produce the required centralizing conjugation and diagonal cocharacter.

The modulus calculation splits determinants across kernel and quotient, uses the cyclic nondegenerate
trace pairing to prove a determinant-square identity, and separates Laurent weights over the infinite
local field.  Congruence subgroup indices are matched explicitly with matrix-lattice indices.  The
Fourier coordinates come from an invertible trace Gram matrix, while conjugation preserves that Gram
form and therefore has Haar modulus one.  Compact-open lattice averages are lifted by clopen
indicators, and finite quotient representatives prove the exact coset-index formula pointwise.

The positive-characteristic section data are assembled from the Frobenius-twisted finite-dimensional
field and an Artinian quotient with orthogonal primitive idempotents.  Piece closedness follows from
local rank constancy for idempotents; conjugation invariance and reduced commutativity are explicit.
The transfer proof uses Frobenius reciprocity plus concrete fibre homeomorphisms to carry support
vanishing between a piece and its centralizer fibre.

The active directories contain no `sorry`, `admit`, or local `axiom`.  Orbit-closure suppliers,
Frobenius-section subconstruction, lower base-orbit openness, and the separate Bernstein-Zelevinsky
finiteness theorem remain open, so `bernsteinUnitaryProductIrreducible` stays **M** with 41 unresolved
first-package fields.  No Lean build was run and Schanuel work has not begun.
### BZ/Jacquet finite-length supplier audit (positive-characteristic `DerFin`)

- `GenericUnitaryGL/ComplementarySeries/DerFin.lean` uses the Jacquet finite-length component of `GlobalTheory.CompanionTheory.Published.bernsteinZelevinskyFiniteness`; the published theorem itself is only a tuple wrapper, but its Jacquet component resolves to `GlobalTheory.T.jacquet_module_finite_length` and then to the constructive `JacquetBridge.jacquetFiniteLength`.
- `JacquetBridge.jacquetFiniteLength` reindexes an arbitrary finite block labelling to an ordered `Fin`, identifies the corresponding unipotent radicals and Levi quotients, removes the normalizing twist (finite length is twist-invariant), and obtains its `jacU` quotient by an explicit surjective coinvariant map from GroundTheory's normalized Jacquet representation.
- GroundTheory proves finite length first for an irreducible representation: embed it into parabolic induction from an irreducible cuspidal datum, use exactness/injectivity of the Jacquet map, and invoke the geometric-lemma filtration. It then extends the result to every finite-length representation along a composition series and exact Jacquet maps.
- The geometric lemma is implemented as a finite Bruhat-cell filtration. Double cosets are enumerated in closure-compatible order; functions supported on the first cells define invariant filtration terms; the graded Jacquet map is surjective via compact-open bump functions near permutation matrices; its kernel is identified by finite averaging over compact-open pieces of the cell unipotent group.
- For cuspidal inducing data, each graded piece is either irreducible (matching block partitions, proved by evaluation at one plus an explicit conjugacy equivalence) or subsingleton (a proper internal Jacquet module vanishes). Thus every filtration quotient has finite length.
- Normalization is not assumed: modular characters of the Levi intersections and cell stabilizers are computed in explicit matrix coordinates, reduced to diagonal uniformizer powers and a finite exponent-product identity. No `sorry`, `admit`, or local `axiom` was found in the inspected finite-length/geometric-lemma supplier files.
- Inside `DerFin`, the ordinary Jacquet finite-length result is followed by an independent exactness induction: the irreducible two-block case identifies the right Whittaker quotient as zero or one-dimensional and embeds the derivative into the left irreducible factor; a double well-founded induction on subrepresentations then propagates finite length across exact sequences.
### Residual positive-characteristic interfaces: fibre transfer and unimodularity

- `OneFormsMapOfFunctorMorphismSmul.lean` explicitly equips the one-form space `Ys` with the continuous conjugation action, constructs the two quotient-orbit maps `p1` and `p2`, proves their equivariance, and gives concrete homeomorphisms from their identity fibres to the first piece and the closed second-fibre set. The reconstruction maps are polynomial expressions `re` in primary components and the residual variable; inverse and equivariance identities are proved componentwise.
- `IndexSym.lean` uses the nondegenerate cyclic trace form to identify left multiplication with the dual of right multiplication, hence equates their determinants. Conjugation on the centralizer then has determinant one. Determinant transfer from the field vector space to the integral lattice converts this equality into equality of finite cokernel cardinalities, exactly the required relative lattice indices.
- `RelIndexLatConj.lean` supplies the scale/conjugation identities for those relative indices. `UnimodOfIndexSym.lean` chooses nested compact-open congruence subgroups with symmetric indices, while `ModularCharacterFunEqOne.lean` proves the subgroup-measure formula by a finite disjoint coset decomposition and cancels the compact open's finite nonzero Haar measure. This yields modular character one, so the stabilizer is unimodular.

### `bernsteinUnitaryProductIrreducible` closure (2026-11-23 continuation)

The previously open lower suppliers are now reconciled. The characteristic-zero `ThmT` branch was
already audited through moment-fibre localization, semisimple adjunction with strict centralizer-
dimension drop, nilpotent-orbit frames, partial Fourier transform, modulus bounds, and the final
Bezout annihilation. The positive-characteristic branch is now also closed through its Artinian/
Frobenius section, closed-orbit transfer, trace-form unimodularity, lattice/coset Fourier package,
frame normal form, quasi-orbit modulus polynomial, and nilpotent Bezout endgame.

The independent Bernstein--Zelevinsky finite-length input used by `DerFin` has been followed through
the project implementation: maximal nonzero Jacquet refinement produces a cuspidal quotient,
Frobenius reciprocity embeds an irreducible representation into cuspidal parabolic induction, and the
finite Bruhat-cell geometric-lemma filtration proves Jacquet finite length; exactness and a
composition series give the general case. The remaining fibre-homeomorphism and relative-index-to-
Haar-modular-character interfaces are explicit constructions, not assumptions.

`BernOf.lean` introduces no further mathematical supplier: it combines the audited derivative-top
and strict-positivity packages with the derivative Leibniz filtration, finite-length derivatives,
central eigenspaces, and the already-audited product endgame. A final scan of the active CompactOrbits,
FrobeniusReciprocity, TwistedPieces, TraceDistributionsGL, HermitianForms, CentralProducts,
ComplementarySeries, and GroundTheory AutomorphicForms directories found no `sorry`, `admit`, or
local `axiom`. Therefore `bernsteinUnitaryProductIrreducible` is **A** in both published packages,
leaving 40 unresolved `published_results_first` fields (and 44 unresolved
`published_results_eigen` fields). No Lean compilation was run in this reconciliation pass, and no
Schanuel work has begun.
### `zelevinskyPolynomialRing` active frontier

The adapter does not use a new literature projection. It combines the internal
`segmentRepresentation`, the already-audited Bernstein--Zelevinsky finite-length package, and
`grothendieckRingPolynomial_of_seg`. The latter first chooses one irreducible class for every segment
and identifies irreducibles with multisets of segments through Langlands cosocles and the order-free
socle classification.

The polynomial-ring step is constructive. Products of the chosen segment classes define a matrix
from segment multisets to irreducible classes. Its diagonal coefficient is one. A nonzero off-diagonal
coefficient has the same cuspidal support and strictly larger square-length, so a bounded unitriangular
recursion constructs the inverse matrix. This yields a bijection from the multivariable polynomial
group to the Grothendieck group.

For an arbitrary supplied segment class, the comparison with the chosen class is again triangular.
Jacquet-multiplicity functionals and an inclusion--exclusion sum over cuts of a segment isolate the
coefficient of that segment with sign `(-1)^(len-1)`; every remaining variable has strictly smaller
length. The project proves that any polynomial substitution of this form is an automorphism by
recursively solving for each variable. Composing the two bijections gives the required ring
equivalence and sends every segment variable to its representation class.

The remaining field boundary is below the internal `SegmentRepresentation` construction and the
Langlands `mid/refine/swap`, socle, shuffle-Jacquet, and segment-exhaustion suppliers used to prove the
unitriangular coefficient statements. The field therefore remains `M`, so the first-package count
stays 40. No Schanuel work has begun.
### `SegmentRepresentation` supplier progress

The segment representation is the unique irreducible socle of the induction of consecutive real
twists of a cuspidal representation. Jacquet multiplicity one implies uniqueness: every irreducible
atom contributes at least one copy of the target Jacquet tensor, while the whole induced module has
only one copy.

The geometric-lemma cells are controlled explicitly. Cuspidality kills every size-matrix cell having
an entry strictly between zero and the block size. Hence all entries are `0` or `d`, and the row and
column sums force a permutation matrix. For every adjacent pair, a two-factor witness submodule and
monotonicity of Jacquet multiplicities force the corresponding positions of that permutation to be
in increasing order. All adjacent inequalities make the permutation the identity, proving the
standard Jacquet tensor occurs with multiplicity one.

The required two-factor reducibility is proved by a complementary-series contradiction. If every
positive symmetric twist product were irreducible, compact-open fixed vectors give a finite
exponential family of representations. Normalized invariant Hermitian forms have Gram matrices in a
compact unit sphere; subsequential limits, irreducibility, and connectedness of the nonnegative real
axis propagate positive definiteness from parameter zero to every positive parameter. A separate
compact-open averaging operator bounds the modulus of a central eigenvalue. At a parameter equal to
the block dimension, that bound contradicts the explicit negative power of an element with norm less
than one. Thus a positive reducibility point exists; cuspidal-pair irreducibility away from adjacent
twists forces it to be `1/2`, yielding reducibility of `rho x rho*nu`.

If the reverse Jacquet tensor of the chosen two-factor socle were also nonzero, the two Jacquet
multiplicities would make its injection into the induced representation surjective. The entire
two-factor induction would then be irreducible, contradicting the preceding reducibility theorem.
This closes the main segment-construction mechanism; lower Langlands classification and shuffle
suppliers used by the Grothendieck-ring triangularity remain under audit. The field stays `M`, with
40 unresolved first-package fields.

### `zelevinskyPolynomialRing`: Langlands exhaustion and unlinked-product progress

The Langlands peeling chain is now audited through its main implementation.  Canonical ordering,
permutation equivalence, and Jacquet multiplicity one give the reverse product its unique socle;
smooth contragredient duality and finite-length coatom arguments turn this into the standard unique
cosocle.  Inverse transpose and Gelfand--Kazhdan duality transport the order-free cosocle statement
back to the reverse-order socle statement used by `PeelGood`.

The supplied `midP'`, `refineP'`, and `swapP'` are the actual implementations passed to
`grothendieckRingPolynomial_of_seg`.  The middle-factor theorem uses minimality in the finite-length
subrepresentation lattice plus exactness of tensor products and normalized parabolic induction;
the other two operations insert the resulting embedding or an unlinked-factor equivalence into a
triple product.  The exhaustion recursion then peels a minimal cuspidal twist, constructs one segment,
and decreases the rank strictly.

For unlinked segment products, a nongeneric irreducible subquotient would give two `NuPair` Jacquet
decompositions separated by one `nu`-shift.  Shuffle colourings of their cuspidal words force an
impossible strictly ascending cycle among segment tops.  Hence every nonzero subobject and quotient
is generic; Whittaker heredity and multiplicity one then force the whole finite-length product to be
irreducible.

The field remains `M`, and the unresolved first-package count remains 40, because the active
`NuPairOfAdmissibility` descendants (highest mirabolic derivative, derivative pairing, and two-block
Whittaker subquotient constructions) are not yet fully reconciled.  Placeholder scanning of the
audited Grothendieck/Langlands/block-decomposition directories was clean.  No Lean compilation was
run, and no Schanuel work has begun.

The first `NuPairOfAdmissibility` layer has since been audited.  Minimal nonzero derivative order,
the zero-order Whittaker-kernel identity, mirabolic restriction, and the iterated `Phi-minus`
comparison are all explicit.  The one-step comparison factors the unipotent group into last-column
and Levi pieces and identifies a two-stage twisted quotient with the single total quotient.

The derivative pairing is propagated through `Phi-minus` by an eventual-value conductor integral
and through `Psi-minus` by a finite Fourier argument that turns vanishing of the nontrivial character
quotient into actual unipotent invariance.  At the two-block level, monotone Whittaker images and an
explicit surjective cover map compare subquotients before and after taking the Whittaker quotient;
minimal visible layers plus Levi tensor decomposition extract the desired irreducible factor.

The remaining boundary is now the conductor-bound/depth/shift/extension supply used to construct and
prove nondegeneracy of that eventual-value pairing, together with the two-block intertwiner-span
theorem.  The field and unresolved count therefore remain unchanged.

### `NuPairOfAdmissibility` active chain closure

The conductor frontier is now closed at the exact adapter boundary used by the derivative pairing.
The implementation proves tail-value bilinearity, unipotent and Levi covariance, conductor
stabilization, and nondegeneracy by small-shear fixedness, finite shear orbits, Fourier orthogonality,
box preservation, and an explicit nonzero twisted box average.  The four public statement wrappers
used by `InvariantPairingMirabolicSmooth` delegate directly to these implementations.

The remaining algebraic adapters are also reconciled.  Pure tensors prove that the ranges of the
two-block Whittaker intertwiners span the target.  Iterated `Phi-minus` quotient maps identify the
derivative with a Jacquet--Whittaker quotient and calculate its full kernel.  A concrete factorization
of the derivative unipotent group proves the Whittaker-kernel pullback formula.  Transpose-inverse
maps a standard parabolic radical to the reverse-block radical, so equality of quotient kernels and
the modulus-character calculation produce the reverse-block Jacquet equivalence.

Consequently the active `NuPairOfAdmissibility` chain used by unlinked-product irreducibility is now
fully reconciled, with no `sorry`, `admit`, or local `axiom` found in the active files.  The field is
not yet promoted and the unresolved first-package count remains 40 pending a fresh enumeration of
all other direct suppliers of `grothendieckRingPolynomial_of_seg` and
`zelevinskyPolynomialRing`.  No Lean compilation was run, and no Schanuel work has begun.

### `zelevinskyPolynomialRing` promoted to `A`

A fresh dependency enumeration closes the remaining Grothendieck-ring boundary.  The multiplication
on irreducible classes is extended to finite-length representations by induction over the
subrepresentation lattice.  Tensoring preserves the relevant short exact sequences over the field,
normalized parabolic induction preserves their injective, surjective, and exact maps, and
Jordan--Holder additivity therefore proves compatibility with parabolic product.  Commutativity is
proved by transpose-inverse, smooth contragredient duality, Gelfand--Kazhdan, and two opposite
Jordan--Holder multiplicity inequalities.

The two basis changes are fully constructive.  Langlands multisegments give a unitriangular matrix
whose diagonal entries are one and whose off-diagonal entries strictly increase square length inside
a fixed cuspidal support; bounded reverse recursion proves bijectivity.  For an arbitrary supplied
segment class, finite-length Jacquet additivity defines coefficient functionals.  The standard
segment Jacquet tensor occurs exactly once, tensor-factor contraction determines each irreducible
factor, and an explicit cut-set involution cancels every nonstandard term in the alternating sum.
The remaining terms involve only shorter segments, so recursive polynomial substitution is an
automorphism.

The final adapters are concrete as well.  The unique segment subrepresentation is transported across
arbitrary block placements by parabolic-induction/Jacquet equivalences, and Bernstein--Zelevinsky
finite length supplies the two-block product condition required by the published result.  The active
Grothendieck, Langlands, block-decomposition, and adapter files contain no `sorry`, `admit`, or local
`axiom`.  Therefore `published_results_first.zelevinskyPolynomialRing` is promoted from `M` to `A`,
leaving 39 unresolved first-package fields (and 44 unresolved eigen-package fields).  No Lean
compilation was run, and no Schanuel work has begun.

#### `ExpansionFromLemmaB` at 55/61: flag definitions, Cayley Haar transport, and conjugation

The three newly closed files separate cleanly into a definition-only flag/minor layer and two
actual suppliers.  The suppliers transport Haar measure through the Cayley embedding up to a
finite nonzero scalar, and transport representation multiplication, isometry, smoothness, Lie
membership, and derived words through group conjugation.  The advertised `PositionElement` itself
remains an interface in its file.

The enclosing aggregation is not yet closed.  Fields remain `M`, counts remain 35/40, no Lean
compilation was run, and no Schanuel work has begun.

#### `ExpansionFromLemmaB` root and opposite-Weyl supplier

The root file supplies genuine Schur/Hilbert--Schmidt and quotient-measure identities but leaves
its named final smoothness, nonvanishing, and Lemma-B statements as `Prop` definitions.  The
opposite-Weyl supplier proves closedness, compactness, and Haar existence by identifying the
stabilizer with a closed lower-rank indefinite unitary model and deriving coordinate boundedness
from a fixed negative vector.

These results still belong to an import-only branch of `HcMultDSOfAll`; four large files remain.
No field is promoted: fields remain `M`, counts remain 35/40, no Lean compilation was run, and no
Schanuel work has begun.

#### Compact Haar transitive closure

`CompactHaarRightInvariantInst` is now transitively reconciled.  Its closure proves the closed,
topology-inducing pseudo-unitary embedding and local compactness; identifies and proves compactness
of the maximal compact subgroup; establishes the `K/P` Cartan decomposition and bracket rules; and
then proves normalized Haar right/inverse invariance and compact integration by parts.  The ten-file
continuation has no placeholder matches and bottoms out in Mathlib.  Other `FinalF` suppliers remain
open, so the Harish--Chandra fields stay `M`, counts stay 35 and 40, no Lean compilation was run,
and no Schanuel work has begun.

#### `ExpansionFromLemmaB` at 50/61: explicit block-minor and nilpotent-flow proof

`BlockMinorAbsoluteOfExplicit` is fully read and placeholder-free.  It proves, rather than merely
specifies, the adjugate dual-vector transformation law, orthogonal decomposition, unipotent
invariance, Levi equivariance, and norm identity.  It also proves that the relevant rank-two
skew-Hermitian matrix has cube zero, identifies its exact quadratic exponential, verifies the
one-parameter and pseudo-unitary laws, establishes the required unipotent support conditions, and
computes the character derivative.

This supplies substantial explicit algebra inside the Lemma-B branch, but it does not by itself
close the enclosing `ExpansionFromLemmaB` aggregation or change a final Harish--Chandra field.
Fields remain `M`, counts remain 35/40, no Lean compilation was run, and no Schanuel work has begun.

#### `ExpansionFromLemmaB` at 52/61: specification boundary and adjointness supplier

`CongruenceAtSplitFrobeniusHolds` is a placeholder-free but proof-free proposition catalogue: the
named congruence, mass, lattice-counting, local-amplitude, non-generic, K=2, and size estimates are
contracts, not theorems in that file.  In contrast, `AdjointnessPolynomiallyBounded` supplies actual
regularized-adjointness and polynomial-smoothness assembly, along with the explicit dilation and
big-cell matrix identities used by the closed Bessel lemma.

Neither file closes the enclosing aggregation, so fields remain `M` and counts remain 35/40.  The
legacy audit denominator is still 61, while a fresh relative-import comparison gives 57 unique
files; this discrepancy remains to be reconciled before the branch is declared closed.  No Lean
compilation was run, and no Schanuel work has begun.

#### ExpansionFromLemmaB redundant-import audit, 21 of 61 new files

`ExpansionFromLemmaB` is imported but not referenced by the body of `HcMultDSOfAll`.  Its closure
still contributes 61 local files not already below `LowestKTypeMultiplicity`; the first 21 are now
read and placeholder-free.  They prove the closed-subgroup Haar comparison and Cayley transport,
involution-based elimination of a measure scale, transport of smooth vectors/derived words/Bessel
maps through unitary equivalences, and the measurable-majorized Fubini argument turning an
idempotent scalar kernel into an idempotent convolution operator.  Several neighbouring files are
only proposition vocabularies or alias exports, and are classified as such.

Forty files in this import-only side branch remain.  Therefore the Harish--Chandra fields stay `M`,
counts remain 35/40, no Lean compilation was run, and no Schanuel work has begun.

#### ExpansionFromLemmaB redundant-import audit, 40 of 61 new files

Nineteen additional, non-overlapping files have been read in full, bringing this side branch to
40/61.  The new proof content consists of unitriangular leading-minor invariance and Bruhat-factor
identification; conditional construction of nonzero Bessel convolution solutions; permutation
invariance, factorial reduction, and negative-transpose symmetry for quantum determinants; Haar
transport through a closed matrix subgroup with scalar cancellation on a compact test set; and the
analytic chain from a quadratic-form seminorm estimate through Fatou and integration by parts to
zero integrated directional derivative along a one-parameter matrix flow.

The remaining files in this batch are correctly classified as parameter/lattice/local-model
vocabularies or conditional proposition graphs.  In particular, `NonGenericAndKTwoTheorems` does
not prove its named conclusions, and `FrobeniusProjectedBounds` proves only two local linear-algebra
facts while exposing its principal estimates as propositions.  This distinction prevents interface
names from being mistaken for discharged package assumptions.

Twenty-one files remain in the import-only branch.  The Harish--Chandra fields therefore stay `M`,
counts remain 35/40, no Lean compilation was run, and no Schanuel work has begun.

#### ExpansionFromLemmaB redundant-import audit, 42 of 61 new files

`MemLpTwoOfOneTop` and `CayleySignature` have been fully classified as interface-only files: every
named mathematical assertion in them is a `Prop` definition, and neither file contains a theorem
or lemma proof.  They describe, respectively, the supplier graph for the final `L1`/`Linfinity` to
`L2` step and the Cayley/discrete-series/Bessel/theta-tower package at object and family levels.

Nineteen files remain.  No field is promoted; counts remain 35/40, no Lean compilation was run,
and no Schanuel work has begun.

#### ExpansionFromLemmaB redundant-import audit, 43 of 61 new files

`StabiliserComplementDecomposition` has been read in full.  It is a supplier specification for
stabiliser geometry, nilpotent flows, tensor/Schur identities, spectral projectors, Casimir shifts,
and Wigner products; it contains supporting definitions but no theorem or lemma proof.  Eighteen
files remain, so no field is promoted.  Counts remain 35/40, no Lean compilation was run, and no
Schanuel work has begun.

#### ExpansionFromLemmaB redundant-import audit, 45 of 61 new files

`AdmissibleBoundsFromSource` and `LatticeIndexAndWeightTheory` are fully read and locally
placeholder-free.  Their theorem proofs are only logical assembly plus three small bridges
(`SameDatum` reflexivity, `LoopTie` to `FrameHyp`, and a relevance case split).  Kernel,
Vandermonde, mass, counting, lattice-index, and term-weight estimates remain proposition inputs in
these files and cannot be credited as newly discharged results.

Sixteen files remain.  No field is promoted; counts remain 35/40, no Lean compilation was run, and
no Schanuel work has begun.

The far-regular numeric/injectivity batch adds eight clean direct modules (1,105 lines), bringing
the direct `StableLattices` audit to 66/69.  Sorting and renumbering preserve every representation
datum; counting large adjacent drops constructs a monotone level function whose equal-level
spread is bounded, and `FarNum` forces that function to be injective.  This converts coarse
analytic bounds into the pointwise gaps needed for a far-regular Harish--Chandra parameter.

The key numerical lemma expands a norm equality into a sum of nonnegative squares and therefore
obtains coordinatewise equality.  One marked noncompact root then contributes a strict
`2 * Lc n` defect, whereas the total correction is at most `n^3`; the explicit cubic constant
absorbs it.  A compact-Casimir annihilating polynomial plus weight projection turns this strict
norm decrease into Koszul boundary surjectivity.  Induction on a finite support potential converts
that surjectivity into relative injectivity, and an ordered product of creation operators, together
with the boundary--creation anticommutator, converts relative injectivity into upper-complex
injectivity.

Capelli-polynomial equality is also made exact: root-multiset equality yields fibrewise
equivalences and hence a matching permutation.  Sorting and reversing an injective real character
gives the unique strictly decreasing parameter, so the finite endpoint parameter sets have the
same cardinality.  The remaining direct files are `ContinuousUnitsRenSymm`, `PathEndEqAddNat`, and
`ImportsExtraMore`; statement-adapter implementations and the reconstructed lower closure still
need audit.  Thus `discreteSeriesCover` remains `M`, counts remain 33/38, no Lean compilation was
run, and no Schanuel work has begun.

#### ExpansionFromLemmaB redundant-import audit, 46 of 61 new files

`ExistsTowerOfLocalSetting` is fully read and locally placeholder-free.  It genuinely constructs a
theta-tower parameter from arbitrary real-place numerical data by lifting half-integral parameters
to integers, choosing a single widely spaced integer sequence and midpoint centres, and proving all
interlacing/parity/centring/noncollision conditions by finite inequalities.  It then separates
existence of one local model from transport to arbitrary Cayley/Bessel data.  This is proof content,
but it remains in the unused `ExpansionFromLemmaB` import branch and does not itself discharge a
final package field.

Fifteen files remain.  Counts remain 35/40, no Lean compilation was run, and no Schanuel work has
begun.

#### ExpansionFromLemmaB redundant-import audit, 47 of 61 new files

`WeylElementCommutesLevelOne` is fully read and locally placeholder-free.  It contains no theorem
or lemma proof: it is a supplier graph for Haar uniqueness, Heisenberg recursion, dilation
Jacobians, big-cell/rank-one integration, scalar normalization, volume bounds, coefficient
integrability, and Lemma B assembly.  The file therefore contributes a valuable modular proof
architecture but no discharged estimate by itself.

Fourteen files remain.  No field is promoted; counts remain 35/40, no Lean compilation was run,
and no Schanuel work has begun.

#### ExpansionFromLemmaB redundant-import audit, 48 of 61 new files

`StatementB` is fully read and locally placeholder-free.  It is a pure specification module for
the form core, regularization, real-place data, differential operators, Bessel pairings, unfolding,
diagonal identities, adjointness, and polynomial coefficients.  It contains no theorem or lemma;
the previously audited implementation files supply its pieces.  Thirteen files remain, so no field
is promoted.  Counts remain 35/40, no Lean compilation was run, and no Schanuel work has begun.

#### ExpansionFromLemmaB redundant-import audit, 49 of 61 new files

`CompactGroupHaarExists` is fully read and locally placeholder-free.  It proves closedness of the
pseudo-unitary group and unipotent radical, dyadic shell integrability, closed Levi embedding and
Haar transport, compact-subgroup Haar existence, and semidirect-product Haar.  The latter uses an
explicit measure-preserving skew product for the nontrivial right action.  These are genuine
measure/topology proofs, but this branch remains unused by the Harish--Chandra theorem body.

Twelve files remain.  No field is promoted; counts remain 35/40, no Lean compilation was run, and
no Schanuel work has begun.

#### Compact Haar / FinalF direct audit

The two remaining real-place direct imports of `LowestKTypeMultiplicity` have been read.  Compact
Haar right and inverse invariance follow from uniqueness of Haar probability; compact integration
by parts follows by differentiating a right-translation-invariant integral under a uniform compact
bound.  `FinalF` separately fixes the inverse-Haar scalar using a positive finite compact set and
derives the two Fock `gl` actions and Casimir relation by finite-sum expansion of the canonical
commutation relations.  Both files are placeholder-free.

This remains a direct-file result: `SmoothOnGVIff` and ten further real-place Taylor suppliers are
not all transitively reconciled.  No package field is promoted; the Harish--Chandra entries stay
`M`, counts stay 35 and 40, no Lean compilation was run, and no Schanuel work has begun.

#### Discrete-series existence reconciliation

The adapters for `discreteSeriesUpqExists` and `discreteSeriesExists` point respectively to
`CompanionTheory.RgDs.B.discreteSeriesUpqExists` and `CompanionTheory.RgDs.B.discreteSeriesExists`.
Both are projections of the same proved `dsExists`.  Its constructor chooses the highest-weight
K type and the integral parameter `mu`, assembles the already audited `PsiM` equivariance,
normalization, smoothness and Casimir identities, supplies square integrability through the audited
`psiNorm` chain, and applies the audited key-identity and Hilbert-realisation packages.  The public
Upq and general-existence statements are then definition-level equivalences from `DSExists`.

No additional mathematical premise is taken from `OpenLiteratureStatements`, and the active files
have no `sorry`, `admit`, local `axiom`, or `opaque`.  Thus `discreteSeriesUpqExists` is `A` in
`published_results_first`, while `discreteSeriesExists` is `A` in both final packages.  Unresolved
counts are now 35 and 40.  No Lean compilation was run, and no Schanuel work has begun.

#### `HarishChandraModules` / cover-existence frontier

`discreteSeriesCoverExists` adds one genuine dependency beyond the now-audited `DSExists`: the
K-finite Harish--Chandra-module clause from
`GlobalTheory.HcPort.print_harishChandraModules`.  Its 28KB top implementation has been read in
full.  It derives Casimir symmetry and scalar action from unitarity and density, proves K-finite
smooth vectors form a Lie-stable finite-dimensional system, establishes algebraic irreducibility
and admissibility, builds the covering-group dictionary with determinant twists, and extends an
algebraic intertwiner to a unitary intertwiner through a closed graph and dense range.

The supporting `Clause1.lean`, `SubquotientNontrivial.lean`, `GrowthOfBasic.lean`, and
`KSpanFinB.lean`, and `BoundedOperators.lean` are also fully read.  Together they define the four public certificates, construct
finite-dimensional derived-action spans, prove their compact stability, turn topological
irreducibility into algebraic irreducibility by Casimir-controlled closure, and prove finite
multiplicity of every highest-weight K type.  `BoundedOperators` additionally transfers K-finite
density through the central double cover and proves the third clause by orthogonal projection and
closed invariant subspaces.  The active remaining difference is the other
`AnalyticIntertwiners` descendants (`CommutatorAdjointHolds`, `PCDesc`,
`LogNormEstimates`, and their imports) plus the descent/multiplicity suppliers.  Therefore
`HarishChandraModules` and `discreteSeriesCoverExists` remain `M`; counts stay 35 and 40.  No Lean
compilation was run, and no Schanuel work has begun.

### `bernsteinZelevinskyFiniteness` active frontier

The field is a four-tuple of implemented results: irreducible admissibility, Jacquet finite length,
parabolic-induction finite length, and induction--contragredient compatibility.  The first pass has
traced each adapter through its main construction.  Maximal nonzero Jacquet refinement and Frobenius
reciprocity embed an irreducible representation into one induced from cuspidal data.  Cartan
decomposition, congruence subgroups, and cuspidal vanishing reduce fixed vectors to a finite span,
proving admissibility.

The finite-length proofs filter Jacquet modules of cuspidal inductions by finitely many Weyl cells.
Cuspidality kills incompatible cells and the compatible cells are irreducible.  Exact Jacquet and
induction maps plus composition-series induction then handle every finite-length representation.
The contragredient theorem constructs a compact-subgroup integral pairing and proves it bijective by
bump functions, averaging, and smooth extension of linear forms.

Placeholder scanning of the active files is clean.  Status remains `M`, with 39 unresolved
first-package fields, because the imported GroundTheory geometric lemma, cell irreducibility,
finite-length pieces, and Levi-stage exactness chain still requires direct reconciliation.  No Lean
compilation was run, and no Schanuel work has begun.

The next geometric-lemma layer is now reconciled: a closure-compatible enumeration of finite double
cosets gives the Jacquet filtration; the graded quotient has the previous stage as its exact kernel
and is onto by compact-open bump functions; coinvariant and character-twist equivalences then identify
each quotient with its normalized cell induction.  The active boundary has moved down to the detailed
cell averaging/kernel proof, the bump-function surjectivity proof, the pattern-group Haar character
calculation, and Levi-stage exactness.  Status and counts are unchanged.

The detailed cell boundary is now closed.  The kernel correction uses a uniform deep compact
unipotent average over a finite Levi cover and expresses the correction as a finite sum of
coinvariant relations.  Surjectivity constructs a nonzero normalized bump at the permutation cell,
translates it, and removes the finitely many support double cosets of an arbitrary target by
induction.  The cell character is computed from pattern-group coordinates: finite-index box
decomposition and diagonal-conjugation scaling give the relative Haar volumes root by root, and the
quotient cancels every root outside the cell inversion set.  Thus the graded map has the exact prior
filtration term as kernel and is genuinely onto with the required normalized action.  The remaining
`bernsteinZelevinskyFiniteness` frontier is `FiniteLengthPieces`, `FiniteLengthLevi`, and the
Levi-stage induction/exactness suppliers.  The field remains `M`, with counts 39 and 44; this remains
a source audit rather than a Lean compilation claim.

### `bernsteinZelevinskyFiniteness` closure

The remaining finite-length and Levi-stage boundary has now been read directly.  An incompatible
Weyl cell is zero because its inner Jacquet module contradicts cuspidality; for a compatible cell the
refined unipotent is trivial, the normalization character is one root by root, and evaluation at the
identity gives an explicit equivalence with the original irreducible representation.  The geometric
filtration therefore has irreducible or zero graded pieces.

Exactness of coinvariants is constructive: a finite coinvariant-kernel expression is placed inside
one compact-open subgroup, fixed-vector projection turns quotient-zero into an ordinary kernel
vector, and the difference from the unprojected vector is again written in the coinvariant kernel.
Induction and Jacquet in stages are realized by explicit mutually inverse maps; their transformation
laws use the proved modular-character refinement identities.  A Levi is transported to a product of
block general linear groups, so nontrivial block refinements and cuspidal vanishing pass between a
single block and the whole Levi.

At the lattice level, finite length is both ascending and descending well-foundedness.  Subobjects
embed monotonically into the finite product of the graded-piece lattices, with the first differing
filtration index detecting strict inclusion.  More generally, a finite family of coinvariant
functors detects strict inclusions: if all images agree, an irreducible quotient of the cyclic
subrepresentation generated by a difference vector contradicts the existence of a nonzero maximal
Jacquet refinement.  That refinement has a cuspidal irreducible quotient and embeds back by Levi
Frobenius reciprocity.  This proves finite length for Jacquet modules and normalized parabolic
inductions and extends it through composition series by the explicit exact functor maps.

The admissibility/supercuspidal branch is also closed.  Supercuspidal matrix coefficients are compact
modulo the center: a large Cartan gap is killed by Jacquet vanishing, while bounded gaps lie in a
finite valuation box after removing the central exponent.  Conversely, a nonzero Jacquet vector and
iterated split-torus action contradict compact-mod-center support.  Finite quotient sums of matrix
coefficients yield nonzero scalar intertwiners by positivity; rescaling gives projective/injective
lifting, and finite-dimensional fixed vectors compress the isotypic projection to finitely many
coordinates.  The apparent admissibility dependency is noncircular: irreducible admissibility was
proved independently in `JacquetAdmissible.lean`.

The active finite-length, Levi-stage, cuspidal-splitting, supercuspidal-coefficient, and geometric-cell
files contain no `sorry`, `admit`, or local `axiom`.  Therefore
`bernsteinZelevinskyFiniteness` is promoted from `M` to `A` in both published packages, leaving 38
unresolved first-package fields and 43 unresolved eigen-package fields.  This is a source-level
reconciliation; no Lean compilation was run, and no Schanuel work has begun.

### `geometricLemmaFiltration` closure

This eigen-package field is stronger at the interface level than the standard GroundTheory theorem:
it accepts arbitrary finite ordered block labels and arbitrary finite ambient index types, and its
graded pieces are expressed by public `SizeMatrix` cell functors.  The entire transport layer from
the already audited standard geometric lemma has now been reconciled.

An arbitrary ambient type is reindexed to `Fin N`.  Strict numeric labels recover the original block
order, identify the public parabolic with `blockUpper`, and give a topological group equivalence from
the product Levi to the standard Levi.  Entrywise calculations identify both Levi projections.  The
normalizing characters are not assumed equal: the determinant of the adjoint action is put into
block-triangular form, each diagonal block is a Kronecker product, and its determinant gives exactly
the public `modExp`; this proves equality of `deltaHalf` and `sqrtModular`.  Consequently the induced
function spaces and the normalized Jacquet quotients are related by explicit representation
equivalences.

The Weyl cells are classified exactly by their block-count matrices.  Row and column sums give a
`SizeMatrix`; equality of matrices is equivalent to membership in the same parabolic double coset,
and every `SizeMatrix` is realized by a permutation assembled from its finite fibres.  Thus the
standard cell enumeration becomes a bijection with the public cell index, without duplicate cells.

For each graded piece, finite fibre equivalences split the permutation cell simultaneously by rows
and columns.  Matrix-entry proofs identify the conjugated Levi intersection and its relative
unipotent radical.  The relative normalization is checked separately: first on diagonal Cartan
powers by a root-pair product formula, then on integral elements where the character is one, and
finally on every Levi element by Cartan decomposition.  Conjugation gives explicit equivalences of
coinvariants and smooth inductions, while a general filtration-transport lemma pulls back every
subrepresentation and identifies each quotient through its exact kernel.

The public wrapper is therefore the direct composite of audited equivalences and the audited
GroundTheory geometric filtration.  All Lean files in the active BlockDecomposition directory and
all `GroundTheory/AutomorphicForms/GeometricLemma*.lean` files pass the
`sorry`/`admit`/local-`axiom` scan.  Hence `published_results_eigen.geometricLemmaFiltration` is
promoted from `M` to `A`, leaving 42 unresolved eigen-package fields; the first-package count remains
38.  No Lean compilation was run, and no Schanuel work has begun.

### `formalDegreeCompactDual` active frontier

The next shared field has been opened at its actual implemented supplier.  Its public proposition is
an exact inverse-square matrix-coefficient integral formula for every discrete series of `U(p,q)`,
with a user-supplied compact-dual Haar normalization and the Weyl/Vandermonde quotient on the right.
It is not filled from `OpenLiteratureStatements`:
`PositivityTheory.RgFd.B.formalDegreeCompactDual` is obtained from `FdAll` by rewriting the Haar
measure with `muCD_eq_scaled` and applying the formal-degree conversion theorem.

The first model-transfer layer is direct.  `fdAll_of` chooses the canonical highest-weight model and
its Harish-Chandra parameter, proves the formula there, then uses discrete-series uniqueness to obtain
a unitary equivalence with an arbitrary realization.  Coefficients and inner products are transported
through that equivalence.  The top theorem builds this `FdAll` from exactly two substantial inputs:
`K.key_identity_holds` and `Hilb.hilbert_space_realisation_holds`.

The key-identity branch assembles low-degree algebra, holomorphic-function facts, equivariant
sections, rho representations, torus restriction and weight decomposition, transfer, compact
exhaustion, beta weights, and a final componentwise key proposition.  The Hilbert branch assembles
stability, signature, mollifier approximation, density of weight vectors, a positive cone, lowest
weight control, irreducibility, character formula, square integrability, and the Vogan minimal type.
These descendants have not yet all been audited directly, so `formalDegreeCompactDual` remains `M`
in both packages.  Counts remain 38 and 42; no Lean compilation was run.

#### Analytic transfer subfrontier

The immediate transfer descendants are now audited directly.  `PsiMLocal.lean` constructs a local
polar/logarithmic factorization of `PsiM` through `psM`; `TransferA.lean` converts real group
directions to holomorphic left derivatives through inversion; `TransferB.lean` iterates that
calculation over derivative words.  `PsWord.lean` proves differentiation under the compact-group
integral by continuity plus a uniform bound on a closed ball times the compact group, and
`DTauFacts.lean` proves the differential representation's adjoint and conjugation laws from
one-parameter subgroups.  These files are placeholder-free.

The extracted proof pattern is: local factorization certificate + exact tangent translation +
compact-uniform domination certificate.  Deeper polar/local-logarithm suppliers and the
infinitesimal-character/uniqueness chain remain open, so this progress does not change the `M`
classification or the counts.

#### Infinitesimal-character and uniqueness subfrontier

`InfChar.lean` is now fully audited and placeholder-free.  Its `IcxGood` predicate synchronizes a
smooth L2 vector with a concrete smooth coefficient function and is preserved through Lie words,
Gelfand operators, anti-generators, and quantum determinants.  Thus pointwise Capelli/Gelfand
identities become central-character statements on the generated module.

The unitary equivalence used by `fdAll_of` was traced through the public-interface equivalence to
`DSUniq.ds_unique`; no route back through the current formal-degree theorem was found.  The proof
constructs an equal-norm invariant graph inside the Hilbert direct sum and uses irreducibility to
make both coordinate maps surjective isometries.  Its remaining deep inputs are lowest-K-type
multiplicity one, K-finite smooth-module existence, and cyclic orthogonal propagation.  The
historical `admitted` namespace containing the K-finite smooth proof is only a name: all 16 files in
that directory pass the placeholder scan.  They have not all received full theorem-by-theorem
reading, so the status and counts do not change.

The 16-file `AdmissibleSmoothVectors` subtree has since been read in full.  It gives an explicit
Iwasawa/Cholesky decomposition, constructs finite-rank compact averages via alternating polynomial
identities and Stone-Weierstrass transfer, and proves K-finite vectors smooth using a
conjugation-invariant Garding bump.  This closes that internal subtree, but not its external Schur,
parametric-integral, or K-module suppliers; the package field therefore remains `M`.

#### Local polar/analytic continuation subfrontier

The immediate `PsiMLocal` supplier layer is now audited.  Local matrix logarithms come from the
inverse-function theorem and are shown to land in the compact Lie algebra by uniqueness under three
involutions.  The `psM` differential equations are proved first on the positive cone, solved from
Hermitian/skew-Hermitian sum-and-difference identities, and extended to complex directions along
`A+sB` by a Banach-valued identity theorem.  Polar uniqueness is reduced to injectivity of the
self-adjoint exponential, and the average is normalized at one by Schur plus trace.  This immediate
layer is placeholder-free.  Its deeper `InfRightA`, `PhiCasA`, `PhiFacts`, and polar suppliers remain
to be read, so status and counts remain unchanged.

#### Rootwise compact-average subfrontier

The previously open `InfRightA`/`PhiCasA` descendants have now been followed through their direct
suppliers.  `ContinuousOnFderivPhiP` proves a common compact-conjugation domain and differentiates
the defining Haar average under a compact-uniform bound.  `PhiPart` obtains the exact triangular
weight derivative from leading-minor factorisation and a telescoping exponent sum.  `TauPart`
separates upper, lower, and diagonal representation terms.  `DerivG` and `DerivGA` identify the
compact-orbit derivative, while `ByParts` kills its Haar integral by right invariance.

`ContinuousOnFderivPhiM` packages these pieces into a continuous rootwise error integrand, proves
its integral vanishes first for compact Lie directions and then for all block matrices, and
`LowMinusUpExpand` combines the root terms with the rho correction.  `PhiCas` and `PhiCasB` finally
turn the iterated left derivatives into the Casimir eigenvalue by an explicit finite coefficient
sum.  These files, plus `Minors`, `RhoEqRhoCAddRhoN`, `PhiCasA`, and `PhiFacts`, are fully read and
placeholder-free.

This closes the local rootwise compact-integration calculation but not the complete formal-degree
field.  The remaining transitive key-identity suppliers and the Hilbert-space realisation/signature/
density/square-integrability branch still require audit.  Consequently `formalDegreeCompactDual`
stays `M` in both packages, with unresolved counts still 38 and 42.  No Lean compilation was run.

#### Hilbert-realisation subfrontier

The assembly theorem and all eleven immediate Hilbert inputs have now been read.  The construction
uses a closed right-regular `L2` subrepresentation, orthogonal projection, K-equivariant mollifier
convolution, simultaneous diagonalisation of commuting symmetric Cartan operators, and a root-cone
argument identifying the lowest K type.  Closed invariant subspaces are ruled out by applying
lowest-K-type uniqueness to the subspace and its orthogonal complement.  Vogan minimality is an
explicit nonnegative root-pairing inequality.

The character formula is proved by projecting a translated datum vector to the datum range and
annihilating the residual with a K-average plus Schur orthogonality.  Square integrability is not
asserted from that formula alone: one lowest-weight coefficient is placed in `L2`, and `SqIntA`
propagates this to every coefficient by a closed invariant graph.  Projection onto the graph gives
a self-adjoint intertwiner, which irreducibility and continuous functional calculus force to be a
nonzero scalar.

These immediate files and the read `FormulaF`, `SigLamMemLpOfNe`, highest-weight existence, and
infinitesimal-unitarity suppliers are placeholder-free.  Their deeper analytic and K-type suppliers
remain under audit, so `formalDegreeCompactDual` remains `M` in both packages and counts remain 38
and 42.  No Lean compilation was run.

#### Hilbert point-recovery and K-bridge subfrontier

The next layer through `FormulaFA`, the datum injection/irreducibility/embedding lemmas, compact
Schur orthogonality, `BridgeExpK`, `BridgeHW`, `InfCharDataA`, and
`VNormSqLowKSubRootLt` is now fully read and placeholder-free.  It supplies three previously hidden
certificates.  First, continuous K-averaged representatives plus full support of Haar measure
upgrade almost-everywhere `L2` identities to pointwise identities, making evaluation at the identity
legitimate.  Second, differentiated K-invariance globalizes to group invariance through the
convergent exponential series and closedness of finite-dimensional K modules.  Third, root-cone
control, highest-weight-line uniqueness, and a strict squared-norm drop after subtracting a
noncompact positive root identify the lowest K type and transport it across unitary embeddings.

These results strengthen the Hilbert realization audit but do not yet close its transitive import
graph.  Direct open suppliers include `BridgeKType`, `CFCoreA`, `Bridge`, `ClosureK`,
`ExistsExpEqOfMemKset`, `BridgeWt`, `ExistsKhwGenSubOfKType`, and the remaining datum-property and
multiplicity-one files.  Accordingly `formalDegreeCompactDual` remains `M` in both packages;
unresolved counts remain 38 and 42, no Lean compilation was run, and Schanuel work has not started.

#### Hilbert closure, Casimir-gap, and rigidity subfrontier

The bridge has now been audited through compact logarithms, Taylor closure, polar globalization,
the noncompact-root layer filtration, and the complete orthogonal-rigidity/multiplicity-one chain.
The read files are `Bridge`, `BridgeWt`, `BridgeKType`, `CFCoreA`, `ClosureK`,
`ExistsExpEqOfMemKset`, `Closure`, `CasimirGapAtNoncompactWeight`,
`ExistsKhwGenSubOfKType`, `IrredA`, `ClosGenStable`, `RigidOrth`,
`RorthFunctionalEqZero`, `MultOne`, `MultOneA`, `DiagSubIsKIrrHW`, and
`RigidUniversal`; all are placeholder-free.

The resulting proof certificate has two stages.  Analytically, continuous-functional-calculus
logarithms and factorial Taylor bounds globalize Lie-algebra stability to compact-group stability,
while polar decomposition and finitely many Casimir-controlled Taylor steps handle the noncompact
factor.  Algebraically, the noncompact-root layer index forces a positive compact-Casimir gap away
from the lowest K type.  A Riesz representative of a covariant functional is therefore forced back
into that lowest type, so its vanishing propagates through the algebraic module and its closure.
The Hilbert-direct-sum graph/anti-graph construction then extends equality on the lowest K type to
equality of all translated matrix coefficients.

This closes that rigidity subchain, but deeper suppliers of the Bochner `LayerBound`/`LayerBasic`
estimates, Taylor analyticity, and the remaining datum-property chain still require audit.
`formalDegreeCompactDual` consequently remains `M` in both packages; counts remain 38 and 42, no
Lean compilation was run, and Schanuel work has not started.

#### Explicit Bochner-gap subfrontier

The noncompact-root layer estimate is now audited through its tensor-coordinate lift, permutation
control, one-slot spectral decomposition, and explicit eigenvalue gap.  The read files are
`LayerBasic`, `LayerOrth`, `LayerWeight`, `PositionPrependMemNoncompactPositionSubmodule`,
`PhiPerm`, `Weights`, `KUnitB`, `IsKUnitaryOfIsInfUnitary`, `Permute`, `SchPhiOneApply`,
`BochIneq`, `CrossOpSlotBound`, `SltEqZeroOfCompact`, `NcVOneDecomp`, and
`CrossOpEigGap`; all pass the placeholder scan.

The compact Casimir on the tensor lift splits into a nonnegative factor term, the initial K-type
scalar, and one symmetric cross operator per slot.  Lower-layer orthogonality removes every
negative one-slot spectral component.  The positive component has an explicit gap because its
eigenvalue is the relevant Harish-Chandra parameter difference plus a finite `rhoN` index-counting
correction; disjointness and cardinality bounds turn the standard parameter gap into
`>= h - n + 1`.  Exact slice decompositions then add this bound over all slots, producing the
linear Casimir growth used by admissibility and rigidity.

The deeper cross-operator input `InnerCrossOpEigEqZero`, Taylor analyticity, and remaining datum
properties are still open.  Therefore `formalDegreeCompactDual` remains `M` in both packages;
counts remain 38 and 42, no Lean compilation was run, and Schanuel work has not started.

#### BochnerInequality internal closure

All 26 files in the `BochnerInequality` directory have now been read, including the remaining
`InnerCrossOpEigEqZero`, `BigCas`, `BigCasA`, `BigRep`, `Numerics`, `NumRho`, `CasValK`,
`KhwWeightEqOfIrr`, and `SchForm` foundations.  The whole directory is placeholder-free.

The audit verifies the exact tensor commutator and adjoint identities, the expansion of the tensor
compact Casimir into factor/module/cross pieces, factor-Casimir nonnegativity as a sum of adjoint
squares, highest-weight uniqueness via partial-weight spectral separation, and the alternate
`lowK - root` contradiction that annihilates the negative cross-spectrum contraction.  Therefore
the Bochner layer is internally closed rather than merely traced to named estimates.

Shared Casimir-algebra foundations, Taylor analyticity, and the remaining `FormulaFA` datum
properties still belong to the open transitive audit.  `formalDegreeCompactDual` remains `M` in
both packages; counts remain 38 and 42, no Lean compilation was run, and Schanuel work has not
started.

#### AnalyticVectors internal closure

All 14 files in `AnalyticVectors` have now been read and pass the directory-wide placeholder scan:
`Analytic`, `Closure`, `ClosureK`, `ConjTransposeEqOfInG`, `ExistsExpEqOfMemKset`, `Growth`,
`IteratedDerivOrbit`, `LayerSpan`, `NcBound`, `PolarJmConjTranspose`, `Series`, `Taylor`, `Unitary`,
and `WeightBound`.

This subtree supplies a complete convergence certificate.  Finite simultaneous spectral
decomposition gives the initial weight set; the noncompact-root filtration gives linear weight
growth; the Casimir identity converts that growth into a quadratic root-action energy bound;
Cauchy-Schwarz gives a product majorant for iterated positive-direction actions; and factorial
growth makes the orbit series summable.  A norming functional and scalar Lagrange remainder then
upgrade the estimate to the actual vector-valued Taylor identity.  The polar logarithm files
combine compact exponentiation with those positive-direction identities to globalize the action.

The extracted framework is `finite spectral seed -> filtered root growth -> central energy bound
-> factorial majorant -> scalarized remainder -> vector analyticity`.  Taylor analyticity is
therefore no longer an open internal supplier.  The remaining frontier is the `FormulaFA`
datum-property chain.  `formalDegreeCompactDual` remains `M` in both packages; counts remain 38 and
42, no Lean compilation was run, and Schanuel work has not started.

#### FormulaFA datum-property closure

The remaining property suppliers have now been read: `DatumEab`, `PropsKfin`, `PropsAdm`,
`PropsLowK`, `PropsSchur`, `PropsEquivA`, `PropsEquivB`, and `PropsEquiv`.  Their joint placeholder
scan is clean, and their use by the already audited `DatumEmbeddingMemHlam`/`FormulaFA` assembly has
been checked against the actual import graph.

The proof now has a concrete compact-finiteness bridge.  Distinct compact weights are orthogonal,
so a finite-dimensional K-stable space has finitely many weights; taking the supremum of their
certified Bochner layers gives one uniform layer.  An orthogonal-projection contradiction then
shows the entire K-finite subspace lies in the algebraic generated module.  This yields lowest-K-
type uniqueness and admissibility.  It also lets the Schur argument locate an eigenvector in the
lowest K type and propagate its eigenvalue globally by irreducibility.

For equivalence, highest-weight uniqueness first constructs an isometric intertwiner on the two
lowest K types, and compact exponential Taylor series promote it to K-equivariance.  Rigidity makes
all translated lowest-type Gram matrices agree.  A GNS-style isometric extension from finitely
supported orbit combinations to their dense closed spans then produces the global unitary
intertwiner.  This closes the last open datum-property supplier; the field remains `M` only until
the final `fdAll_of_key` entry reconciliation is recorded.  Counts remain 38 and 42, no Lean
compilation was run, and Schanuel work has not started.

#### Hidden normalization frontier

The final `FdTopB` reconciliation found that `fdAll_of_key` also closes over the proved constant
`psiNorm`, even though only `Key` and `Hilb` appear as explicit arguments.  Its chain is
`psiNorm -> psiNorm_of -> normInd_of_steps -> norm_induction_of_estimates`; it must therefore be
audited before this field can be promoted.

The upper normalization layer is now read and placeholder-free: `MomStep`, `PhiMul`, `PhiCont`,
`HsOpOpMul`, `DzSubMuNextNonneg`, `NormDef`, operator-norm square integrability, `DegPsi`, `GapNorm`,
`CoefPow`, `CkModel`, `CkTwist`, and `NormInductionOfEstimates`.  It converts translated-parameter
coefficient identities into moments of a `[0,1]` kernel, uses a product-exponential comparison
measure to determine the mass of its positive support, and recovers the Hilbert--Schmidt norm at
the unshifted parameter.  Constant-sign rank zero is proved separately by compact Schur and the
Weyl dimension formula.

`GapNorm` reveals the next genuine descendant: its initial large-gap value is supplied by the
`ExceptionalGroupG2` formal-degree/existence construction.  That chain and the remaining lower
polar/model/moment suppliers are now the active frontier.  Thus `formalDegreeCompactDual` remains
`M` in both packages and counts remain 38 and 42.  No Lean compilation was run, and Schanuel work
has not started.

#### ExceptionalGroupG2 normalization certificate

All 44 files in the relevant G2 subtrees have now been read: `FormalDegreeG2` (12), `ExistenceG2`
(19), `BochnerG2` (8), and `RigidityG2` (5).  Their combined size is 287,847 bytes, and a joint
placeholder scan gives zero matches.

The certificate combines four modules.  `BochnerG2` turns the strengthened gap into a positive
one-slot cross-operator bound and kills the exceptional negative component sharply.
`RigidityG2` propagates lowest-type data through closed generated representations.
`ExistenceG2` builds the canonical square-integrable representation, proves finite K layers,
lowest-K uniqueness, admissibility, coefficient formulas, square integrability from one L2 seed,
and equivalence with arbitrary realizations.  `FormalDegreeG2` then moves along a gap-increasing
ray, proves invariance of the degree/Vandermonde quotient, and matches Fatou lower bounds with an
integrable-majorant upper bound to identify the limiting constant.

This closes the exceptional G2 subcertificate used by `GapNorm`, but its transitive imports still
include generic formal-degree, Laplace/tangent-pairing, polar-coordinate, and G2 tensor-product
suppliers that must be reconciled before promotion.  `formalDegreeCompactDual` therefore remains
`M` in both packages; unresolved counts remain 38 and 42.  No Lean compilation was run, and
Schanuel work has not started.

#### G2 imported analytic boundary

The 18 direct imported suppliers around the G2 formal-degree limit have now been read and pass a
joint placeholder scan.  They explicitly provide the polar homeomorphism, Hermitian spectral and
Hilbert--Schmidt identities, Jacobian control, local quadratic and global square-root potential
bounds, Gaussian normalization, compact parametric integration, and Haar/formal-degree transfer.

The hidden tangent-pairing theorem `Lap.Base.b3` has also been reconciled through its actual
10-file proof closure rather than merely through its interface declaration.  Raising/lowering
norm identities give uniform highest-weight action bounds; conjugation and differentiation move
the Lie action through the coefficient; a six-term exponential-conjugation estimate controls the
second-order remainder; and an integrating-factor ODE bound yields the square-root-scaled Gaussian
limit.  The 10 files have zero placeholder matches.

The remaining descendants are now sharply localized: the deeper generic `FormalDegree` imports
and the `TensorProductsG2` chain beneath `SandwichA`.  Hence `formalDegreeCompactDual` remains `M`
in both packages and unresolved counts remain 38 and 42.  No Lean compilation was run, and
Schanuel work has not started.

#### TensorProductsG2 / SandwichA internal closure

The exact 44-file transitive closure internal to `TensorProductsG2/SandwichA` has now been read in
dependency order.  It contains 6,692 lines / 399,826 bytes and has zero matches in a joint
`sorry`/`admit`/`axiom`/`opaque`/placeholder scan.

The proof has four independently checkable stages.  First, tensor occurrence is obtained from a
weak inner-product adjoint relation: finite quotient spectra produce representing vectors,
uniqueness supplies linearity and covariance, and irreducibility kills the kernel.  Second,
minimal-polynomial root sets plus the Casimir gap trap all relevant highest weights in one finite
layer; this proves algebraicity of `eeF` and permits Lagrange spectral projectors.  Third, those
projectors are realized in a vector-valued L2 representation, where Schur orthogonality and the
invariant indefinite form turn partial traces into nonnegative sums of squared norms divided by a
formal degree.  Fourth, moment matching identifies the spectral values and traces with explicit
poles and residues; forward/reverse shift inequalities and the reciprocal product identity force
the exact formal-degree ratio.

The extracted tools are: weak-pairing construction of intertwiners, uniqueness-driven covariance,
finite-layer algebraization before functional calculus, indefinite-form trace positivity, and
bidirectional reciprocal squeezing.  They are potentially transferable to transcendence work as
proof-design patterns, but the user-requested RH audit remains active and no Schanuel deduction has
started.  `formalDegreeCompactDual` stays `M` pending the remaining generic `FormalDegree`
transitive suppliers; unresolved counts stay 38 and 42.  No Lean compilation was run.

#### Generic FormalDegree / HaarVolumes progress

The remaining generic formal-degree subtree has been measured exactly: 111 files, split into 67
root files and 44 Haar-volume files.  Its full placeholder scan is clean.  Individual audit is in
complete for HaarVolumes: all 44/44 files have been read through `OmegaDensityUnique`.

So far this closes the abstract local-density theorem, strict exponential-chart distortion,
measure-preserving coordinate reorderings, determinant-null locus, Gaussian coordinate constants,
left/right invariance of the GL density, and existence/injectivity/measurability of the QR chart.
The audited continuation also proves right invariance and compact finiteness of the triangular
measure, identifies the maximal compact subgroup with `U(p) × U(q)` and transports its Haar
probability measure, derives quantitative local volume comparison for QR and polar/exponential
charts, fixes the omega and QR normalization constants by exact Gaussian integrals, and reconciles
arbitrary-signature coordinates with the standard `U(P,Q)` Lie algebra via measure-preserving
reindexings.

The completed closing chain derives the QR product formula from Haar uniqueness, fixes its scalar
by a Gaussian test, proves compact exponential density `1 / volU`, combines the `U(p)` and `U(q)`
factors, controls the polar Jacobian near the identity, and forces the general polar density to be
`1 / (volU p * volU q)`.  Closed measurable embeddings reconcile the competing group models, while
the product normalization in `IsOmegaLeb` removes the last Haar scaling ambiguity and proves
`muCD_eq_cd_vol`.  The remaining individual audit is the 67-file root `FormalDegree` subtree, so
`formalDegreeCompactDual` remains `M`; unresolved counts remain 38 and 42.  No Lean compilation was
run and no Schanuel work has begun.

#### Generic FormalDegree / root progress

The 67 root files have been topologically sorted without an internal cycle; all 67/67 are complete
through `FdCons`.  This closes the Cauchy--Binet base, Cayley gap amplification, coefficient/operator
decay and compact/noncompact integrability interfaces, the shared Hermitian and polar definitions,
and the first determinant-compression layer.  The spectral multiplier used there is independent of
unitary diagonalization and compatible with the relevant involutions and adjoint actions.  The
continuation establishes compact Schur orthogonality, positivity of the averaged kernel, exact
spectral/HS identities, the `cPQ` unitary-volume ratio, and volume preservation of compact
conjugation on noncompact coordinates.  It also completes the fourth-power determinant compression,
the exponential highest-weight kernel bridge, exact `2pq` scaling and Gaussian integrals, the
commuting-plus-commutator derivative formula for matrix exponential, and continuity of the polar
Jacobian via symmetric spectral functions.  The added layer proves the Vandermonde/factorial
dimension formula, signature-sensitive spectral-sum bounds, Hadamard factorization and positivity
of the compressed `shcAd` determinant, exact normalization by scaling and squeezing, and discrete
path independence of the formal-degree recurrence.  It also proves an exponential Jacobian bound
using effective off-diagonal rank and establishes the leading-minor/spectral-variance bridge by
Cauchy--Binet and second characteristic-polynomial coefficients.  The added files establish the
global polar homeomorphism, the exact compressed Jacobian determinant, the probability interpretation
and first two moments of eigenvector-minor weights, and the Gaussian scaling limit of the lowest-K-type
coefficient.  They also prove polar integration through explicit support and embedding arguments,
construct and differentiate the polar right action, obtain `|det D actR| * Jac = 1`, and derive
quantitative log-sum-exp bounds from the spectral-subset variance.  The latest files prove inversion
invariance, the operator Hilbert--Schmidt integral identity, exact reduction to `exp (-2 Ph) * Jac`,
the telescoping identity `sum sCoef*Vi = Qf`, local quadratic bounds for `Ph`, right invariance of
`Jac dz`, and the Gaussian/Fatou liminf lower bound after exact dimensional rescaling.  The upper
chain supplies a uniform coordinatewise integrable majorant and the matching reverse-Fatou limsup;
the polar and scaled measures are then identified as Haar.  Finally the discrete recurrence and
two-sided Gaussian squeeze force `fd = dimVlam`, representation independence is proved, and Haar
scalar uniqueness transfers the result to `muG`.  The generic FormalDegree root is therefore complete.

#### `formalDegreeCompactDual` final reconciliation

The final entry was rechecked directly in `FdTopB.lean`.  `fdAll` is exactly
`fdAll_of_key K.key_identity_holds Hilb.hilbert_space_realisation_holds`, and the public theorem is
then `realMetaplectic_of_forall fdAll`; there is no additional mathematical supplier hidden at the
adapter.  The key, Hilbert, normalization, exceptional-G2, tangent-pairing, `SandwichA`, Haar-volume,
and generic FormalDegree closures recorded above collectively cover this complete dependency chain.
Consequently `formalDegreeCompactDual` is promoted from `M` to `A` in both packages.  The unresolved
counts are now 37 for `published_results_first` and 41 for `published_results_eigen`.  No Lean
compilation was run, and no Schanuel work has begun.

#### Harish--Chandra analytic-intertwiner continuation

The direct analytic-intertwiner layer has now been extended through `CommutatorAdjointHolds`,
`PCDesc`, and `LogNormEstimates`.  The first turns Casimir generator bounds into factorial Lie-word
bounds and then into a convergent local orbit series using a genuine local matrix logarithm; left
translation gives global analytic vectors.  The second performs the central-cover descent with an
explicit parity twist, local continuous square-root lifts of the determinant, transfer of
irreducibility and K-finiteness, and the precise one-parameter trace correction.  The third proves
that two invariant positive Hermitian realizations of an irreducible admissible GK module differ
by a positive scalar, using highest weights, adjoint raising/lowering, finite-dimensional
projection, weight propagation, and algebraic irreducibility.

These mechanisms close the direct files but not yet all their imported suppliers.  Therefore
`HarishChandraModules` and `discreteSeriesCoverExists` remain `M`; the current package counts stay
35 and 40.  This is a source audit only: no Lean compilation was run, and no Schanuel work has
begun.

#### Lowest-K-type Schur/interface continuation

The direct `BridgeCSchur` layer is complete.  Continuous functional calculus plus irreducibility
forces every commuting self-adjoint bounded operator to be scalar; real/imaginary decomposition
handles arbitrary bounded operators.  A closed-graph coefficient map into `L2` then yields exact
formal-degree orthogonality, while polar normalization of a nonzero mixed operator would produce a
unitary intertwiner and hence proves orthogonality for inequivalent irreducibles.

Its modular-character supplier is also complete: compact-ball invariance settles the maximal
compact subgroup, the signature involution settles Hermitian exponentials, and polar decomposition
settles all of `U(p,q)`.  `RelevantZeroGramTerms` has been checked as a specification file: it
collects the representation, lowest-K-type, Bessel, quotient-measure, cell, kernel, amplifier, and
local-Bessel interfaces; the only nontrivial local construction beyond a rank arithmetic lemma is
an explicit `smoothTransition` cutoff.  All three files are placeholder-free.  Their remaining
project-local import closures are still open, so neither Harish--Chandra package field is promoted;
counts stay 35 and 40.  No Lean compilation was run, and no Schanuel work has begun.

#### RelevantZeroGramTerms direct import audit

All six direct imports are now classified.  `Point`, `DataS`, `StatementDS`, and `StatementRP` are
definition/specification layers; their named formal-degree and radial-part propositions are not
proofs.  `InstMeasurableSpaceUJ` genuinely installs local compactness, Borel/second-countable, and
Haar infrastructure, while leaving unimodularity and growth as propositions.  The local-ring file
proves two root-of-unity coefficient-extension lemmas, but places the advertised rho-determinant
equalities among the assumptions of the master `D7` record.  They therefore cannot close an
arithmetic dependency by themselves.  Placeholder scans are clean, but the transitive construction
suppliers remain open; the two Harish--Chandra fields stay `M`, with counts 35 and 40.  No Lean
compilation was run, and no Schanuel work has begun.

#### FinalF geometric suppliers

The Hilbert--Schmidt-ball, Cartan-derivative, near-identity Frobenius, and volume-growth branches are
now transitively complete.  They establish compact norm balls and compact-factor invariance, complex
direction decomposition, right-derivative extension/linearity, determinant-one pseudo-unitary left
multiplication, finite ball mass, and the `R^(2*n^2)` Haar-volume bound via a fibrewise Fubini
comparison with additive Haar measure.  The 1,067-line terminal growth file imports only Mathlib;
the full branch is placeholder-free.  Five other `FinalF` suppliers remain, so no field is promoted:
the Harish--Chandra entries stay `M`, counts stay 35 and 40, no Lean compilation was run, and no
Schanuel work has begun.

#### RealPlace FinalF transitive closure

All remaining `FinalF` suppliers are complete.  Continuous functional calculus constructs the
unique continuous pseudo-unitary polar decomposition; second-derivative symmetry yields the
complexified Lie commutator; compact support plus Frobenius bounds legitimizes differentiation under
Haar integration; and explicit polynomial derivative/multiplication computations establish the
commuting Fock `gl` actions, Casimir relation, and Fischer adjointness.  The final continuation is
placeholder-free and all project-local imports of `FinalF` are now reconciled.  Other
`LowestKTypeMultiplicity` imports remain open, so the two Harish--Chandra fields stay `M`, counts
stay 35 and 40, no Lean compilation was run, and no Schanuel work has begun.

#### PlaceDegreeData direct classification

`PlaceDegreeData.lean` is fully read and placeholder-free, but it is entirely a definition and
proposition-signature layer.  It names the local formula, positivity, decay, integrability,
projector, Hodge--Tate, point-count, word-count, and family implications without proving them.
Several imported arithmetic/automorphic data suppliers remain unaudited, so this direct-file check
does not close the dependency.  The Harish--Chandra fields stay `M`, counts stay 35 and 40, no Lean
compilation was run, and no Schanuel work has begun.

#### PlaceDegreeData near-interface imports

`StatementMass`, `GlobAut`, `SArith`, `DstarEq`, and `ParConsts` are fully read and placeholder-free.
They define the mass, adelic automorphic, arithmetic splitting, local/global tie, and uniform-family
parameter contracts; the advertised formulas and existence properties occur as propositions or
structure fields, not proofs.  Their deeper construction suppliers remain open, so this is an
interface classification rather than a dependency closure.  The Harish--Chandra fields stay `M`,
counts stay 35 and 40, no Lean compilation was run, and no Schanuel work has begun.

#### BesselShellMomentBounds direct classification

The complete 2,776-line file is read and placeholder-free.  It genuinely proves the real
interlacing sign condition, local/global Bessel weight factorization, arithmetic product
compensation, iterative finite-support derivative expansion, Hilbert--Schmidt norm transfer,
majorant geometry and measurability, probability normalization, shell moment/energy/tail
aggregation, and the final implication from named open hypotheses to the Bessel shell package.
The `64` contribution is tracked exactly as an additive exponent `6`.

This does not discharge the named open inputs (`JMeas`, `ExFam`, shell smoothness and measurability,
lowest-K transfer, one-step moment/energy estimates, or the fields of
`BesselShellOpenHypotheses`).  The five imported suppliers also remain to be reconciled.  Therefore
the Harish--Chandra fields stay `M`, counts stay 35 and 40, no Lean compilation was run, and no
Schanuel work has begun.

#### FormalDegreeBessel FinalG transitive closure

The full `FinalG` branch is read and placeholder-free, through `StatementG`, `GBasic`, Weyl
normalization, group factorization, reverse Cauchy--Schwarz, and spectral Gram nonnegativity; its
terminal `Complexify` dependency was already closed.  The advertised pseudo-unitary group facts,
minor invariance/factorization, reverse inequality, Gram determinant identity, and `Gf >= 0` are
actual proofs rather than fields.  This closes one `BesselShellMomentBounds` supplier, but the other
suppliers remain open, so fields and counts are unchanged (35/40); no Lean compilation was run and
no Schanuel work has begun.

#### OnePlaceEstimates direct classification

The complete file is read and placeholder-free.  Its many Bessel, formal-degree, Pieri, shell,
grid, admissibility, family, and uniform names are proposition definitions; the file proves only
specialization adapters, an explicit grid-center choice, grid-word admissibility arithmetic, and
small identities.  Several construction imports remain open, so this is a semantic classification,
not a transitive closure.  Counts remain 35/40; no Lean compilation was run and no Schanuel work has
begun.

#### Rotated-weight / FramesPt transitive closure

The `RootMeasBig`, `FramesTor`, `BigCellConjI`, `FramesPt`, and `RotatedWeightedBound` chain is fully
read and placeholder-free, terminating at the already classified zero-Gram interface.  It genuinely
proves the phase-conjugation invariance of stabilizers, big cells, point weights, leading-minor norm
squares, and `Gpt`; the final rotated bounds are proposition definitions later supplied by the
Bessel-shell proof.  This closes that direct branch without changing fields or counts (35/40); no
Lean compilation was run and no Schanuel work has begun.

#### AlgebraicIdentityHigherDegree direct proof branch

The complete direct branch through `BlockMinorSumCounterexample`,
`IntegrableOnIoiTruncatedPowerMoment`, `CircleIntegralInvSubEqZeroOfOutside`, and the shared
`UnipotentStabiliserCharacterisation` vocabulary is read and placeholder-free.  The vocabulary file
only defines proposition contracts.  The implementation files actually prove number-field
separation and block-minor `64`-power counting, abstract moment/operator iteration, complex radial
cutoff integration and Fourier control, unitriangular leading-minor invariance and orbit integrality,
Gram--Schmidt/majorant geometry, integral formal-degree ratio bounds, and the paired-product estimates
behind the `64e sqrt(k) b^3` and `16e b^2` operator bounds.

The top algebraic-identity and normalization files are export/alias layers rather than additional
proofs.  This closes the direct branch but not all remaining suppliers of
`LowestKTypeMultiplicity`; the Harish--Chandra fields remain `M`, counts remain 35 and 40, no Lean
compilation was run, and no Schanuel work has begun.

#### RankBoundMonotoneInDimension direct classification

The complete file is read and placeholder-free.  Its target rank monotonicity statement is a short
division monotonicity proof, while the surrounding integration module genuinely proves extensive
rank/signature, theta-lift, two-adic host, CM/Frobenius, Hermitian signature, Fock-action, lattice-
scale, finite-place normalization, and highest-weight bridge facts.  The terminal principal-datum
result remains conditional on `DiffKPrincipal` and `CcNorm`.

Its eleven direct imports are not yet reconciled, so no transitive closure or package-field promotion
is claimed.  The Harish--Chandra fields remain `M`, counts remain 35 and 40, no Lean compilation was
run, and no Schanuel work has begun.

#### RankBound direct-import layer

All eleven immediate imports are read and placeholder-free.  `DataParams₂` and graded-Weyl
`StatementE` are specification layers; the theta-lift, Frobenius-host, Harder--Narasimhan,
graded-Weyl, and Satake files are high-fanout aggregators.  The Satake aggregator also contains real
proofs of double-coset/Hecke, standard-stabilizer, signature-transport, and dual-Weyl action facts.
`FrameCyclicGenerator` and `HostCls` contain genuine cyclic-frame, prime-class, Jacobi-symbol, and
parity proofs.

The cyclic-frame direct suppliers are also read, including the proof that the host quotient has
cardinality and generator order `2^e`; its `TowerFieldFoundations` dependency remains open.  The
other aggregation closures are likewise still open.  Fields remain `M`, counts remain 35/40, no
Lean compilation was run, and no Schanuel work has begun.

#### Tame-inertia field branch below the cyclic frame

The field-side chain through `TowerFieldFoundations`, explicit splitting-field/Galois construction,
complex conjugation, the prime-two decomposition calculation, and odd-prime inertia/Frobenius is
fully read and placeholder-free.  It genuinely proves the layer degree and CM structure; the exact
prime-two invariants `e = 2^(n-1), f = 2, g = 2`; the decomposition/inertia subgroup models; and the
odd-prime Frobenius coordinates via Jacobi symbols.

The `FinalGroup` side, `InvLength`/`NormalOrderTwoCentral`, and two imported Lemmata aggregators are
not yet reconciled.  Therefore the cyclic-frame closure remains open, fields remain `M`, counts stay
35/40, no Lean compilation was run, and no Schanuel work has begun.

#### FinalGroup transitive branch

The complete `FinalGroup` branch is now read and placeholder-free.  Its suppliers genuinely prove
the exact two-adic unit orders; mod-4/mod-8 sign separation; cyclicity after quotienting by `-1`;
the decomposition, genus, generator, `GG`, and `GamE` models; the exact size-eight square-class
quotient via three quadratic/sign characters; the central-extension and commutator rank bounds;
and the normal-order-two, twist, coinvariant, and P-group consequences.  `InvLength` is only the
short proposition definition used by the already read arithmetic implementation.

This closes the group side of `TowerFieldFoundations`, not the full cyclic-frame transitive
closure: two external Lemmata aggregation imports remain to be unfolded.  The Harish--Chandra
fields remain `M`, counts remain 35/40, no Lean compilation was run, and no Schanuel work has begun.

#### Cyclic-frame tower closure

The two remaining Lemmata imports are now fully read and placeholder-free.  They are terminal
Mathlib-only proofs: one lifts `x^2 = x+c` to the ring of integers; the other uses the integral
element `(1+x)/2`, a stable prime above two, and primality to exclude an automorphism sending `x`
to `-x` when `x^2 = 8c+1`.  Their concrete calls in `DecompositionSubgroupIndex` are verified.

Consequently the complete field-plus-group dependency chain under `TowerFieldFoundations`, and
the cyclic-frame supplier below `CoprimeTwoPow`, is transitively source-accounted for.  No final
package field is promoted by this local closure: fields remain `M`, counts stay 35/40, no Lean
compilation was run, and no Schanuel work has begun.

#### FinalThetaLiftAMFKIndep direct layer

All nine direct proof files, the top export, and their local statement vocabulary are read and
placeholder-free.  They establish weighted orbit sums, double-coset representative independence,
isometric lattice transport and class representatives, finite-field Plancherel and Gauss identities,
and the nonzero-spectrum/effective-subspace swaps for `AB`, `BA`, and adjoints.  The directly used
`IsomAct` proof is also source-accounted for.

The branch is not transitively closed: the Hermitian-lattice `FinalNeighbourConstruct` aggregator
used for definite class representatives still has a large supplier set.  Fields remain `M`, counts
stay 35/40, no Lean compilation was run, and no Schanuel work has begun.

#### Hermitian-lattice closure progress

Twenty-one of the thirty direct `FinalNeighbourConstruct` suppliers are read.  They provide the
dual/local/genus infrastructure, theta and automorphism finiteness, trace-to-Euclidean realization,
Minkowski short-vector control, genus-wide scaling, majorizing lattices, and the residue-field
neighbour argument preserving unimodularity.  The distinction between actual proofs and the small
assembly/interface files has been recorded.

Nine substantial direct suppliers plus a few terminal external imports remain, so no transitive
closure or field promotion is claimed.  Fields remain `M`, counts stay 35/40, no Lean compilation
was run, and no Schanuel work has begun.

#### Hermitian-lattice closure at 25/30

Four more direct suppliers are fully read and clean.  They give the coercive Gaussian proof of
theta summability, the projective-coordinate proof that Hermitian duals are lattices with double
duality, the finite local-length and relative-index calculus, and the determinant/discriminant
argument furnishing a genus-wide covolume bound.

The five remaining direct files are `ClassSetAssembly`, `MajDual`, `GenusCovol`,
`NeighbourConstruct`, and `UnimodUnramUnique`; small external terminal imports will then be
reconciled.  Fields remain `M`, counts stay 35/40, no Lean compilation was run, and no Schanuel
work has begun.

#### `PlaceDegreeData` interface closure

The remaining theta-lift/lattice interface tail under `StatementMass` is now fully read and
placeholder-free.  It consists entirely of proposition specifications for lattice duality,
theta/Poisson transformation, class-representative independence, Gram determinants, and related
finite Weil/Gauss machinery.  With `ParConsts` closed, this completes the transitive supplier
boundary of `PlaceDegreeData`.  It does not discharge any missing Harish--Chandra package field;
fields remain `M`, counts remain 35/40, no Lean compilation was run, and no Schanuel work has begun.

#### `ParConsts` / one-place / Bessel-shell closure

The full remaining local-data construction frontier under `ParConsts` is read and placeholder-free,
including theta/Fock data, local indices, normalization constants, error cases, level data,
local-to-global kernels, and genus/measure interfaces.  This closes the outstanding transitive
suppliers of `OnePlaceEstimates`.  Since `FinalG`, `RankBoundMonotoneInDimension`, the rotated-weight
chain, and `AlgebraicIdentityHigherDegree` were already closed, the complete direct-import boundary
of `BesselShellMomentBounds` is now reconciled as well.

No package field changes status: these files either prove intermediate Bessel-shell machinery or
package deeper analytic statements as proposition fields.  The Harish--Chandra fields remain `M`,
counts remain 35/40, no Lean compilation was run, and no Schanuel work has begun.

#### Hermitian direct layer and external analytic closures

All 30 direct suppliers of `FinalNeighbourConstruct` are now read and placeholder-free.  The last
five supply the finite class-set reconstruction, codifferent/trace-dual computation, genus covolume
invariance, explicit neighbour lattice, and unramified local Hermitian uniqueness.  The external
`LatticeTheta` branch is transitively closed through its torus/fundamental-domain helpers to Mathlib.
The external `MinkowskiIIUpper` branch is likewise transitively closed through partial-box volume,
successive-minima realization, adapted integral bases, Haar normalization, and its imported
Newton-series side modules to Mathlib.

This closes the newly exposed external dependencies under the Hermitian direct layer.  It does not
by itself promote a final Harish--Chandra package field: the enclosing theta-lift aggregation path
must still be reconciled end to end.  Fields therefore remain `M`, counts remain 35/40, no Lean
compilation was run, and no Schanuel work has begun.

#### Lowest-K-type source closure and concrete Harish--Chandra inputs

The complete UTF-8-aware transitive closure below `LowestKTypeMultiplicity` contains the root plus
577 other `Formalism` files (578 total and 106,599 newline-counted lines), as well as 33 local
support files under `Development`/`Lemmata`/`ReciprocityTheory`, for 611 local files altogether.
It has no unresolved local imports or placeholders.  All eight direct branches are now
source-accounted for.  This namespace-explicit count supersedes the ambiguous earlier estimates; it
is not a Lean compilation result.

The seven assumptions abstracted by `HcMultDSOfAll` are also all realized by adjacent proof files:
compact projection gives smooth density; differentiated convolution gives the Lie calculus;
trace-dual basis algebra gives Casimir invariance; a shifted dense-range Schur argument gives the
Casimir scalar; signed energy bounds control noncompact generators; finite-dimensional spectral
decomposition controls compact generators; an exponential chart gives small-motion control; and
Schur orthogonality plus a positive-measure neighbourhood forces finite dimensionality.  The
assembler `KFinSmooth.lean` applies all seven results to obtain `hcMultDS`, `hcAdmDS`, and the two
K-finite smoothness theorems without assumptions.

The separate `ExpansionFromLemmaB` supplier of `HcMultDSOfAll` is still being reconciled, so the two
Harish--Chandra final-package fields remain `M`; counts remain 35/40.  No Lean compilation was run,
and no Schanuel work has begun.

#### Harish--Chandra fields promoted after full import closure

The remaining import-only boundary is now closed.  `BridgeCSB` proves the global nilpotent
exponential chart, triangular-shear invariance of Lebesgue measure, and the resulting Haar measure
comparison.  Together with the other 60 newly audited files, the complete
`ExpansionFromLemmaB` closure contains 664 project-local files, has zero unresolved local imports,
and has zero `sorry`/`admit` placeholders.  Its 61-file difference from the 611-file
`LowestKTypeMultiplicity` closure is exactly 57 `Formalism` files plus four support files.

The promotion does not rely on the unused branch supplying a proof term: no declaration from
`ExpansionFromLemmaB` occurs in `HcMultDSOfAll`'s theorem bodies.  Rather, closing it removes the
last unreconciled import boundary.  The active proof path is explicit: `KFinSmooth.lean` constructs
`hcMultDS`, `hcAdmDS`, and the two smoothness interfaces from proved `c0`--`c7` inputs;
`print_harishChandraModules` assembles the audited Harish--Chandra clauses and analyticity; and
`coverExists_of` combines the audited `DSExists` with that Harish--Chandra theorem.

Accordingly `harishChandraModules` and `discreteSeriesCoverExists` are `A` in both
`published_results_first` and `published_results_eigen`.  Their unresolved counts are now 33 and
38 respectively.  No Lean compilation was run, and no Schanuel work has begun.

#### `discreteSeriesCover` active frontier

The field is supplied by `CompanionTheory.RgExh.discreteSeriesCover`, not by the already promoted
cover-existence theorem.  It derives a complete cover classification from `DSExhaust`, whose four
inputs are Hecke/infinitesimal-character translation, matrix-coefficient decay, far-regular
exhaustion, and finite-length/simple-distinctness.  The immediate local subtree contains 55 files
and 4,220 lines with no placeholder matches.

The Hecke path and the local Hilbert--Schmidt decay core are substantive: generalized central
characters are transported through tensor and quotient steps, simplicity is reflected through
Bezout decompositions of generalized eigenspaces, and root-line ODE estimates bootstrap a negative
weighted L2 bound to the required decay by parabolic Fubini and finite K-type domination.  All 55
local files have now been read individually.  The far-regular and finite-length assemblers consume
an external boundary of 94 unique non-Mathlib project modules; 69 selected `StableLattices`
modules account for 8,158 lines, while 25 modules are support or already-audited-path overlaps
awaiting exact reconciliation.  Therefore only the external supplier boundary remains open.
`discreteSeriesCover` remains `M` in both packages and counts remain 33/38.  No Lean compilation
was run, and no Schanuel work has begun.

The first external supplier batch is now closed locally: fourteen Hecke/Capelli statement bridges
and their fourteen implementations, 2,279 lines in total, have been read and contain no
`sorry`/`admit`/`axiom` matches.  The implementations establish the Capelli and quantum-determinant
identities, forward/backward character transport, nonvanishing, Casimir scalarity, and the
Cayley--Hamilton annihilator used to remove extraneous generalized eigenspaces.  Five imported
lower real-place/Capelli modules still have to be reconciled with prior closure evidence.  Hence
the field remains `M`, counts remain 33/38, no Lean compilation was run, and no Schanuel work has
begun.

The geometry/decay supplier batch is also closed at its own level: fifteen statement bridges and
fifteen implementations, 3,313 lines total, have been read with no placeholder or axiom matches.
They establish parabolic Haar/Fubini disintegration, the graded one-parameter line and modular
weight, finite parabolic coverage of the large-norm region, exponential contraction of nilpotent
directions, left/right differential recursions, and the smooth L2 coefficient embedding.  Their
lower spectral-gap, finite-net, Iwasawa, Capelli, and analytic imports remain to be reconciled, so
`discreteSeriesCover` remains `M`, counts remain 33/38, no Lean compilation was run, and no
Schanuel work has begun.

The Jacquet/filtration supplier audit has begun: eleven files and 2,868 lines are complete with no
placeholder or axiom matches.  They prove filtration shifts under nilpotent roots, arbitrary-depth
descent by monic annihilators, tensor-step generalized-eigenspace decomposition, coefficient-family
stability, label transport, and the numerical far-regular contradiction.  The largest Jacquet
initial/degree/transport files and several lower suppliers remain open.  The field therefore stays
`M`, counts stay 33/38, no Lean compilation was run, and no Schanuel work has begun.

This count now includes the full `EvaluationLiftDegreeZero` proof: degree-zero evaluation is
identified explicitly, while higher-degree acyclicity is proved on a filtered tensor free cover
and descended by induction through its kernel.  It is not an assumed quasi-isomorphism.

`JacquetInitial` is now complete at file level.  A fresh reconstruction of the active import set
shows 41 of the 69 selected direct `StableLattices` modules audited and 28 remaining; the previously
reported informal remainder 38 failed to subtract the ten newly audited direct modules (the
eleven-file batch also contained one statement implementation).  The 950-line main file and its
134-line `HasCharSub` and 106-line quantum-determinant transport helpers are free of
`sorry`/`admit`/`axiom` matches.

The proof builds a nonzero dual Jacquet quotient using strict filtration descent under negative
roots, descends the common stabilizer action to that quotient, and transfers full Capelli
nilpotence to the product of three Levi-block determinants modulo the upper-block ideal.  Integral,
commuting determinant coefficients yield a joint eigenvector; polynomial factor allocation labels
the roots by blocks and the next coefficient identifies the trace.  A minimal-degree monic
annihilator plus the filtration eigenvalue estimate proves the required strict real-part bound,
which an explicit grading identity converts to negative label degree.  Thus `Start1` is constructed
rather than assumed.  The useful proof pattern is quotient eigenvector extraction followed by only
the necessary congruence lifts, coupled with minimal-annihilator degree descent instead of a
semisimplicity hypothesis.  Lower imports and the `JacquetDegree`/`JacquetTransport` modules remain
open, so `discreteSeriesCover` stays `M`, counts stay 33/38, no Lean compilation was run, and no
Schanuel work has begun.

`JacquetDegree` and its 160-line `QdetSub` supplier are now fully audited (839 lines total), again
with no placeholders or axioms.  The direct `StableLattices` count is 42/69, leaving 27.  The proof
defines the maximal representation-stable submodule whose vectors admit annihilating polynomials
with every root in `Re z < c`.  Positive grading weights preserve this condition by shifted
functional calculus; the initial Jacquet upper-root relations supply the opposite weights.  A
matrix-unit expansion and an infimum/supremum closure argument then recover full stability.

If that spectral submodule filled the growth-dual space while `F.N c` were not top, the ideal of
polynomials carrying a witness into `F.N c` would yield a root on or to the right of the boundary.
Dual-annihilator separation constructs a quotient functional detecting it, contradicting any good
annihilator.  The block determinant eigenrelations are converted to the grading eigenvalue by an
explicit next-coefficient calculation: nonidentity determinant permutations lose at least two
degrees, leaving the trace correction in the subleading term.  `Start1` then contradicts maximality
unless `F.N c = top`, proving `Degree`.  `JacquetTransport` and lower suppliers remain open, so the
field stays `M`, counts stay 33/38, no Lean compilation was run, and no Schanuel work has begun.

`JacquetTransport` is now closed at file level together with its complete statement/implementation
boundary: ten files and 1,055 lines, with no placeholders or axioms.  This brings the selected
direct-module audit to 43/69 and leaves 26.  The proof transports generalized Capelli data through
duals and nested subquotients, raises one tensor parameter on a maximal active Levi block, and uses
the block determinant formula to identify the resulting global character.  A coordinate-pullback
intersection supplies the proper old subspace to which `Start1` applies; dual extension rules out
the degenerate case, while grading-adapted tensor coordinates provide a nonzero raised component.
Equality of the raised product polynomials isolates the changed entries and shows that the final
label change is a swap of equal parameters.

The transitive common-kernel implementation contributes a useful finite-reduction theorem: a
commuting, pointwise locally nilpotent operator polynomial of degree below `l` has a nonzero common
kernel vector after enforcing the kernel at only `l` scalar samples; dual separation and polynomial
interpolation extend this to every parameter.  Quantum determinant anti-homomorphism is handled in
the opposite algebra, so no semisimplicity or exact eigenvector lift is assumed.  Wider lower
suppliers and 26 direct modules remain open; `discreteSeriesCover` stays `M`, counts stay 33/38, no
Lean compilation was run, and no Schanuel work has begun.

The line-chain and good-path endpoints are now audited: `IntegrableOfLtTop` and
`GoodPathReplicate`, 741 lines total, are placeholder-free.  The direct count is 45/69, leaving 24.
The first file proves a weighted energy estimate for a forced scalar ODE, treats both signs of the
spectral gap, iterates the estimate through a finite triangular chain, and explicitly converts
between real integrals and `ENNReal` `lintegral`s.  This supplies `LineChain` without an assumed
decay lemma.

The second file constructs `PathExists` quantitatively.  Uniform positive gaps over finite
coordinate and subset-sum data are preserved by a small generic perturbation; a large scale and
natural-number floors then produce integer translation lengths with linear separation, far-label
inequalities, and controlled size.  Sorting the endpoints and concatenating repeated coordinate
blocks proves the whole path is good and reaches exactly that endpoint.  The transferable pattern
is perturb, scale, round, and order, with every rounding error absorbed by a previously certified
gap.  Twenty-four direct modules and their lower closure remain, so `discreteSeriesCover` stays
`M`, counts stay 33/38, no Lean compilation was run, and no Schanuel work has begun.

The K-highest-weight/algebraic-uniqueness batch is now complete at its selected level: six direct
modules plus four substantive suppliers, 1,877 lines in total, all placeholder-free.  The direct
count is 51/69, leaving 18.  A common highest vector is obtained by restricting commuting diagonal
operators to successive eigenspaces and maximizing a linear functional on the finite joint weight
spectrum.  Finite-dimensional orthogonality makes root strings nilpotent; norm recursions then
realize weight transpositions and arbitrary sign-preserving permutations.

Integral weights turn the lowest-K-type norm into a natural-number minimization.  Root-cone norm
rigidity forces both the cone correction and any renumbering permutation to vanish, proving data
uniqueness.  All representation-theoretic properties used downstream are transported explicitly
through an intertwining linear equivalence.  Finally, two simple modules with the same minimal
highest weight are embedded in a direct sum: the cyclic submodule generated by the paired vectors
has bijective coordinate projections by multiplicity one and simplicity, so it is the graph of an
intertwining isomorphism.  Lower compact-Casimir/permutation suppliers and 18 direct modules remain;
`discreteSeriesCover` stays `M`, counts stay 33/38, no Lean compilation was run, and no Schanuel
work has begun.

The scalar-character/simple-distinctness batch is complete at its selected boundary: seven direct
files plus three substantive helpers and one import aggregator, 966 lines in all, with no
placeholders or axioms.  The direct audit is 58/69, leaving 11.  A commuting endomorphism becomes
scalar by finding an eigenvector in a finite-dimensional highest-weight span and using
irreducibility of its invariant eigenspace kernel.  Factoring the resulting monic scalar quantum
determinant reconstructs the Capelli parameter tuple.

For a generalized character, the determinant is expanded into generator words with explicit
algebraic adjoints.  Centrality makes the adjoint commute, so a norm identity collapses `A^k y=0`
to `Ay=0`; separating smooth-L2 maps transfer this result back from the right-regular model.  A
nonzero intertwiner from a simple source is injective, and its range inherits a unitary structure.
Local finiteness and integral weights persist through tensor/submodule path steps, while a path
induction forces parameter distinctness.

The final assembly maps a finite set of algebraic data injectively into an equally sized endpoint
set; finite cardinality makes the map surjective and closes the representation classification by
isomorphism and data uniqueness.  Deeper trace/Gelfand and analytic imports plus 11 direct modules
remain open.  `discreteSeriesCover` stays `M`, counts stay 33/38, no Lean compilation was run, and
no Schanuel work has begun.

The selected direct `StableLattices` boundary is now 69/69 after reading
`ContinuousUnitsRenSymm`, `PathEndEqAddNat`, and `ImportsExtraMore`.  Reindexing is implemented as
a continuous group equivalence; Haar uniqueness then transports L2 matrix coefficients and hence
the square-integrable irreducible representation, while K-types and highest weights are transported
algebraically.  The path endpoint is exactly the initial character plus a natural multiplicity
vector.  The last file is import-only.

This does not promote the field: the adapter implementations, trace/Gelfand suppliers, and the
five imported roots exposed by the aggregator still need theorem-level closure reconciliation.
Textual import traversal proved too broad and was terminated at fixed time limits.  Lean-level
constant traversal was deliberately deferred because only about 2.0GB physical memory was free
and no relevant olean cache existed.  `discreteSeriesCover` therefore remains `M`, counts remain
33/38, no Lean compilation was run, and no Schanuel work has begun.

The immediate Koszul/creation implementation boundary behind `InjUOfInjR` is now closed: 12 files,
1,439 lines, all placeholder/axiom-clean.  A finite-dimensional lowering-image span and its
orthogonal complement select a highest preimage with unchanged boundary.  Root-height sorting
makes all commutator corrections triangular in an ordered creation product.  The remaining
boundary--Levi commutation is reduced to a universal CAR identity in an arbitrary ring, where the
linear and cubic commutator sums cancel explicitly.  This removes those statement adapters from
the open lower boundary, but trace/Gelfand, the import-only aggregator roots, and the actual theorem
constant closure remain unreconciled.  The field stays `M`; counts remain 33/38; no Lean compilation
or Schanuel work has begun.

The selected trace/Gelfand reconstruction boundary is also now closed at 15 files and 971 clean
lines.  Quantum-minor polynomiality, the qdet finite-difference formula, and a truncated comatrix
telescoping identity give a Newton recurrence for trace elements.  Testing against every algebraic
dual and extracting the first coefficient above the remainder degree isolates each new trace
eigenvalue.  An independent adjugate/rank-one determinant computation proves the scalar recurrence
is exactly the Gelfand-value recurrence.  Conversely, bounded degree, monicity, and recurrence
uniqueness recover the Capelli polynomial from all trace values.  This supplies a reusable
finite-moment/characteristic-polynomial reconstruction mechanism.  Deeper uniqueness suppliers,
the remaining aggregator roots, and the actual theorem constant closure are still open; the field
stays `M`, counts remain 33/38, and neither Lean compilation nor Schanuel work has begun.

The two deeper recurrence suppliers add four clean files and 315 lines.  A finite geometric-series
matrix identity gives the scalar truncated Perelomov--Popov remainder with degree at most `m`.
Polynomial uniqueness is certified by the single coefficient in degree `d+N`: it factors as
`(d-(m+1))*leadingCoeff(f)`, and `d≤m<N` forces the leading coefficient to vanish.  Thus the
selected trace/Gelfand chain totals 1,286 clean lines; only foundational/overlap dependencies and
the broader theorem constant closure remain open.  The field stays `M`; no compilation or
Schanuel work has begun.

The `ThirdArithmeticHolds` root exposed by `ImportsExtraMore` is now closed at its selected
implementation boundary.  Its thirteen reexported real-place implementations have all been read;
the newly reconciled portion is 1,430 lines and is placeholder/axiom-clean.  The audit also chased
the apparent `CasComm` adapter to the actual 54-line `CasimirCommutation` cancellation proof.
Highest-weight diagonal recursion is closed by an explicit upper-triangular matrix and
Cayley--Hamilton; quantum-minor alternating relations yield qdet centrality; and a twisted-action
stable-submodule construction propagates the characteristic identity from a highest vector to the
generated representation.  Four other `ImportsExtraMore` roots and actual theorem-constant
closure remain, so `discreteSeriesCover` stays `M`, counts stay 33/38, and neither Lean compilation
nor Schanuel work has begun.

The Capelli-coefficient root exposed by `ImportsExtraMore` is also closed along its actual local
proof boundary: six newly reconciled files total 1,002 clean lines, while all remaining substantive
real-place suppliers were closed earlier.  The chain constructs the smooth-vector Lie module by
differentiating a unitary representation, proves the matrix-unit bracket and adjoint relations,
reduces operator-valued coefficient smoothness to a finite basis, lifts generator compatibility to
the free algebra, and expands qdet to identify the Capelli operator with the derived action.  Three
aggregator roots and actual theorem-constant closure remain; `discreteSeriesCover` therefore stays
`M`, counts stay 33/38, with no Lean compilation or Schanuel work begun.

`DSInfCharCap`, the third `ImportsExtraMore` root, is now classified without overclaiming it: the
47-line root defines the desired infinitesimal-character equality as a proposition but does not
prove it.  Its newly read `UpqRep` and `PhMeasCore` suppliers bring the batch to 499 clean lines;
they construct pseudo-unitary topological/Haar infrastructure and define the remaining representation
contracts.  Since this is a specification boundary, it does not promote any field.  Two aggregator
roots and actual theorem-constant closure remain; `discreteSeriesCover` stays `M`, counts stay
33/38, with no Lean compilation or Schanuel work begun.

The last two `ImportsExtraMore` roots are now classified in a 574-line clean batch.
`DiscreteSpectrumKFiniteDecomposition` is a proposition-contract file, while its vocabulary
supplier `PosPartUnitaryMul` really proves standard-representation irreducibility, positive-square-
root uniqueness, and unitary-left invariance of the polar positive part.  `MapQdetEtr` proves qdet
and trace-element naturality under arbitrary complex algebra homomorphisms, enabling universal
noncommutative identities to be transported into representations.  Hence all five aggregator roots
are locally reconciled.  Actual theorem-constant closure and the final RH completeness audit remain;
`discreteSeriesCover` stays `M`, counts stay 33/38, with no Lean compilation or Schanuel work begun.

The exact-constant audit path has been validated but not completed.  The supplied `AuditDeps.lean`
uses Lean's `transitivelyUsedConstants`, but `Main.olean` is absent.  All nine cached dependencies
now have metadata restored at their manifest revisions with zero tracked source differences.
Nevertheless, two controlled Lake attempts spent over seven minutes in task-graph construction
without launching Lean, and the original 14-part archive contains no build artifacts.  Temporary
merged archive copies were removed.  Thus no compiled closure is claimed: source audit continues,
the field stays `M`, counts stay 33/38, and Schanuel remains untouched.

The active `discreteSeriesCover` theorem body is now closed at source level.  Seven adapter and
classification-consequence files, 537 physical lines, show explicitly that the theorem is
`discreteSeriesCover_of dsExhaust`; the cover constructor derives parameter existence, K-types,
and same-parameter unitary equivalence from the audited classification consequences.  Its only
larger dependencies are the already closed Harish--Chandra and lowest-K-type branches.  Thus no
new mathematical source branch remains, but the field stays `M` pending the unavailable compiled
`transitivelyUsedConstants` result (or an exact declaration-level replacement).  Counts stay
33/38, no Lean compilation is claimed, and Schanuel remains untouched.

The smaller adjacent field `published_results_eigen.discreteSeriesClassification` is now `A`.
Its active theorem is `discreteSeriesClassification_of dsExhaust`; `dsExhaust` was already closed,
and `classUsed` is built from the audited `DSExists`, `KTypesAbove`, and concrete `DSInfChar`
chains.  In particular, the infinitesimal-character input is the proved DSIC assembly over the
closed Capelli/Gelfand and StableLattices/Koszul branches, not the `DSInfCharCap` proposition
contract by itself.  The unresolved counts are therefore 33/37.  No Lean compilation is claimed,
and Schanuel remains untouched.


The Haar/product-neighbourhood/unimodularity interfaces add 387 clean lines. Haar measure and a
rational fundamental domain are constructed from the locally compact second-countable group. The
adelic product neighbourhood follows from continuous finite/infinite projections and exact
recombination. Right invariance is established via the modular character: a finite
involution-stable quotient compares an arbitrary element to a compact congruence-subgroup
element, where the modular character is one. This is not a bi-invariance assumption. The framed
involution and character-comparison suppliers below that construction remain to be audited;
`harishChandraFinite` stays `M`, counts stay 33/37, no Lean compilation is claimed, and Schanuel
remains untouched.

The four lower standard-parabolic/flag adapters and their implementations add 430 fully read clean
lines.  Explicit filtered column-span calculations prove both radical inclusions, monotonicity,
and containment in the flag stabiliser; no unsupported geometry remains at this boundary.  Exact
reconciliation now continues in the GL block-slice suppliers.  `harishChandraFinite` remains `M`;
counts stay 33/37, no compilation is claimed, and Schanuel remains untouched.

Four central GL block-slice implementations add 786 fully read clean lines.  They construct the
block embedding explicitly, prove it normalises the ambient radical, derive rational left
invariance, and transport each GL unipotent integral to a vanishing ambient constant term via the
audited shear formula.  Continuity, growth, K-finiteness, central-operator injectivity, and compact
representation suppliers remain to be reconciled exactly.  The field stays `M`; counts stay
33/37, no compilation is claimed, and Schanuel remains untouched.

Another 537 clean direct-supplier lines close block-embedding continuity, finite-level control,
K-finiteness, smoothness, finite evaluation separation, and compact-type finite-dimensionality.
The remaining exact GL slice work is now concentrated in growth estimates, central-operator
injectivity, and several small adapters.  `harishChandraFinite` remains `M`; counts stay 33/37, no
compilation is claimed, and Schanuel remains untouched.



### `greenSeriesSt` implementation tranche (2026-11-24)

The exact field path is `green_series_st_of_literature -> greenSeriesSt_of -> green_series`, whose
only hypothesis is the repository theorem `Stage1.PM.greenCuspidal`. The 284-line cusp-label
construction, the 332-line Green-series construction, and nine immediate implementation suppliers
(1,166 lines) have been read in full: 1,782 lines at this layer, with no placeholder or declared
axiom. The proof constructs a bijection between regular irreducible polynomials and finite-GL cusp
characters using compatible primitive roots, minimal polynomials, elliptic character values, and
central idempotents. It then factors each squarefree polynomial, forms the iterated
Harish--Chandra product, proves label injectivity by unique factorisation and Mackey orthogonality,
proves irreducibility from norm one, and obtains genericity and the exact dimension from the open
shuffle Whittaker term and the derivative-degree identity.

This is not yet a promotion: active lower interfaces for cusp-label classification,
Harish--Chandra restriction/reciprocity, central-idempotent completeness, and the shuffle and
derivative formulas still enter through statement adapters whose implementations must be
reconciled. `greenSeriesSt` therefore remains `M`; unresolved counts remain 33/37, no Lean
compilation is claimed, and Schanuel remains untouched.

The first adapter layer below this field has additionally been closed through 1,335 fully read
clean implementation lines, bringing the field's current inspected total to 3,117 lines. These
implement regularity via Frobenius order and minimal-polynomial degree, construct prescribed
elliptic characteristic polynomials by the left-regular representation, prove central-idempotent
orthogonality and completeness, identify idempotent trace with range dimension, construct and
decompose induced characters through the parabolic block map, prove Frobenius reciprocity by
finite-sum expansion, and derive the Mackey subset formula from explicit double-coset cells.
Class-function preservation and character pullback/product also reduce to direct conjugation,
pullback-representation, and tensor-product calculations. Every statement adapter met here has a
concrete implementation and the tranche is placeholder-clean. The remaining boundary is now the
lower central-idempotent, block-parabolic, double-coset/shuffle, reciprocity, and Green-label
classification foundation. Status stays `M`; counts stay 33/37, no compilation is claimed, and
Schanuel remains untouched.


### `flathFactorisation`: `locPI` moving/dictionary/definiteness/separation front end (2026-11-24)

The nine `locPI` front-end files add 1,013 clean, previously uncounted lines and raise this field's
inspected total from 10,758 to 11,771.  The moving and separated-moving theorems transport the
Cartan and separation packages across topological group equivalences.  The local dictionary splits
the place into the split general-linear model and the inert unitary model; the latter equips the
quadratic tensor product with its spectral norm before constructing the topological group
equivalence.  The definiteness theorem diagonalises the Hermitian form, chooses a sufficiently
large rational integer to make all archimedean diagonal entries positive, and uses a local square
root to preserve the original form at the selected finite place.

The 413-line separation proof is not merely an adapter.  It obtains a finite rational adelic class
cover from positive-definite unitary class-number finiteness, covers the compact finite level by
finitely many open cosets, and then chooses a second finite place outside the first one.  A compact
local bad set gives finitely many rational obstructions; a sufficiently small compact open subgroup
at the second place excludes every nonidentity obstruction.  This simultaneously proves finite
orbits, finite stabilisers, and the required separation property.  The final `stSepDefB` theorem is
the direct wrapper around that construction.

The tranche contains the four main implementations (572 lines), their four seven-line statement
adapters (28 lines), and `StabOfMemLevelOpen.lean` (413 lines).  Targeted scans find no `sorry`,
`admit`, declared `axiom`, `TODO`, or `FIXME`.  This is a front-end completion only: the
`unitary_class_set_finite`/Hermitian-lattice class-number supplier chain is still being audited, so
the `locPI` branch is not source-closed.  `flathFactorisation` remains `M`; counts remain 31/37, no
Lean compilation is claimed, and Schanuel remains untouched.

The active cusp-label existence/uniqueness layer adds 757 fully read clean lines, for 3,874 lines
currently inspected on `greenSeriesSt`. Exact declaration tracing through the 72-line aggregation
file excludes its unrelated Mackey/Whittaker imports and the unused `greenLab` branch. The active
implementations prove `Simple <-> IsIrr`, characterize central idempotents by their actions on all
simple representations, construct a cusp character from root-power sums with norm one and
vanishing proper radical sums, and prove label uniqueness by comparing the first `d` power sums on
regular elliptic elements. Newton identities identify the Frobenius-root multisets, so the two
minimal polynomials agree. The next frontier is now the ten finite-field character-formula
adapters used by the existence construction and the group-algebra separability input. Status
remains `M`; counts remain 33/37, no compilation is claimed, and Schanuel remains untouched.

Those eleven inputs are now closed through 953 fully read clean implementation lines, bringing the
`greenSeriesSt` total to 4,827 lines. The proof separates group-algebra elements using simple left
ideals, realizes traces as characters and zero-extends GL functions to all endomorphisms, proves
the Mobius-inverted root-power-sum function primitive by a contained/transverse/mixed subspace
decomposition, and proves it a virtual character by induction on dimension. Frobenius regularity
reduces its norm to one and positivity at identity selects the actual irreducible character.
Finite-field minpoly roots are identified with their Frobenius orbit, while standard unipotent
vanishing is conjugated to arbitrary block radicals to obtain cuspidality. The next active layer is
the lower Mobius inversion, inner-product, virtual-character, and unipotent/nilradical-bijection
implementations. Status remains `M`; counts remain 33/37, no compilation is claimed, and Schanuel
remains untouched.

Twelve implementations in that lower layer have now been read completely (1,292 clean lines), raising
the `greenSeriesSt` inspected total to 6,119 lines. They prove characteristic-polynomial factorization
across invariant subspaces, invariance under nilradical perturbation, exact reconstruction by the
Mobius-inverted `psi` sum, and the identity-value Gaussian-binomial formula. Transverse complements
are explicitly parameterized with constant fibre size equal to the nilradical cardinality; mixed terms
vanish by extending nilradical maps and translating the finite sum. The standard unipotent radical is
identified bijectively with `1 + nilRad`.

The same tranche proves the primitive inner-product reduction by nilradical averaging and
Frobenius-torus orthogonality, converts norm-one virtuality into a single signed irreducible constituent,
and establishes virtuality of root-power sums through Newton identities, Brauer lifting,
prime-regular splitting, and subgroup induction. The next active boundary consists of six clean
implementation files (443 lines): invariant-subspace Mobius recursion, roots of characteristic
polynomials under powers, exterior-power characters, Newton power sums, Brauer lifting, and
prime-power central induction closure. Status remains `M`; counts remain 33/37, no compilation is
claimed, and Schanuel remains untouched.

The six files at that boundary have now also been read in full (443 clean lines), taking the
field-specific inspected total to 6,562 lines. They implement dimension-stable invariant-subspace
recursion, roots of `charpoly (M^r)` as powered roots, exterior powers via compound matrices, the
multiset Newton identity, Brauer lifting through a monomial basis, and closure generation from
central-by-prime induced virtual characters. Their newly referenced lower character-theory suppliers
are not a new open frontier: they are exactly the Brauer-generation, monomial-basis, induction,
roots-of-unity, and endomorphism-recursion chain already fully audited for the now-`A`
`cuspidalMirabolic` field.

The final call site is exact: `green_series_st_of_literature` applies
`PositivityTheory.Prw.greenSeriesSt_of` to `Stage1.PM.greenCuspidal`, and the bridge body is precisely
`GlobalTheory.GreenSeries.green_series h`. Thus the source-level supplier and its active mathematical
descendant chain are closed under this ledger's stated criterion. `published_results_first.greenSeriesSt`
is promoted from `M` to `A`; unresolved counts are now 32/37. No Lean compilation is claimed, and
Schanuel remains untouched.

### `cuspTraceClass` implementation tranche (2026-11-24)

The exact field call is `cusp_trace_class_of_literature -> cuspTraceClass_of ->
cuspTraceClass_of_factorisation`, supplied by the concrete repository
`dixmierMalliavinFactorisation_holds` theorem and the already audited cusp rapid-decay result. The
factorisation root, decay-to-Hilbert--Schmidt proof, 113-line Dixmier--Malliavin proof, seven active
convolution/counting implementations, and trace-class composition theorem contribute 1,165 fully
read clean lines.

Rapid decay yields a uniform pointwise convolution bound, finite orthonormal-family estimates turn it
into a Hilbert--Schmidt bound, and differentiation is transferred to compactly supported test
functions while preserving level and cuspidality. Rational points meeting a translated compact set
are polynomially bounded using matrix-entry and minimal-polynomial heights; this overlap count gives
the quotient `L2` bound and the convolution growth estimate. Dixmier--Malliavin factorisation writes
every test function in the span of convolutions, and the representation convolution identity turns
each term into a product of two Hilbert--Schmidt operators, which is trace class.

The field remains `M`: the three arithmetic height-count suppliers, the local factorisation and
smooth-gluing inputs, and several measure/operator adapters newly exposed here still require
field-level source audit. Unresolved counts remain 32/37, no compilation is claimed, and Schanuel
remains untouched.

The next 991 clean lines are now checked, for 2,156 inspected lines on this field path. The three
height-count inputs are genuine proofs: coefficient vectors of bounded minimal-polynomial height form
a finite set with degree-bounded fibres; controlled denominator clearing reduces to algebraic
integers; infinite and finite places are bounded respectively by symmetric functions of conjugates
and a nonarchimedean product-of-linear-factors estimate. Adelic operator height bounds every matrix
entry at every place.

The local factorisation is likewise constructive. It applies a one-dimensional smoothing identity in
each Lie direction, controls the derivative series strongly enough to interchange sum and integral,
iterates along a finite Lie basis, transports compact Euclidean kernels through a local Haar-density
chart, and uses a smooth partition of unity for global extension. The remaining active frontier is
the four base DM analytic modules and the lower measure/operator adapters. `cuspTraceClass` stays
`M`; counts remain 32/37, no compilation is claimed, and Schanuel remains untouched.

Another 1,140 placeholder-free lines in the DM foundation are now read, taking `cuspTraceClass` to
3,296 inspected lines. Finite Lie-chart covers give uniform iterated directional-derivative bounds and
smooth compact support for dominated derivative series. Fubini, product-ball support, and reversed
ordered exponentials implement the multidirectional iteration. Geometrically shrinking line kernels
have summable derivative majorants, controlled support, Fourier Cauchy convergence, and arbitrary
polynomial decay; dominated convergence turns the finite-stage identity into the required line
factorisation. The remaining immediate DM files are the weak-limit and local Haar-density layers and
their suppliers. The field stays `M`; counts stay 32/37, with no compilation or Schanuel work.

The following `cuspTraceClass` pass adds 1,804 clean lines and raises the field total to 5,100.
The 219-line weak-limit file proves convergence for smooth tests by dominated convergence, retains
support by testing outside the prescribed interval, and extends to continuous tests by uniform
smooth approximation. The 448-line Haar file constructs a positive smooth local density in
product-exponential coordinates and derives the exact Haar-coordinate integral identity using
change of variables, invariance, and Fubini. The 352-line finite-stage file packages repeated
integration by parts into a recursive main-term/remainder identity; the 322-line coordinate file
proves the local inverse and smooth Jacobian infrastructure; and the 463-line explicit-kernel file
establishes the one-step formula together with support, mass, Fourier, and arbitrary derivative
estimates. All direct placeholder scans are empty. This closes the project-local line-kernel branch
and the DM-specific part of the local Haar branch, but not yet the shared `SmoothVectors`, Hecke
convolution, closed-matrix-subgroup, and trace-class/measure boundaries. The field therefore stays
`M`; counts stay 32/37, with no compilation claim and no Schanuel work.

The shared Lie-layer audit contributes another 1,455 clean lines, bringing `cuspTraceClass` to 6,555
lines. The 392-line smooth-vector file establishes exponential-orbit smoothness, invariance, derived
operators, their Lie bracket, and the enveloping-algebra action. The 203-line closed-subgroup file
uses Trotter closure plus finite-dimensional complement and local-inverse arguments to supply the
local exponential model required by `exists_lie`. Its dependencies are now source-closed through
the fully audited 143-line adjoint/Lie-algebra file, 523-line exponential-chart and Lie-group file,
and 194-line Banach-algebra Trotter proof. Placeholder scans are empty. The exact Hecke dependency is
only the definition of `groupConv`; later Hecke-action lemmas are outside this proof slice. What
remains is the convolution-to-trace-class and measure/topology adapter boundary. The field remains
`M`; counts remain 32/37, with no compilation claim and no Schanuel work.

The adapter descent contributes 1,033 clean lines, raising `cuspTraceClass` to 7,588 inspected lines.
The audited files prove adelic Haar-product decomposition and product convolution (301 lines), the
compact-open criterion for nonarchimedean groups (120), quotient-`L2` local `L1` and right-operator
integral estimates (82), continuity of convolution against locally integrable functions (43), the
archimedean-place coordinate match (85), preservation of `CcGA` by right derivatives (181), and
continuity/closure of cuspidal constant terms (221). Placeholder scans are empty. Declaration-level
pruning shows that `ExistsCompOfIsTraceClass.lean` is inactive for this field: the proof uses the
Mathlib Hilbert--Schmidt composition theorem, while that imported file serves a later trace-diagonal
result. The remaining real boundary is the direct adelic-topology, quotient-measurability, local-`L2`,
place-matching, and constant-term foundation layer. The field stays `M`; counts stay 32/37, with no
compilation claim and no Schanuel work.

### `flathFactorisation`: local dictionary and definiteness supplier closure (2026-11-24)

This tranche contributes 1,990 clean, previously uncounted full-file lines and takes the field
total from 17,491 to 19,481.  The split local dictionary decomposes the quadratic tensor algebra
through its two projections and reconstructs matrices from paired components.  The unitary equation
determines the second component from the first, yielding explicit inverse continuous group maps
between the localized unitary group and `GL_n`.  The nonsplit branch uses the spectral-norm field
model audited earlier.

Finiteness of the completed field's residue field is expanded to its arithmetic proof.  Adic
density first approximates a local integer by a global field element; a valuation-preserving
integral correction replaces it by a global algebraic integer.  The resulting surjection from a
finite global residue quotient proves local residue finiteness.  The CM involution and its
nontriviality follow directly from complex embeddings and total complexity.

For definiteness, polarization produces a vector with nonzero self-pairing unless the Hermitian
form is zero.  Splitting off that vector and diagonalizing its orthogonal kernel recursively gives
an orthogonal basis, with nonzero diagonal entries forced by the determinant.  The involution-fixed
subalgebra has rank one inside the quadratic extension, so every fixed diagonal coefficient comes
from the base field.  Archimedean positivity is achieved by adding one sufficiently large integer.
At the selected finite place, a contraction-mapping proof on a complete closed ball constructs the
square roots needed to keep the local isometry class unchanged; explicit matrix conjugation then
produces the topological group equivalence.

The exact full-file count is 857 split-model lines; 198 local residue/Hecke lines; 238 supporting
integrality lines; a 60-line nearby-point proof; and 95, 269, 196, 15, and 62 lines for local
conjugacy, Hermitian diagonalization, CM fixed-field descent, its adapter, and local square roots.
Two directly used short lemmas in a larger mixed-purpose file were inspected but that unrelated
file is excluded from the count.  Placeholder and declared-axiom scans are empty.  The dictionary
and definiteness branches are source-closed.  The remaining `locPI` work is the direct supplier
chain for finite-orbit separation.  `flathFactorisation` remains `M`; counts remain 31/37, with no
Lean compilation claim and no Schanuel work.

Two exact active slices add 891 clean lines, bringing `cuspTraceClass` to 9,099 lines. The first 214
lines of the 826-line adelic test-function module build the matrix coordinates and the
`CcArch/CcInf/CcFin/CcAd` spaces and prove their continuity, support, and pure-tensor membership; its
later auxiliary-place/Iwahori material is inactive here. The first 677 lines of the 712-line quotient
module construct measurable fundamental domains, quotient measure, upstairs/downstairs `AE` and
`L2` equivalences, right-translation invariance, the continuous unitary regular representation, and
adelic `RG/RopG`; its tail contains examples only. Placeholder scans are empty. The 448-line
`T2SpaceAdeleRing` body is likewise import-only for this slice and has no used declaration. The real
remaining frontier is the referenced Hermitian-space, fundamental-domain, rational-discreteness, and
cuspidal-space layer. The field remains `M`; counts remain 32/37, with no compilation claim and no
Schanuel work.

Another 620 clean lines bring the `cuspTraceClass` audit to 8,208 lines. They prove local `L2/L1` for
lifts from a discrete quotient (69), define the selected-place smooth/right-derivative apparatus
(56), identify CM-type embeddings with infinite places (62), construct the unique adelic point with
a prescribed real component (96), split matrices into unitary Lie directions and exponentiate them
(138), prove cocompactness of rational unipotent radicals through an adapted flag basis (164), and
bridge one-step cuspidality to proper-flag constant-term vanishing (25 plus a 10-line statement).
Placeholder scans are empty. The remaining boundary is now concentrated in the 826-line adelic
test-function foundation, 448-line adelic topology foundation, 712-line quotient-measure foundation,
and their shared Hermitian/cuspidal definitions. The field remains `M`; counts remain 32/37, with no
compilation claim and no Schanuel work.

The 136-line `FiniteOfCuspOfConstTerm.lean` root has now been reread and exactly reconciled; it was
already part of the earlier 2,285-line tranche and is not recounted. Its final theorem uses only the
two substantive branches `HCCusp.cuspFinite` and `ConstFin.Rg.finite_constTerm`, joining them by a
finite product of boundary maps whose common kernel is the cusp space. Kernel and range finiteness,
followed by the quotient-kernel/range equivalence and submodule-quotient extension, gives the full
form-space result. Each of its five direct project imports is active: smooth/Gelfand closure comes
from `DifferentiableOneP` and `ContDiffDerivSnoc`, cusp finiteness from `IteratedDerivOneP`, boundary
finiteness from `FormsSubsetFormsOnEmpty`, and frame-independent boundary vanishing from
`ConstTermEqZeroOfFrame`. The root contains no placeholder or declared axiom, and no direct import
remains unexplained at this composition boundary. In the absence of a compiled constant-use
certificate this remains source-level closure, so `harishChandraFinite` stays `M`, counts stay
33/37, no Lean compilation is claimed, and Schanuel remains untouched.

The exact residual-import audit for `FiniteSlicesGlPart` adds 263 active clean lines. Its proof body
uses only three declarations from the residual direct imports. `monic_block` was already counted in
the GL algebraic/adapted-basis tranches. `conj_mem_unip` preserves the filtered column spans and
their orthogonal complements to verify both defining unipotent conditions after conjugation.
`cuspFin` combines a monic split-centre Lie annihilator, finite translation reconstruction, centre
twisting, and finite-dimensional centre-invariant cusp spaces.

`NormalizedTrace` and `InjectiveOfIsBlockEmb` are header-only imports at this consumer: neither is
referenced in its theorem body, so neither is admitted into the active closure. The 84-line
injectivity file was still read and found clean; it explicitly recovers the original matrix by a
Hermitian dual block projection. No newly inspected file contains a placeholder or declared axiom.
`harishChandraFinite` remains `M`; counts stay 33/37, no compilation is claimed, and Schanuel
remains untouched.

The Hermitian-slice implementation layer adds 941 newly counted clean lines; its already counted
statement adapters are not counted again. The reread `CoeffSpanCompMem` core is reconciled but not
counted again because it was already the approximately 104-line slice core of the earlier 1,247-line
tranche. Right translation transports the full automorphic-form
contract at once: smoothness, moderate growth, finite level, K type, central eigenrelations, and
boundary vanishing. A self-adjoint Witt-frame projection then constructs a canonical Levi
factorisation into an element fixing the Hermitian block and a commuting complementary Levi
factor. Filtered column spans and the unitary form identity prove inclusion in the Levi and
normalisation of its unipotent radical.

The adapted Iwasawa proof realizes an Eichler correction from prescribed archimedean blocks, lifts
it adelically, and obtains a coordinate-adapted residual frame. The core slice is pulled back from a
smaller orthogonal unitary group through a surjective embedding, making the induced function map
injective; all automorphic, K-type, cusp, growth, and polynomial-Gelfand conditions are transported
before applying the smaller group's finite-type theorem. `NormalizedTrace` is unused at theorem-
body level here. Lower prescribed-block/lift and smaller-group finite-type suppliers remain to be
reconciled. `harishChandraFinite` stays `M`; counts stay 33/37, no compilation is claimed, and
Schanuel remains untouched.

The explicit continuous adelic unitary embedding adds 53 clean lines. Its formula
`1 + M*(g-1)*P` is continuous over the adelic tensor coefficient ring, characterises the required
embedding relation exactly, and commutes with rational-point inclusion. Thus the same constructor
supplies both the topological and arithmetic interfaces needed by restriction of automorphic forms.
The restricted-frame and analytic transport suppliers remain under reconciliation;
`harishChandraFinite` stays `M`, counts stay 33/37, no compilation is claimed, and Schanuel remains
untouched.

Analytic restriction and `Z`-finiteness add 367 clean lines. A small-group Lie direction is
extended by the explicit Hermitian formula `F*X*H'^{-1}*F^*H`; the resulting exponential
intertwining converts arbitrary iterated restricted derivatives into ambient derivatives. An
entrywise norm bound for the embedding and height submultiplicativity transport a uniform
moderate-growth exponent. Separately, monic annihilators for a finite commuting family of Gelfand
operators build a common finite generated stable orbit module by polynomial reduction, avoiding
any need for simultaneous diagonalisation.

Both implementations are placeholder/axiom-clean. Restricted K-frame, slice Gelfand annihilator,
and cusp transfer remain under reconciliation. `harishChandraFinite` stays `M`; counts stay 33/37,
no compilation is claimed, and Schanuel remains untouched.

Cuspidality transfer adds 124 clean lines. Nested ambient unipotent radicals are split into the old
radical and a Levi factor; surjectivity of the smaller unitary embedding identifies that factor with
a small-group element. The resulting continuous section/projection and exact kernel feed the
semidirect product quotient-integration theorem. Mass-one fundamental domains and staged constant
terms then reduce every restricted constant term to an ambient `cuspOn` boundary integral that
vanishes. This is an explicit measure factorisation, not an assumed integral functoriality.

The implementation is placeholder/axiom-clean. Restricted K-frame and monic Gelfand-annihilator
suppliers remain. `harishChandraFinite` stays `M`; counts stay 33/37, no compilation is claimed,
and Schanuel remains untouched.

The restricted maximal-compact frame adds 581 clean lines. Adapted Witt columns are converted to
ambient compact coordinates; orthogonality and two opposite finrank bounds show that the coordinate
complement has exactly the smaller Hermitian rank. This complement defines a continuous
block-diagonal homomorphism of maximal compacts and an invertible compressed Gram frame of the
correct signature. Real-place embedding uniqueness proves exact compatibility of the two `kAt`
maps, giving concrete restriction of finite K types.

The implementation is placeholder/axiom-clean. The same-level monic Gelfand-annihilator supplier
remains; the final generalized-Gelfand finite-dimensional theorem was already counted earlier.
`harishChandraFinite` stays `M`; counts stay 33/37, no compilation is claimed, and Schanuel remains
untouched.

The Hermitian slice's monic Gelfand-annihilator implementation adds 665 clean lines. Quantum-minor
recurrences place trace-of-powers operators in the qdet-generated algebra. Quotienting by the stable
strictly upper three-block directions makes the triangular relations vanish; integrality of the
qdet generators then gives a monic polynomial for the middle-block Gelfand operator. An adapted
Witt basis and explicit derivative intertwining identify this middle block with the smaller
Hermitian group, while unipotent invariance kills the crossing derivatives and trace conjugation
invariance transports the annihilator. Splitting the polynomial over `C` produces the required
iterated root relation.

This closes the same-level Hermitian slice reduction when combined with the already audited common
finite Gelfand orbit and generalized-Gelfand analytic finiteness theorem. The implementation is
placeholder/axiom-clean; newly exposed lower imports remain subject to exact checking.
`harishChandraFinite` stays `M`; counts stay 33/37, no compilation is claimed, and Schanuel remains
untouched.

Exact declaration tracing shows that all twelve statement-adapter calls in that implementation
were already covered by the quantum-minor and adapted-basis/Capelli tranches, so they are not
counted again. Generated adapter filenames are unreliable guides to their exports; for example the
file named `AdelicCharacterLocalNontrivialStatement` supplies the active orthogonal-subspace adapted-
frame theorem. The remaining frontier is limited to non-adapter direct imports and their genuinely
used lower constants.

The non-adapter imports are also source-traced. Actual calls to qminor polynomiality, coefficient
reconstruction, qdet-preserving/centralizer algebras, real-point Gram data, derivative relations,
and trace conjugation all fall in previously audited tranches and are not recounted. Three direct
imports have no distinctive theorem-body identifier use and are retained only as header-level
candidates; no removability claim is made without a recompilation experiment.

The constructive adapted-Iwasawa sublayer adds another 547 clean lines. A diagonal support
projector and a projected Gram inverse produce corrected dual columns; the half-Gram correction
gives an explicit unitary Eichler matrix with the prescribed zero rows, zero columns, and invariant
selected span. Its archimedean components are glued to an adelic unitary element with identity
finite part, and equality is recovered from joint finite/infinite coordinate separation. A direct
matrix criterion then turns the retained support conditions into flag-unipotent membership.

The resulting reusable interface is projector-supported local correction, followed by separated-
coordinate adelic gluing and subgroup certification from matrix support. All three implementations
are placeholder/axiom-clean. The smaller-unitary finite-type branch remains under exact dependency
reconciliation; `harishChandraFinite` stays `M`, counts stay 33/37, no compilation is claimed, and
Schanuel remains untouched.

The smaller-unitary geometry adds 552 clean lines. A projected lower-Witt complement is shown to be
the exact simultaneous orthogonal complement of the selected isotropic and dual columns; the
reverse inclusion is forced by disjointness and an exact finrank count. Real-place `J`-stable
subspaces are put into coordinate form by separate orthonormal bases of the two signature
eigenspaces. Complementary frame/Witt idempotents then give `M*Pr = 1-Q` and `Pr*M = 1`, so group
compression and lifting are inverse on elements fixing `Q`. This proves that the smaller unitary
group maps onto exactly the Hermitian `uPart`, with finite levels respected.

All three implementations are placeholder/axiom-clean. The continuous adelic embedding and the
remaining analytic restriction suppliers are still being reconciled. `harishChandraFinite` stays
`M`; counts stay 33/37, no compilation is claimed, and Schanuel remains untouched.

The GL-slice growth, centre, and adapter tranche adds 1,567 fully read clean lines.  Entrywise
archimedean estimates and trivial finite height prove polynomial growth; a polynomial-derivation
model proves the enveloping representation faithful and hence validates the central operators.
The same tranche closes real-points gluing, frame maximal compacts, good-position decomposition,
the exact GL block-range identity, monic cofinite generation, and one-parameter real lines.  A few
remaining direct utility imports still need exact use/redundancy reconciliation.  The field stays
`M`; counts stay 33/37, no compilation is claimed, and Schanuel remains untouched.

The reflection/character core of adelic unimodularity adds 714 clean lines. It diagonalizes the
Hermitian form, constructs explicit unitary reflections, proves compatible positive characters
trivial by induction over a diagonal frame and semilocal polynomial avoidance, and builds an
involution-compatible multiplicative lift across a finite quotient. Any global element is thereby
corrected into a compact congruence kernel without changing its modular character. The continuous
frame involution preserves that character. This closes the lower right-invariance mechanism to
the already audited orthogonal-basis layer and Mathlib. The Haar fundamental-domain/topology
suppliers remain; `harishChandraFinite` stays `M`, counts stay 33/37, no Lean compilation is
claimed, and Schanuel remains untouched.

The analytic `HCCusp.cuspFinite` subbranch is now manually body-closed to Mathlib. Its final
topology/Haar tail adds 410 full clean lines plus 179 exact active lines: restricted-product
topology and finite-basis tensor coordinates give LCSC/T2; a principal adelic zero neighbourhood
proves the rational subgroup discrete; number-field countability gives a countable subgroup; and
a least-index construction from a countable separating cover gives a measurable fundamental
domain. Combined with the already audited derivative, Casimir, skew-adjoint polynomial,
exponential-neighbourhood, and coercive-embedding implementations, no project-local source
supplier remains open in this analytic subbranch. This is not compiled constant closure. The full
field remains `M`, counts stay 33/37, no Lean compilation is claimed, and Schanuel remains
untouched.

The first implementation layer of the Bhatt--Scholze crystalline-lattice package is now covered:
the root, four public theorem implementations, and sixteen immediate suppliers comprise 1,612
placeholder/axiom-clean lines.  The construction passes from Breuil--Kisin and crystalline period
data through bounded integral matrices and a saturated finite-height Ainf lattice to a stratified
phi-module and framed prismatic F-crystal.  Full faithfulness descends Galois-equivariant matrices
to Breuil--Kisin matrices, turns them into stratified morphisms, evaluates them on prism covers,
and uses semilinear base change plus scalar-map injectivity to obtain existence and uniqueness.
This yields a reusable rational-to-integral-to-stratified descent framework.  Cross-checking the
earlier 374-file global reconciliation shows that the imported `Statement` suppliers are already
recursively closed; this reread therefore confirms, rather than reopens,
`bhattScholzeCrystallineLattices = A`.  No count change is made, the counts remain 33/38, no Lean
compilation is claimed, and Schanuel remains untouched.

Another 2,224 direct-layer lines under `finite_constTerm` are fully read and clean: 2,144 lines of
implementation plus seven genuine implementation-importing adapters.  They explicitly extend an
isotropic frame to a Witt frame, split the Levi by self-adjoint frame projections into commuting
Hermitian and GL parts, separate forms by finitely many adelic/K-type evaluations, and prove both
slice spaces finite.  The GL slice is embedded into the audited totally complex GL cusp space only
after its automorphy, level, K-type, differential, and cuspidality conditions are established.

The constant-term preservation laws are likewise proved rather than postulated.  Finite
interpolation transports K types through integration; a derivative-stable pair submodule
transports Gelfand operators; compact fundamental-domain height bounds preserve moderate growth;
and flag-parabolic decomposition proves rational-unipotent containment.  This closes the direct
Witt/Levi/slice layer, but lower flag-cocompactness, stages, and block-embedding suppliers still
need exact reconciliation.  `harishChandraFinite` stays `M`; counts stay 33/37, no Lean compilation
is claimed, and Schanuel remains untouched.

### `toHypothesesX.weil`: double-coset, product, and prime-degree layer (2026-11-24)

Six files, 2,973 nonempty lines, are fully read and placeholder-clean: `ZetaProductPairs`, the
three-file `DoubleCosetMeasures` chain, `GlobalSchurBounds/ProductFirstZerothParts`, and
`Divisibility/PrimeDegreeVariant`. The reconciliation manifest now records 487 confirmed-new
lines, 4,417 reused lines, and 6,909 pending-uniqueness lines across 33 files. The conservative unique
subtotal remains 21,269.

The constructive layer is substantial but bounded. It proves integral unitriangular matrix closure,
congruence-subgroup construction, tensor-polynomial and group-algebra product identities, centrality
of a class-function idempotent, equivariance and adjoint transport, a finite product error estimate,
local-to-global multiplicity propagation, lattice-chain constant passage, relative-determinant
compatibility, and several eventual-family constant combinators. These are reusable proof mechanisms.

The decisive analytic and representation-theoretic claims are still interfaces. Double-coset volume
and Haar assertions, unfolding and Euler-factor data, Hida point and lattice bounds, projection
sandwich and kernel-index theorems, Gram-determinant valuations, GL branching, Weyl irreducibility,
Schur orthogonality, and the combined `ConclusionC` enter as proposition definitions or structure
fields. Consequently this batch does not close `weil`. Closure continues through the unresolved
imports exposed by these files. `weil`, `sw`, and `udbl` remain `M`; the bundle remains `M`,
unresolved counts stay 26/31, no local Lean compilation is claimed, and Schanuel remains untouched.

### `toHypothesesX.weil`: arithmetic-cylinder dependency closure (2026-11-24)

Three additional files, 1,089 nonempty lines, are fully read and placeholder-clean:
`ArithmeticCylinders`, `NonsquarefreeMonicBoundHolds`, and `QuotientHomNonvanishingBound`. The
manifest now has 36 pending-uniqueness files totaling 7,998 lines, alongside 487 confirmed-new and
4,417 reused lines. The conservative unique subtotal remains 21,269.

The nonsquarefree file gives genuine polynomial algebra: coefficient recovery for `monicOf`, its
degree and monicity, a normalized square-factor decomposition, and a finite geometric-sum bound.
The quotient file genuinely builds twisted representations, standard lattices, quotient actions,
localization maps, and elementary injectivity/continuity facts. However its named nonvanishing bound,
the good-congruence package, vanishing lemma, tame-inertia condition, and p-adic Hodge comparison
conditions are proposition interfaces. `ArithmeticCylinders` is even more specification-heavy: its
prime-count, irreducibility, idempotent, local-law, and archimedean claims are inputs; its sole
top-level proof only dispatches between two already assumed local laws.

The imported `StatementI`, `DataN`, `DataNLoc`, weak-admissibility/period, Galois-cohomology,
`GlobAut`, and rho/parameter branches already have complete earlier audits, so this dependency branch
is transitively reconciled without recounting. This still does not prove the interface propositions.
`weil`, `sw`, and `udbl` remain `M`; unresolved counts stay 26/31, no local Lean compilation is
claimed, and Schanuel remains untouched.

The flag-radical cocompactness and staged-integration core contributes another 745 fully read clean
lines.  A weighted idempotent matrix model proves the flag radical closed and locally compact;
compact reduction modulo rational coefficients proves its quotient compact.  Conjugation is shown
to preserve Haar measure by fundamental-domain volume comparison, and product versus sheared
fundamental domains give the Fubini identity for iterated constant terms.  Mutual inclusions then
identify standard and flag radicals.  Four lower standard-parabolic/flag inclusion adapters and
the remaining GL block contracts still require exact implementation reconciliation, so
`harishChandraFinite` remains `M`; counts stay 33/37, no compilation is claimed, and Schanuel
remains untouched.

The cusp-kernel geometry has now been audited through seven full implementations (1,777 clean
lines) and 367 active lines of the isotropic/constant-term file. Arbitrary isotropic subspaces are
represented by finite column frames; Witt extension produces a rational Hermitian isometry
between equal-rank frames; conjugation transports their unipotent radicals and therefore
constant-term vanishing. Cocompactness is proved by explicit two-step-unipotent coordinates and a
compact-remainder construction. The latter combines archimedean fractional-part bounds,
finite-adele strong approximation, compact integral local factors, and tensor-basis coordinates.
Orthogonal bases, quasi-reflection induction, and the graph form of Witt extension are all
implemented rather than assumed. A lower residue-field finiteness supplier and exact declaration
reconciliation remain; `harishChandraFinite` stays `M`, counts stay 33/37, no Lean compilation is
claimed, and Schanuel remains untouched.

The last local compactness leaf is now closed. The local residue field is made a surjective image
of a finite global residue quotient; surjectivity follows from density in the completion followed
by an explicit valuation-preserving adjustment to an algebraic integer. The 61-line approximation
leaf imports only Mathlib and is clean. Thus the cusp-kernel/arithmetic-cocompactness subchain is
body-closed inside the project, though the full field and compiled constant reconciliation are
still open. `harishChandraFinite` stays `M`, counts stay 33/37, no Lean compilation is claimed,
and Schanuel remains untouched.

The prescribed adelic-unitary gluing layer adds about 330 clean database-counted lines. A
continuous product/tensor ring equivalence supplies the coordinate split. The gluing theorem then
reconstructs both a matrix and its inverse coefficientwise, proves inverse and unitary identities
after every local map, and obtains the global identities by joint injectivity. Finite prescribed
archimedean data are first extended to a full embedding family and are glued with the finite
identity through the infinite-adele tensor coordinate bijection. This is a substantive
local-to-global construction, not an existence contract. The implementation of
`infAdele_tensor_bijective` and exact declaration reconciliation remain open;
`harishChandraFinite` stays `M`, counts stay 33/37, no Lean compilation is claimed, and Schanuel
remains untouched.

The infinite-adele tensor coordinate theorem adds 235 clean lines and is now body-audited. It
constructs an anti-invariant element `delta`, proves `{1, delta}` spans the quadratic extension,
reduces every tensor to two infinite-adele coordinates, and shows that two embeddings above one
real place differ only by conjugation. Choosing one CM-type embedding over each real place makes
evaluation triangular: the real part recovers the first coordinate and the imaginary part,
divided by the proved-nonzero `Im(tau(delta))`, recovers the second. This supplies explicit
injectivity and surjectivity; continuity and conjugation compatibility are also proved. The
remaining local frontier is the imported `Hat1` topology/involution interface and exact constant
reconciliation. `harishChandraFinite` stays `M`, counts stay 33/37, no Lean compilation is
claimed, and Schanuel remains untouched.

The 38-line `Hat1` leaf has also been checked. Its active contribution `sg` is definitionally the
tensor map `id tensor c`, and the file has no project-local imports or placeholder findings. Hence
the infinite-adele-coordinate/prescribed-unitary-gluing subchain is now body-closed inside the
project down to Mathlib. This does not close the full field or supply compiled constant usage;
main-body reconciliation continues. `harishChandraFinite` stays `M`, counts stay 33/37, no Lean
compilation is claimed, and Schanuel remains untouched.

The Bhatt--Scholze audit has additionally closed a 32-file, 3,466-line second-layer core: 571 lines
of Breuil--Kisin foundations and Frobenius periods, 1,238 lines of crystalline/Bcris/Acris period
matrices and filtration modification, and 1,657 lines of closed-disc boundedness plus saturated
Ainf-lattice construction.  The reusable mechanism is now explicit: analytic boundedness gives an
l-adically closed membership predicate; residue reduction over a PID fixes the lattice rank;
successive approximation lifts a basis; and Frobenius/Galois stability plus determinant
divisibility certify invertibility and finite Eisenstein height.  These files lie inside the
previously reconciled 374-file constructor union, whose deeper seed and descent suppliers were
already recursively closed.  This is an independent re-audit and leaves
`bhattScholzeCrystallineLattices = A`; counts stay 33/38, no compilation is claimed, and Schanuel
remains untouched.

### `harishChandraFinite` source-body tranche (2026-11-24)

`published_results_first.harishChandraFinite` is supplied by
`PositivityTheory.RgHf.harishChandraFinite`. The inspected active architecture is substantive: it
maps the full form space to finitely many constant-term spaces, identifies the joint kernel with
the cusp space, and concludes from finite kernel and range. Constant-term finiteness is proved by
strong induction on flag-complement size. The cusp-on-parabolic kernel is split across commuting
Levi factors, with separate finite-slice proofs for the unipotent/Hermitian factor and the GL
blocks. The GL block proof invokes a concrete totally-complex GL cusp-finiteness theorem, whose
body combines rapid decay, cofinite central differential operators, split-centre twisting, and
finite-dimensional generalized eigenspaces. The independent analytic cusp branch obtains uniform
Lie-derivative bounds from K-types, the quadratic Gelfand/Casimir formula, and skew-adjoint
polynomial spectral bounds, then applies a coercive L2 embedding on a small exponential
neighbourhood.

The currently read tranche comprises 2,285 lines across the seven structural roots, six statement
adapters, their six implementations, and the coercive-embedding implementation. It is clean of
`sorry`, `admit`, declared `axiom`, `TODO`, and `FIXME`. The project-local import closure is far too
broad to certify theorem-body closure: it contains 13,393 modules and 1,460 `Statement` adapters,
although the audit database records no placeholder findings in that closure. Exact declaration-
level reconciliation of the remaining constant-term geometry, block-embedding, and central-
invariant suppliers is therefore still open. The field remains `M`; unresolved counts stay
33/37, no Lean compilation is claimed, and no Schanuel work has begun.

The next 1,247-line tranche closes the top Levi geometry and the unipotent/Hermitian slice's
finite-type bottleneck. Finite detection follows from adelic Iwasawa/Langlands decomposition and
finite sampling in K-type coefficient spaces. Pairwise commutation of Levi factors is proved with
complementary frame projections, while explicit idempotent block projections reconstruct the full
Levi from its Hermitian and GL factors. The slice core embeds into a smaller unitary-group cusp
space. Its generalized Gelfand conditions give a polynomial annihilator of a symmetric quadratic
Lie operator; polynomial spectral bounds control all derivatives, and the audited coercive-L2
argument gives finite-dimensionality. All newly read files are placeholder/axiom-clean.

The remaining declaration-level frontier for `harishChandraFinite` is the GL-block branch:
block-embedding compatibility/compact reduction, Capelli-monic and cofinite-central-operator
construction, and block-embedding preservation of cuspidality. The field remains `M`; unresolved
counts stay 33/37, no compilation is claimed, and Schanuel remains untouched.

The GL-block algebraic core adds 753 clean lines. `monic_block` transports matrix-unit derivatives
through block restriction and qdet, kills upper-block directions by unipotent invariance, and uses
a five-block triangular argument to obtain monic Capelli annihilators. The cofinite-center theorem
turns integrality of a finite Capelli generating family into a finite module quotient. Preservation
of cuspidality is proved by identifying each smaller-GL constant term with a section integral over
nested unitary unipotent radicals and reducing it to a vanishing unitary constant term.

The remaining frontier is the geometry beneath the block-range identification and compact-position
reduction, together with their projection/normalizer suppliers. `harishChandraFinite` remains `M`;
unresolved counts stay 33/37, no compilation is claimed, and Schanuel remains untouched.

The main block geometry contributes another 605 clean lines. The proof identifies each Levi GL
factor with the explicit block-embedding range by complementary frame projections. Compact
positioning is obtained by constructing an invariant positive-definite Hermitian form for a
compact subgroup, simultaneously normalizing it with the indefinite form, and then building an
archimedean unipotent/GL correction that places the block compact group inside the resulting
majorant maximal compact.

Only the lower frame, projection, normalizer, and section-integral suppliers and exact
declaration-level reconciliation remain on this field. `harishChandraFinite` remains `M`; counts
stay 33/37, no compilation is claimed, and Schanuel remains untouched.

The next lower tranche contributes 580 clean lines and closes the explicit quotient geometry used
by cuspidality inheritance. A block-coordinate projection linearises the quotient of nested
unitary unipotent radicals: its quadratic multiplication term vanishes under the block-gap
condition, its kernel is the smaller radical, and it respects the rational lattice. Direct block
calculations show that the GL embedding normalises the radical and preserves infinity support. A
measurable fundamental-domain section, product homeomorphism, and Haar-measure factorisation then
identify the section integral with a nonzero volume factor times the original constant term.

This yields a reusable algebraic-to-analytic transfer interface: quotient coordinates -> measurable
section -> measure decomposition -> boundary-vanishing transfer. The cocompact-fibration and
section-measure layer, selected adapted-basis suppliers in the Capelli argument, and exact
declaration-level reconciliation remain. `harishChandraFinite` stays `M`; unresolved counts stay
33/37, no Lean compilation is claimed, and Schanuel remains untouched.

The immediate measure layer below that transfer is now closed by another 209 clean lines. An
explicit homeomorphism decomposes the larger unipotent radical as smaller radical times additive
quotient. The pushforward of product Haar measure is proved Haar-invariant through a
measure-preserving skew-product calculation, and the product of two fundamental domains is proved
to map to a fundamental domain by successive uniqueness in the additive base and normal fibre.
This validates the section-integral measure factorisation at body level. The adapted-basis/derivative
suppliers beneath the Capelli restriction and exact declaration reconciliation remain;
`harishChandraFinite` stays `M`, counts stay 33/37, no compilation is claimed, and Schanuel remains
untouched.

The `finite_constTerm` branch now adds 399 fully read clean lines.  Its main theorem is a strong
induction over missing flag indices: further constant terms map to smaller boundary problems,
staged uniqueness identifies their joint kernel with a cusp-on-parabolic space, and finite kernel
plus finite targets reconstruct the source.  Staged uniqueness is proved from mass-one
fundamental domains, cocompact standard radicals, nested-radical normality/conjugation, and an
iterated-integral stages identity.  The cusp kernel is separated by finitely many evaluations of
finite-dimensional slices along commuting Levi factors.

This confirms the recursive boundary architecture at body level, but does not yet close it.  The
Witt-frame extension is a 34-line wrapper around a lower construction, while the exact K-type,
Levi-generation, unipotent-slice, GL-slice, and constant-term preservation providers still require
body-level reconciliation.  `harishChandraFinite` therefore stays `M`; counts stay 33/37, no Lean
compilation is claimed, and Schanuel remains untouched.

The place-count foundation for `tauPl` is now reconciled through 666 fully read clean lines plus
210 active-prefix lines. `Psi` is the kernel of a surjective sign character of index two inside an
explicit group of size `4 * ord`. The CM type is one half of the complex embeddings under the
fixed-point-free conjugation involution, and its Galois action is proved equivalent to membership
in `Psi`. Restriction of CM embeddings to the totally real fixed field is surjective, while the
proved degree `2^(e+1)` supplies the matching cardinality and hence bijectivity. These are real
proofs, not unsupported structure fields. Deeper host construction and other active suppliers
remain; `harishChandraFinite` stays `M`, counts stay 33/37, no compilation is claimed, and Schanuel
remains untouched.

The immediate infinite-place split foundations add 518 clean database-counted lines. The property
file is definitional only. An anti-invariant CM basis element gives explicit real/imaginary
coordinates and an inverse to the joint infinite-embedding map; finite-basis tensor coordinates
give continuity. Uniqueness of an infinite embedding follows from density plus continuity on
`a tensor 1` and multiplicativity on pure tensors. The indexing of CM embeddings by real infinite
places is proved bijective from extension/conjugation surjectivity and the totally-real cardinality
count. Host-field facts and the other remaining active suppliers still need reconciliation;
`harishChandraFinite` stays `M`, counts stay 33/37, no compilation is claimed, and Schanuel remains
untouched.

The concrete `infOnly` reconstruction adds another 566 clean database-counted lines. Adelic
coefficients and matrices are shown to be determined jointly by all infinite embeddings and their
finite part. A family of unitary infinite matrices with finite identity is glued coefficientwise,
verified coordinatewise to define a global unitary element, and proved unique. Applying this to
the infinite matrices of `g` yields `infOnly(g)` with the exact local components needed by
`ga_decomp`. This supplies a reusable separated-coordinate gluing/uniqueness principle. Deeper
split-equivalence foundations and exact theorem constants remain; `harishChandraFinite` stays `M`,
counts stay 33/37, no compilation is claimed, and Schanuel remains untouched.

The next active mechanics are also implemented. The 382-line quantum-minor layer defines rather
than assumes qdet and proves row/column skewness from permutation reindexing and adjacent-swap
quadratic cancellation. Three right-translation files (603 clean database-counted lines) show that
real translation conjugates Lie directions and preserves trace-of-powers Gelfand operators, while
finite translation commutes directly with archimedean one-parameter groups. The active 75-line
prefix of `TopMult.lean` explicitly splits an adelic element as
`(g * infOnly(g)⁻¹) * infOnly(g)`, certifying the first factor by its trivial infinite images; the
unrelated remainder of that file is not counted. Lower `infOnly`/real-action suppliers and exact
constants remain. `harishChandraFinite` stays `M`; counts stay 33/37, no compilation is claimed,
and Schanuel remains untouched.

The remaining direct-import layer around `DerEndMemLeftInv` has been read (993 clean database-counted
lines), while declaration tracing prevents its broad residual-spectrum module from being counted
as an exact active closure. The two newly isolated active implementation/adapter pairs add 442
clean lines. A finite Vandermonde inversion turns integrality of all scalar evaluations into
coefficient integrality and splits a shifted monic product back into its two factors. Separately,
the Capelli determinant is expanded over permutations: block-preserving permutations yield the
diagonal qdet product, all crossing permutations enter the upper-block right ideal, and induction
produces the multi-block formula with exact shifts. Right-translation/centre commutation, smooth
restriction, qdet stability of vanishing spaces, and the CM embedding dichotomy are also implemented
in the inspected direct providers. Their lower suppliers and exact theorem constants remain;
`harishChandraFinite` stays `M`, counts stay 33/37, no compilation is claimed, and Schanuel remains
untouched.

The adapted-basis/Capelli restriction layer is now covered by 1,661 database-counted clean lines
across eight implementations and eight genuine implementation-importing adapters. Witt duality is
completed to an invertible adapted basis; the resulting anti-diagonal Gram shape forces conjugated
matrix units into four allowed cuts. Nilpotent exponential truncation preserves that support, so
unipotent invariance kills the corresponding ambient derivatives. Smooth block restriction then
intertwines block Lie derivatives with ambient derivatives, while the derivative family preserves
the `gl` relations. Universal-enveloping centrality makes full qdet scalar on a Gelfand eigenspace,
and five-block Capelli factorisation turns that scalar identity into monic annihilators on each
block. Remaining direct algebraic/smoothness providers of `DerEndMemLeftInv` and exact declaration
reconciliation are still open. `harishChandraFinite` stays `M`; counts stay 33/37, no Lean
compilation is claimed, and Schanuel remains untouched.
The quotient-cusp/operator pass adds 1,080 clean active lines, taking `cuspTraceClass` to 10,179
inspected lines.  A measurable fundamental domain is built by countable open-cover
disjointisation (116 lines), rational Hermitian points are proved discrete in the adelic group
(74), and a 52-line Haar-scalar argument supplies inversion invariance.  The active first 478 lines
of the Hilbert--Schmidt/operator foundation establish trace-class factorisation and closure,
unitary integrated operators, and the convolution-as-composition identity; its later smooth
nonarchimedean trace theory is inactive.  The first 241 lines of the cuspidal-space foundation
construct continuous cusp functions, their quotient-`L2` closure, and the unitary restricted
representation `Rcusp/RcuspOp`.  A further 119 active lines provide the compact indicators,
bi-invariance, convolution, coordinate-smooth continuity, and bump functions used by the root.

This makes the root mechanism explicit: Dixmier--Malliavin factorisation reduces to convolutions,
each convolution operator is a product of two Hilbert--Schmidt operators and hence trace class,
and the span induction is closed under zero, addition, and scalar multiplication.  Placeholder
scans are empty.  The 551-line Hermitian-space file is pruned as import-only at this consumer because
none of its own declarations occurs in the active quotient module.  `cuspTraceClass` remains `M`;
counts remain 32/37, with no Lean compilation claim and no Schanuel work.
The flag/unipotent cocompactness descent adds 1,668 clean active lines and raises
`cuspTraceClass` to 11,847 inspected lines.  The active 557-line isotropic-flag foundation defines
the filtered unipotent radicals and proves their normality, closedness, adelic membership criteria,
and local compactness.  The 173-line constant-term module constructs the normalised quotient
measure and proves its fundamental-domain, integrability, algebraic, invariance, and continuity
properties.  A further 438 active lines coordinatise isotropic subspaces and prove the rational
unipotent radical cocompact by explicit block equations; only the 8-line CM-host/`GQ = ratPts`
tail of the Hermitian-space module is reactivated.

The lower constructive core consists of the 30+7-line compact-domain integrability lemma, the
93+7-line adelic compact quotient, and the 348+7-line two-step unipotent compactification.  The
latter derives `elt(b,w)` multiplication and inverse formulae, extracts these coordinates from
every admissible group element, and reduces them modulo the integral subring to a compact set.
Placeholder scans are empty.  Imports used only by the later automorphic-form section are excluded.
The field stays `M`; counts remain 32/37, with no Lean compilation claim and no Schanuel work.
An implicit typeclass dependency adds 1,335 clean lines and takes `cuspTraceClass` to 13,182
inspected lines.  The Hilbert--Schmidt argument needs the quotient `autMeasure` to be finite; its
instance, although declared after the main `L2cusp` section, calls the 187-line adelic-unitary
finite-volume theorem.  That root combines a compact-open finite lattice stabiliser, finitely many
finite-adelic classes, finite-measure infinite-place lattice-stabiliser covers, and an explicit
infinite/finite adelic group homeomorphism.

The exact direct layer contains implementations of 232 lines (compact-open completed-lattice
stabiliser), 352 (finite Hermitian unitary classes), 93 (real finite-covolume cover), 104 (adelic
split), 195 (rational lattice inside an adelic translate), and 141 (restricted-product/unitary
local compactness and second countability), plus three 8-line adapters and the isolated measure
instance/bridge.  Placeholder scans are empty.  Remaining suppliers are the integral Hermitian
lattice class theorem and descent, real drift/frame results, tensor adelic splitting, and rational
approximation.  The field remains `M`; counts remain 32/37, with no compilation claim and no
Schanuel work.

The adelic splitting and rational-approximation branch adds 1,002 clean active lines, taking
`cuspTraceClass` to 14,184 inspected lines.  A 116-line construction gives the topological ring
equivalence between tensoring an infinite/finite product and the product of the two tensor factors.
The 161-line consumer combines this with completed-lattice rational points, finite-adele strong
approximation, pseudo-basis coordinates, and denominator clearing.

The complete lower layer comprises 171 lines of valuation-based finite-adele approximation, 160
lines of fractional-ideal completion arithmetic and trace-dual descent, 110 lines proving the
pseudo-basis completion criterion, 53 lines clearing number-field denominators by a positive
natural number, and 207 lines constructing an adapted pseudo-basis by successive functional
splitting.  The latter is active by direct theorem use, not merely by import.  Three 8-line
statement adapters are also included.  Placeholder and declared-axiom scans are empty.

This removes tensor adelic splitting and rational approximation from the open list.  The remaining
finite-volume suppliers are the integral Hermitian-lattice class theorem and adelic Hermitian
descent, the real-place drift/frame chain, and their deeper active declarations.  The field remains
`M`; counts remain 32/37, with no Lean compilation claim and no Schanuel work.

The integral Hermitian-class and adelic self-duality branch contributes 1,080 clean active lines,
taking `cuspTraceClass` to 15,264 inspected lines.  The 133-line unitary-class wrapper reduces the
matrix problem to a general Hermitian lattice theorem.  Its 191-line core encodes each lattice by
finite orthogonal-length, bounded-intermediate-lattice, and marked-residue data, then explicitly
constructs a form-preserving equivalence when those data agree.

The lower arithmetic/geometry chain is complete: 195 lines inductively construct an orthogonal
basis with lengths in a finite set; 207 lines supply finite residues, trace-dual denominator
clearing, a class-group uniform ideal multiplier, and a short-vector bound over the maximal real
subfield; 149 lines convert the trace Gram determinant bound into simultaneous real linear-form
bounds; and 62 lines prove the required Minkowski linear-forms theorem from Mathlib's convex-body
lattice-point result.

The adelic descent consists of 77 lines extending pairing integrality through completion by closure
induction and 58+8 lines transferring rational self-duality to the completed lattice using the
already audited approximation interfaces.  All nine files are placeholder/declared-axiom clean.
The remaining finite-volume branch is now the real-place drift/orthonormal-frame chain and its
active descendants.  The field remains `M`; counts remain 32/37, with no Lean compilation claim
and no Schanuel work.

The real-place reduction/drift descent adds 3,588 clean active lines and takes
`cuspTraceClass` to 18,852 inspected lines.  Its 1,253-line direct layer comprises bounded
orthonormal-frame reduction, finite basis types, lattice-data construction, Hermitian denominator
clearing, signature diagonalisation, the drift bridge, and transport from a CM-type product to the
infinite adelic unitary group.

The 14 immediate imports contain 1,347 read lines, of which declaration-use pruning retains 965
active lines.  They prove automorphism invariance and positivity of subspace
heights, rank-one control of the first minimum, Gram-determinant submodularity, lower-semicontinuous
rankwise suprema, strict averaged contraction of negative height powers, the weighted drift
inequality, and the abstract finite-measure-cover result.  It also identifies unitary groups with
orthonormal-frame orbits, proves compactness of bounded/definite frames and arithmetic discreteness,
and uses a 27-line active prefix of the older real-unitary module for orbit continuity.  The current
generalized bridge constructs and lifts its finite step set independently.

Another 215 active lines prove the subspace-sup alternative and the explicit weighted-sum drift
inequality.  The signature branch contributes 132 active lines by spectral diagonalisation and
inverse-square-root rescaling; it does not invoke the separate global Landherr-classification
hypothesis.

The 1,023-line closed-form Gram branch proves determinant monotonicity for positive-semidefinite
matrices, Gram Cauchy--Schwarz/Koteljanskii submodularity, uniform logarithmic expansion on a compact
Stiefel manifold, quantitative negative-power contraction, and a finite inverse-stable irreducible
family of Hermitian rotations.  The 258 rotation lines are active through `gramDet_closed_forms`,
independently of the pruned old group-drift theorem.

All counted files are placeholder/declared-axiom clean.  The remaining real-place declaration
frontier lies below Mahler compactness and lattice-height continuity and index/basis results.  The
field remains `M`; counts remain 32/37, with no Lean compilation claim and no
Schanuel work.

Reverse declaration tracing under the mixed-signature frame module contributes 219 additional
clean active lines and takes `cuspTraceClass` to 19,071 inspected lines.  Although that module
imports the old 611-line Mahler and 488-line finite-covolume implementations, their main
conclusions are not called: the current file reconstructs compactness, frame updates, stabilisers,
and discreteness directly.

The active helper surface consists of Hermitian/Gram identities; local compactness and
second-countability of complex `GL`; the archimedean embedding of rational matrices; inverse
closure and subgroup packaging for the unitary stabiliser; bounded algebraic-integer finiteness;
common denominators and integer multiples in a full lattice; the definite-sign matrix-entry bound;
invariance of the Gram relation under inversion; and determinant nonvanishing for sign-unitary
matrices.  These slices total 219 lines and are placeholder/declared-axiom clean.  The architectural
lesson is that the live proof needs only small arithmetic/topological interfaces from the legacy
packages, not their complete reduction-theory conclusions.  The remaining real-place frontier is
the lattice-height basis/index/continuity chain and the archimedean transport equivalences.  The
field remains `M`; counts remain 32/37, with no Lean compilation claim and no Schanuel work.

The lattice-height basis/index/continuity closure contributes 879 clean lines and takes
`cuspTraceClass` to 19,950 inspected lines.  The entry layer clears denominators to put a basis of
every rational subspace inside the lattice and proves its relative index nonzero via a finite
torsion quotient.

The central invariant is the Gram-determinant product divided by that relative index.  A common
integral refinement of two bases scales its numerator by squared embedding determinants and its
denominator by the absolute field norm; the CM-type norm formula cancels these factors and proves
basis independence.  Fixed-subspace continuity then follows from matrix inversion and determinant
continuity on the nonsingular-frame locus.

The same descent rewrites the orthonormal majorant as inverse-frame squared coordinates and gives
an exact one-place update ratio `det((aM)ᴴ(aM)) / det(MᴴM)`, with strict positivity supplied by full
column rank.  Finally, a nonzero maximal minor, PSD determinant monotonicity, denominator clearing,
and the integral-matrix index formula bound every relative index by a uniform CM-type product of
minor norms.  All 17 files are placeholder/declared-axiom clean.  The remaining real-place frontier
is the adapted-two-subspace index submodularity layer and the two archimedean transport
equivalences.  The field remains `M`; counts remain 32/37, with no Lean compilation claim and no
Schanuel work.

The adapted-two-subspace index layer adds 246 clean lines and takes `cuspTraceClass` to 20,196
inspected lines.  Compatible complements produce one independent coordinate family simultaneously
spanning the intersection, `W1`, `W2`, and their sum; componentwise denominator clearing places it
in the lattice without changing these spans.

Abstract relative-index sup/inf identities, together with the adapted-span intersection and sum
formulas, show that the two side indices multiply to at most the intersection and sum indices.
This combines with the previously audited, oppositely directed Gram-determinant inequality to give
lattice-height submodularity.  All six files are placeholder/declared-axiom clean.  The remaining
open real-place descent is the archimedean adelic/product transport equivalences and their active
dependencies.  The field remains `M`; counts remain 32/37, with no Lean compilation claim and no
Schanuel work.

The archimedean tensor/product transport layer adds 216 new clean active lines and takes
`cuspTraceClass` to 20,412 inspected lines.  Completion extension gives an infinite-adele tensor
embedding above every complex embedding; uniqueness follows from density on the `a tensor 1` axis
and tensor induction.  A CM family then assembles these maps into a bijective ring homomorphism to
a finite complex product.  Coordinate continuity and the open mapping theorem upgrade it to a
topological ring equivalence, with tensor conjugation identified as coordinatewise complex
conjugation.

Only the live second-countability and finite-dimensional tensor-homeomorphism slices of the general
adelic-LCSC file are retained.  The shared 235-line explicit tensor-coordinate bijection had already
been audited and is not counted again.  The new files are placeholder/declared-axiom clean.  The
transport equivalences are closed, while the remaining imports and Haar-cover suppliers of
`FiniteCovolumeRealPoints` still require reconciliation.  The field remains `M`; counts remain
32/37, with no Lean compilation claim and no Schanuel work.

Final real-place reconciliation adds 4 new clean active lines and takes
`cuspTraceClass` to 20,416 inspected lines.  The already counted assembly uses a lower bound for the first lattice minimum to give a
compact set modulo the arithmetic stabiliser.  Definite signatures use compactness of the full
unitary group; indefinite signatures use the audited drift function, stabiliser discreteness, and
the abstract finite-measure-cover theorem.  Lattice data, denominator clearing, and placewise
signature normal forms then instantiate the CM-type cover consumed by the archimedean transport.

The 93-line assembly and active 8-line downstream adapter were already included in the 13,182-line
finite-volume chapter; only the 4-line complex-embedding conjugation interface is new.  Thus the transported finite-measure cover is fully traced back to proved
drift and compactness results, not left as an external hypothesis.  The three containing files are
placeholder/declared-axiom clean.  The real-place finite-covolume subchain is now closed; the next
frontier is the adelic-quotient consumer and its unreconciled dependencies.  The field remains `M`;
counts remain 32/37, with no Lean compilation claim and no Schanuel work.

The fundamental-domain comparison adds 95 new clean active lines and takes `cuspTraceClass` to
20,511 inspected lines.  The already counted 187-line consumer splits the adelic unitary group into infinite and finite factors, covers the
finite side by a compact-open lattice stabiliser and finitely many Hermitian classes, applies the
closed real-place finite-volume theorem to each class, and uses rational unitary corrections to
obtain a finite union of product covers of a fundamental domain.

The count includes the 95-line active slice of the general multiplicity/measure module: indicator
orbit sums, restricted-integral bounds, multiplicity at most one for a fundamental domain, and the
resulting measure comparison.  Later subgroup and surjective-map results are inactive, while the
large arithmetic suppliers were already audited and are not counted twice.  Both containing files
are placeholder/declared-axiom clean.  Remaining work lies in the two Formalism action/invariance
interfaces and downstream use of `FiniteVolume₂`.  The field remains `M`; counts remain 32/37,
with no Lean compilation claim and no Schanuel work.

The final `FiniteVolume₂` interface contributes 5 new clean active lines and takes `cuspTraceClass`
to 20,516 inspected lines.  Five lines derive measurable rational-subgroup action and invariant
measure from measurable multiplication and Haar left invariance; the already counted 8-line adapter exports the
adelic finite-volume theorem.  The remaining mass-volume declarations are inactive on this path.
Both files are placeholder/declared-axiom clean.  The finite-volume supplier is closed through its
public interface, while the unresolved field root must still be reconciled before changing the
field status.  The field remains `M`; counts remain 32/37, with no Lean compilation claim and no
Schanuel work.

### `cuspTraceClass` root closure and promotion (2026-11-24)

Final call-site reconciliation closes the field without adding newly inspected lines, so the exact
active total remains 20,516.  The public route is
`cusp_trace_class_of_literature -> PositivityTheory.Prw.cuspTraceClass_of ->
GlobalTheory.Published.cuspTraceClass_of_factorisation -> cuspTraceClass_of_decay`.  Although the
outer literature theorem accepts `OpenLiteratureStatements O`, its body never projects from `O`:
it passes the concrete repository theorem `dixmierMalliavinFactorisation_holds` to the bridge.

The bridge supplies its other input with the already audited
`GlobalTheory.T.cuspidal_moderateGrowth_rapidDecay`.  For every compactly supported smooth test
function, `cuspTraceClass_of_decay` first applies the audited pointwise cusp estimate to prove that
the cusp right-convolution operator is Hilbert--Schmidt.  Dixmier--Malliavin writes the test function
as a finite linear combination of convolutions; the representation convolution identity turns each
summand into a product of two Hilbert--Schmidt operators, and the operator-ideal theorem makes that
product trace class.  Linearity closes the finite span.

The final wrapper, bridge, factorisation implementation, decay implementation, and rapid-decay
statement contain no `sorry`, `admit`, declared `axiom`, `TODO`, or `FIXME` on this route.  This
promotes `cuspTraceClass` to `A` in both record packages.  Remaining counts are 31/37.  No Lean
compilation is claimed, and Schanuel remains untouched.

### `flathFactorisation` root, admissibility, and restricted-tensor core (2026-11-24)

The first exact tranche contributes 1,859 previously uncounted active lines.  The public wrapper
passes two concrete repository theorems, `flathTensorProduct` and
`unitaryIrreducibleAdmissible`, to `flathFactorisation_of_tensorProduct`; none of these wrappers
projects from `OpenLiteratureStatements`.  The root upgrades each local factor to an irreducible
admissible smooth representation and, away from finitely many places, uses the audited Gelfand-pair
uniqueness theorem to identify its lattice-stabiliser fixed space with the distinguished line.

The local admissibility mechanism is explicit.  Orthogonal projection onto a fixed-vector space
commutes with the representation commutant.  A standard-polynomial identity is extended from group
operators to the bicommutant by Schur irreducibility and coordinatewise replacement.  If the
projection image had rank above the polynomial degree, continuous dual coordinate functionals
would construct a nonzero standard-polynomial value, a contradiction.  Thus the fixed-vector
space embeds into a finite-rank projection image.  The historical namespace component
`CompanionTheory.D.gk.admitted` is only a name: `finite_rank_of_irreducible_unitary` has a complete
315-line implementation and contains no `admit` command.

The restricted-tensor construction is also internal.  At archimedean places, compact-group
averaging produces a nonzero self-adjoint idempotent satisfying a polynomial identity.  At almost
all finite places, a compact-open stabiliser and the anti-involution/Gelfand-pair argument give a
normalised spherical vector with a one-dimensional fixed line.  Finitely many exceptional places
are handled by commuting local operator families; these vectors are combined with a common
nonzero global fixed vector and extended to the required isometric restricted tensor map.

This count comprises the 68-line final factorisation, 58-line package supplier, 74-line
admissibility/tensor bridge, 1,029 lines in the seven direct analytic implementations, 49 lines in
their statement adapters, the 315-line finite-rank proof, 139-line local-interface package,
116-line Hermitian/Cartan definitions, and 11 active wrapper/aggregation lines.  All newly counted
files are placeholder/declared-axiom clean; occurrences of the word `admitted` are namespace
references only.  The remaining frontier is the `locPI` supplier chain: Hecke simplicity and star
closure, modular separation/transfer, local Cartan decompositions, and their lattice-theoretic
inputs.  `flathFactorisation` remains `M`; counts remain 31/37, with no Lean compilation claim and
no Schanuel work.

### `flathFactorisation` Hecke-polynomial and finite-dimensional transfer closure (2026-11-24)

The Hecke-algebra branch adds 2,134 clean, previously uncounted active lines and raises the field
total from 1,859 to 3,993.  Commuting generators are controlled by induction on their number and on
ambient dimension: an eigenvalue shift splits the space into kernel/range powers, while the
nilpotent case uses convexity of successive image dimensions.  Burnside density then turns a
Bernstein-style spanning presentation into a uniform dimension bound for every simple module.
Star closure supplies invariant orthogonal complements, so the standard alternating polynomial
vanishes recursively on arbitrary finite-dimensional star representations.

On the group side, orbit-sum vectors construct explicit double-coset Hecke operators.  Evaluation
at the identity coset is both spanning and faithful.  A Cartan decomposition normalises these
operators so the commuting dominant monoid generates the Hecke algebra with finitely many left and
right factors.  A separating subgroup then turns the finitely supported permutation module into a
finite-dimensional Euclidean quotient whose matrix coefficients count transporters.  The rowwise
conjugate kernel constructs the Hecke star operation and proves that the quotient representation
intertwines it with Hilbert adjoints.

Finally, a fixed vector gives a linear map from the coset module to the Hilbert representation.
The averaging projection sends every group translate to the corresponding normalised Hecke
operator.  Reversing words converts the Hecke standard-polynomial identity into the projected group
identity; idempotence of the average extends it to every vector.  Thus the chain from Hecke
polynomial identities to finite-dimensional subgroup-fixed spaces is source-closed.

The count contains 1,485 lines in the eight main implementations, 434 lines in their five direct
algebraic suppliers, 159 lines for Jacobson/Burnside membership and the shared standard-polynomial
interface, and 56 lines in eight statement adapters.  Placeholder scans are empty; `admitted`
occurrences are historical namespace references only.  The remaining `locPI` frontier is the
Cartan/separation side: unitary and general-linear Cartan decompositions, Hermitian lattice frames,
congruence/Iwahori factorisation, and the finite-orbit separating subgroup.  The field remains `M`;
counts remain 31/37, with no Lean compilation claim and no Schanuel work.

### `flathFactorisation` general-linear Cartan closure (2026-11-24)

This subbranch adds 1,637 clean, previously uncounted lines and takes the field total from 3,993 to
5,630.  Entrywise ultrametric estimates prove that a matrix sufficiently close to the identity is
invertible and lies in the corresponding congruence subgroup.  These subgroups are open, compact,
normal inside the maximal compact subgroup, and cofinal among identity neighbourhoods; compactness
therefore supplies finitely many open-coset representatives.

The algebraic root derives Cartan decomposition from Smith normal form.  The adjugate identity
gives the cancellation needed to express a full-rank matrix as two invertible basis changes and a
diagonal.  Discrete-valuation factorisation sorts the diagonal entries into antitone uniformizer
powers, and clearing denominators transports this decomposition to the local field.  The
uniformizer itself is obtained from compactness of the unit ball and the discreteness of its norm
powers.

An explicit dimension induction factors a near-identity matrix into upper and lower triangular
near-identity matrices.  Antitone diagonal conjugation preserves the relevant upper and lower
congruence bounds.  Closure induction identifies every dominant-monoid word with an antitone
diagonal power, while induction on lower bounds and positive indicator vectors proves that every
antitone power lies in that monoid.  This completes the finite-sided general-linear Cartan
presentation required by the Hecke branch.

The exact tranche is 1,056 lines in sixteen implementations, 97 lines in fourteen adapters, and
484 lines in four direct algebraic suppliers.  Placeholder and declared-axiom scans are empty.
Only this general-linear subbranch is closed: unitary/Hermitian Cartan and finite-orbit separation
remain unresolved.  `flathFactorisation` remains `M`; counts remain 31/37, with no Lean compilation
claim and no Schanuel work.

### `flathFactorisation` Hermitian/unitary Cartan closure (2026-11-24)

This branch contributes 5,128 clean, previously uncounted lines and takes the field total from
5,630 to 10,758.  Compact norm maximisation constructs the scalar `delta`, while a contraction on
the involution-fixed unit ball proves the local Hensel equation.  PID lattice bases and Zorn
maximality construct maximal integral Hermitian lattices.  Failure of a unit pairing would permit
an explicit integral adjunction, contradicting maximality.

Minimal relative uniformizer scale between two lattices yields a primitive isotropic vector.
Hensel correction and perfect pairing turn it into a hyperbolic pair; explicit projections split
the orthogonal complement and preserve maximality there.  Strong induction removes hyperbolic
planes until the anisotropic kernel remains.  The resulting adapted frames are aligned by the
fully audited Witt extension theorem, whose root expands to quasi-reflections, finite-dimensional
Riesz representation, nondegenerate extension, and codimension-decreasing enlargement.

Frame coordinates give an explicit diagonal torus and antitone discrete exponents.  Orthogonal
idempotent pieces support block Gaussian Iwahori factorisation; the Hermitian anti-involution and
triangular inverse theorem make both factors unitary, and monotone torus conjugation preserves the
congruence ideal.  Lattice coordinates then identify unitary congruence subgroups with ultrametric
matrix balls.  Openness, compactness, normality, cofinality, and a finite compact coset cover
assemble the exact `StCartanU` required by `locPI`.

The count is 3,343 principal implementation lines, 1,141 Iwahori-supplier lines, 453 lines in the
Witt-extension chain, 30 compact-box lines, and 161 adapter lines.  Placeholder and declared-axiom
scans are empty.  `StCartanU` is now source-closed, but finite-orbit separation and the
moving/dictionary/definiteness chain remain unresolved.  `flathFactorisation` remains `M`; counts
remain 31/37, with no Lean compilation claim and no Schanuel work.

### `flathFactorisation`: positive-definite unitary class-number core (2026-11-24)

The class-number backend adds 4,223 clean, previously uncounted lines and raises this field's
inspected total from 11,771 to 15,994.  It reduces finite adelic double-coset classes to
rational-point density and finiteness of bounded Hermitian-lattice classes.  Denominator clearing
and coordinatewise adelic approximation prove density; uniform upper, lower, integral-pairing, and
dual-denominator bounds turn every adelic translate into a controlled global lattice.

The positive-definite Hermitian form is converted to a rational trace form and embedded in Euclidean
space.  A discriminant calculation bounds covolumes throughout the genus.  The repository proves
the needed Minkowski upper bound from partial fundamental-box volumes, fibrewise scaling, attained
successive minima, and an adapted integral basis.  Uniform short bases leave only finitely many
rational Gram and integral-basis Gram values; equal data reconstruct a linear isometry, while a
finite quotient controls the possible intermediate lattices.  Thus only finitely many lattice and
adelic unitary classes occur.

The tranche contains 4,223 lines in 29 files.  Placeholder and declared-axiom scans are empty.
The remaining source-closure frontier is the shared `DualBasic`/`LocBasic` layer and the general
lattice denominator lemma used by `traceReal_mult`.  `flathFactorisation` therefore remains `M`;
counts remain 31/37, with no Lean compilation claim and no Schanuel work.

### `flathFactorisation`: adelic integrality and strong-approximation closure (2026-11-24)

This subbranch contributes 1,497 clean, previously uncounted lines and takes the field total from
15,994 to 17,491.  Hermitian duality is developed explicitly: duals reverse inclusion, commute with
the involution in the required form, and characterize integral and unimodular lattices.  The
localization layer proves membership, monotonicity, idempotence, intersections, and the
local-to-global criterion.  Induction over field-span expressions gives a nonzero integral scalar
placing every vector in the original lattice, closing the denominator step used by the trace form.

The adelic arithmetic layer clears coordinate denominators, proves finite generation and finiteness
of bounded intermediate lattices, and establishes the single-coordinate Hermitian identities and
uniform upper/lower bounds.  A trace-dual argument identifies the intersection of diagonal global
elements with the integral adelic tensor ring; double fractional-ideal duality is the decisive
global-integrality step.  These results reduce density to a finite-place approximation statement.

That approximation statement expands to a concrete Dedekind-domain proof.  A common denominator
first makes all prescribed local targets integral.  Simultaneous congruences modulo selected prime
powers produce one global numerator.  Ideal-power membership translates to the desired valuation
bounds, and an explicit cancellation lemma removes the common nonzero denominator factor.  Prime
factors outside the selected set give integrality at every remaining finite place.

The exact addition is 1,266 lines in eight dual/localization, denominator, adelic-integrality, and
trace-dual implementations, 89 dictionary-definition lines, 35 lines in the public
strong-approximation theorem, and 107 lines in its substantive congruence proof.  Placeholder and
declared-axiom scans are empty.  The positive-definite unitary class-number backend is now
source-closed modulo Mathlib's standard Dedekind and fractional-ideal results.  The rest of
`locPI` still requires closure of the remaining dictionary, definiteness, and finite-orbit
separation suppliers.  `flathFactorisation` remains `M`; counts remain 31/37, with no Lean
compilation claim and no Schanuel work.

### `flathFactorisation`: finite-orbit separation closure and promotion (2026-11-24)

The final separation suppliers add 1,487 clean active lines and take the field total from 19,481
to 20,968.  Level subgroups are identified with compact-open completed-lattice stabilizers.  Their
compactness follows from finite lattice generators and compact integral finite adeles; openness is
proved by an explicit congruence neighbourhood controlling both a matrix and its inverse.  The
global-intersection theorem for the completed lattice clears denominators, applies simultaneous
finite-place approximation, and reconstructs global coordinates.  This closes every topological,
level, and stabilizer input used by the 413-line finite-orbit separation proof.

The count consists of 1,326 full-file lines in the level, adelic-lattice, local-compactness, and
compact-open-stabilizer suppliers, plus the 45-line active `mem_of_latHat` slice and the 116-line
active locally-compact-unitary-group slice.  The previously audited 131-line `AdelstabL` supplier
is reused without double counting.  Targeted scans of these suppliers and the final root files find
no `sorry`, `admit`, declared `axiom`, `TODO`, or `FIXME`.

Root reconciliation gives the concrete chain
`flath_factorisation_of_literature -> PositivityTheory.Prw.flathFactorisation_of ->
GlobalTheory.flathFactorisation_of_tensorProduct`.  The final theorem consumes the repository
theorems `flathTensorProduct` and `unitaryIrreducibleAdmissible`; neither is projected from the open
literature record.  `FinalB.locPI` supplies all thirteen inputs from the now closed Hecke, Cartan,
moving, dictionary, definiteness, and separation branches, and `flath_of` uses only the previously
audited projection, fixed-vector, local-factor, archimedean, isomorphism, operator, and restricted-
tensor packages.  There is no remaining unexamined descendant on this field route.

Accordingly `flathFactorisation` is promoted from `M` to `A` in both record packages.  The remaining
counts are 30/36.  No Lean compilation is claimed, and Schanuel remains untouched.

### `cMCurveGoodOutsidePrimeSt`: root and square-product front end (2026-11-24)

The first two tranches contribute 1,905 clean active lines.  The root constructs a CM elliptic
curve from the `sqrt(-p)` integer lattice, proves its `j`-invariant algebraic integral, rescales the
lattice using a product of Weierstrass derivatives, and chooses the quadratic twist whose minimal
discriminant is `-p^3`.  A valuation subring of the complex numbers lying above each finite prime
transports the analytic model back to the number field.  An integral change of variables and a
non-membership result for `p` in the cube of the local prime then prove minimality; the premise
package derives good reduction at every prime not dividing `p`.

The audited square-product branch proves that nonzero residues split into squares and negative
squares when `p = 3 mod 4`, identifies the cyclic `sqrt(-p)` kernel representatives, and shows the
derivative product is nonzero.  Galois conjugation permutes those representatives up to a global
sign, so the product square descends to the target field.  Scaling preserves `j` and makes the
product rational over that field.  The half-period product and kernel-translation identities then
give the eighth-power discriminant relation used by the local model construction.

The total comprises 1,089 root, premise, definition, direct-implementation, and adapter lines plus
816 square-product, rescaling, kernel, Galois-descent, finite-field, and adapter lines.  All newly
read files pass the targeted placeholder/declared-axiom scan.  Deeper half-period/translation,
complex fixed-field, CM `j`-integrality, class-field, and discrete-valuation model suppliers remain
to be reconciled.  `cMCurveGoodOutsidePrimeSt` remains `M`; counts remain 30/36.  No Lean compilation
is claimed, and Schanuel remains untouched.

### `cMCurveGoodOutsidePrimeSt`: local minimal-model tranche (2026-11-24)

An additional 877 clean active lines take the field total to 2,782.  The repository proves a
general discrete-valuation minimality criterion by excluding every nonunit twelfth-power scaling
of the discriminant.  For the CM curve, the required exclusion follows from a prime-ideal argument:
the ideal generated by `sqrt(-p)` in the quadratic CM field has norm `p` and is prime; membership of
`p` in a cube above it would force ramification index greater than one, contradicting the supplied
unramifiedness theorem.

The analytic model is made integral by two complementary routes.  If `6` is a local unit, the
`j * Delta = c4^3` identity forces both short Weierstrass coefficients to be integral.  In residue
characteristic two or three, a finite Galois-stable odd-torsion family gives base-field symmetric
sums and an averaged integral variable change.  Exact valuations of odd-torsion derivatives and
the addition formula for `P(z)-P(2z)` construct a cube root of the discriminant valuation;
parity-dependent twelfth-power cancellation then supplies the twist scale.

The addition consists of nine valuation/minimal-model implementations with eight adapters and five
stable-torsion/prime-ideal/coordinate implementations with five adapters.  Targeted scans are clean.
Still-open descendants are the auxiliary stable-torsion construction, torsion-coordinate
integrality and derivative valuation, the class-field unramifiedness theorem, the CM
`j`-integrality chain, and analytic half-period identities.  The field remains `M`; counts remain
30/36.  No Lean compilation is claimed, and Schanuel remains untouched.

### `cMCurveGoodOutsidePrimeSt`: torsion-coordinate modular descent (2026-11-24)

The next 1,355 clean active lines raise the field total to 4,137.  An explicitly chosen odd torsion
order is a unit at the current valuation.  Kernel representatives for the conjugate multipliers
`a +/- sqrt(-p)` form a finite Galois-stable family, so symmetric coordinate expressions descend
to the base field.  A normalized full-kernel derivative product has valuation one; because all
individual normalized factors have valuation at most one, every odd-torsion derivative has the
exact expected valuation.  Duplication identities and averaged tangent slopes then give an
integral Weierstrass change of variables over the base field.

The underlying torsion integrality is traced through lattice normalization rather than assumed.
The proof scales an arbitrary period lattice to an upper-half-plane lattice, parametrizes all
`N`-torsion points by `(Z/NZ)^2`, transports `P`, `P'`, and the discriminant by homogeneity, and
realizes normalized torsion values and differences as modular families.  Integral q-expansion
coefficients plus integral CM `j` imply algebraic integrality of those values.

This tranche consists of eight stable-family/coordinate files with eight adapters, five direct
kernel/duplication/modular-torsion files with five adapters, and nine normalization, CM-`j`, and
torsion-enumeration files with six adapters.  Placeholder and declared-axiom scans are empty.  The
open boundary is now the modular-family q-expansion backend, the modular-polynomial CM-`j` proof,
analytic half-period products, and class-field unramifiedness.  The field remains `M`; counts remain
30/36.  No Lean compilation is claimed, and Schanuel remains untouched.

### `cMCurveGoodOutsidePrimeSt`: q-expansion and CM-value backend (2026-11-24)

Another 928 clean active lines take the field total to 5,065.  Explicit division-value and
Eisenstein series give the normalized torsion `P` q-expansion.  Row-sum formulas give the derivative
expansion, with the zero row removed by oddness and nonzero rows evaluated in closed form.  The
repository proves closure of q-expansions under all finite linear operations and proves algebraic
integrality of the scaled coefficients directly from root-of-unity and geometric-sum identities.

The transformation side is equally explicit.  Right actions of `SL(2,Z)` on torsion rows and
conjugate points are constructed and shown injective; lattice homogeneity yields the required
transformation laws for torsion `P` and `P'`.  Finite modular families are closed under algebra
operations, powers, finite sums/products, and pullback.  Symmetric polynomials over a modular orbit,
integral closure, and the period/discriminant twelfth-power relation then turn integral
q-expansions and integral `j` into integral normalized CM values.

For the CM `j` input, a determinant-`m` matrix is reduced to a triangular Hermite representative,
and the fixed CM point forces one modular-product factor to vanish.  The q-principle constructs the
modular polynomial with integral coefficients and integral inverse leading coefficient, from which
the root `j` is integral.  The count is ten implementation files plus eight statement adapters;
targeted scans are empty for `sorry`, `admit`, declared `axiom`, placeholder, `TODO`, and `FIXME`.

The immediate modular-family interface is now reconciled, but its row-sum/division-series,
symmetric-polynomial, reciprocity q-principle/CM-point/Hermite, analytic half-period, and class-field
descendants are not all source-closed.  `cMCurveGoodOutsidePrimeSt` therefore remains `M`; counts
remain 30/36.  No Lean compilation is claimed, and Schanuel remains untouched.

### `cMCurveGoodOutsidePrimeSt`: explicit torsion q-series closure (2026-11-24)

An additional 1,076 clean active lines take the field total to 6,141 and close the project-specific
q-series descendants down to Mathlib.  Uniform convergence near a real noninteger shift extends the
upper-half-plane square- and cube-row identities continuously to the real axis.  Shifted Eisenstein
expansions split into root-of-unity characters and nome powers; injective residue-class reindexing
separates the positive and negative rows, and absolute convergence justifies regrouping the Lambert
double series by divisors.

The remaining lattice identity is also proved rather than postulated.  The Weierstrass lattice sum
is transported to integer pairs and combined with the `G2` row.  Absolute summability of the
`e2Summand` family follows from an explicit geometric majorant, after which unconditional summation
identifies its integer sum with `G2`.  Thus both normalized torsion `P` and derivative q-expansions
now terminate in checked analytic series arguments.

The 1,076 lines comprise 505 immediate q-series and adapter lines, 304 Lambert/reindexing/lattice-row
and adapter lines, and 267 imported Legendre analytic/definition lines.  Placeholder and declared-
axiom scans are empty.  The remaining boundary is symmetric-polynomial integrality, the reciprocity
modular-polynomial backend, analytic half-period identities, and class-field unramifiedness.
`cMCurveGoodOutsidePrimeSt` remains `M`; counts remain 30/36.  No Lean compilation is claimed, and
Schanuel remains untouched.

### `cMCurveGoodOutsidePrimeSt`: symmetric-polynomial front end (2026-11-24)

Another 715 clean active lines take the field total to 6,856.  A product of linear factors over the
finite orbit gives a monic annihilating polynomial whose coefficients are elementary symmetric
sums.  The finite `SL(2,Z)` action reindexes those sums bijectively, while twelfth powers align the
family weights with powers of modular discriminant.  This reduces normalized CM-value integrality
to the level-one identity `f = Delta^w * P(j)` with subring-valued coefficients.

The q-expansion algebra behind the reduction is fully checked.  Its multiplication is the Cauchy
product justified by absolute convergence; constants, addition, subtraction, powers, and finite
sums/products follow.  A q-series produces an analytic unit-disk function and therefore the needed
differentiability and cusp boundedness.  Slash invariance then constructs the modular form, while
power-series uniqueness and injective level spreading identify its coefficients at level one.

The count is 99 elementary-symmetric entry/adapter lines, 290 orbit/coefficient-ring lines, 100
modular-form and level/uniqueness bridge lines, and 226 analytic q-expansion bridge lines.  Targeted
placeholder and declared-axiom scans are empty.  The remaining imported boundary is the reciprocity
q-principle, modular-form evaluation, `j`/`Delta` identities, and CM/Hermite construction, plus the
separate half-period and class-field chains.  The field remains `M`; counts remain 30/36.  No Lean
compilation is claimed, and Schanuel remains untouched.

### `cMCurveGoodOutsidePrimeSt`: reciprocity and CM-`j` closure (2026-11-24)

An additional 2,221 clean active lines take the field total to 9,077 and close the reciprocity
q-principle/CM-`j` branch.  The q-principle recursively subtracts a constant multiple of `E4^3`,
divides the zero-constant cusp form by `Delta`, and lowers the weight.  The proof constructs the
inverse of the integral unit factor in `Delta = q*u(q)`, so coefficient-ring membership and the
lowest nonzero coefficient survive division.  The output is `f = Delta^N * P(j)` with integral
coefficients, a degree bound, and controlled leading coefficient.

The Eisenstein and discriminant inputs are explicit integer q-series.  Absolute convergence and
evaluation are proved stable under Cauchy products, rescaling, and index expansion; analytic equality
on the punctured disk implies coefficientwise equality.  Each factor of `G_m` consequently has
cyclotomic coefficients and, for nonsquare `m`, a nonzero unit lowest term.  Bezout and Euclidean
division construct and uniquely characterize the triangular Hermite representatives, so `SL(2,Z)`
permutes the factors and gives the modular transformation law.

At a CM point the lattice multiplier produces an integer matrix whose determinant is the quadratic
norm.  Hermite reduction selects a factor that vanishes, and the q-principle produces an annihilating
polynomial for `j` with integral coefficients and integral inverse leading coefficient.  Thus the
CM `j` value is algebraically integral without an open project-local premise.

The count is 1,095 core reciprocity lines, 1,020 integral-series/convergence/factor-series suppliers,
and 106 permutation/factor-slash lines.  Previously counted `ModVanish`, `IsIntegralOfRoot`, and
`ModLatTau` are reused.  Targeted scans are clean.  Remaining open descendants are the analytic
half-period/kernel-translation branch and class-field unramifiedness.  The field stays `M`; counts
remain 30/36.  No Lean compilation is claimed, and Schanuel remains untouched.

### `cMCurveGoodOutsidePrimeSt`: half-period analytic closure (2026-11-24)

Another 1,107 clean active lines take the field total to 10,184 and close the analytic half-period/
kernel-translation branch.  The three nonzero half-period `P` values are the distinct roots of the
Weierstrass cubic; its factorization and discriminant identify the four translated `P'` product
with the elliptic discriminant.  The individual half-period translation formula is derived from the
addition law and `P'=0` at points of order two.

For a multiplier kernel, translation and negation explicitly permute a complete representative set.
The difference of the candidate products is an odd periodic function whose cubic principal part at
zero cancels.  After squaring, it is an even elliptic function.  The foundational files prove that
such functions are polynomials in `P` by cancelling poles and inducting on pole order.  Three
half-period roots and the pole-growth estimate then force that polynomial, and hence the original
function, to vanish.

The count is 227 entry/adapter lines, 347 direct analytic and finite-permutation supplier lines, and
533 foundational Weierstrass representation/addition lines.  Targeted scans are clean.  Only the
class-field unramifiedness chain remains open on the currently known field boundary.
`cMCurveGoodOutsidePrimeSt` remains `M`; counts remain 30/36.  No Lean compilation is claimed, and
Schanuel remains untouched.

### `cMCurveGoodOutsidePrimeSt`: class-field reconciliation and promotion (2026-11-24)

The final local-cube exclusion does not terminate in an open class-field premise.  Its nine-line
`HcfjHolds` bridge points to the ten-line `HilbertClassFieldJ` wrapper, which derives the required
statement from `published_results_first.complexMultiplicationJSt`.  That field is already `A`: its
audited descendants prove that the modulus-one ray class field is everywhere unramified and maximal,
identify Artin with ideal-class Frobenius, and use the implemented Chebotarev theorem to generate the
Hilbert class field by the CM `j` value.  The ten-line wrapper and the full class-field chain are
therefore reused without double counting; only the new nine bridge lines are added.

The field total is consequently 10,193 clean active lines.  Every root input now terminates in an
audited source chain: CM lattice and `j` integrality, finite-field square representatives, derivative
products and half-period identities, modular-family q expansions and symmetric-polynomial
integrality, reciprocity q-principle, stable odd-torsion coordinate descent, discrete-valuation
minimality, and class-field unramifiedness.  Targeted scans of the final wrappers find no placeholder
or declared axiom.

`published_results_eigen.cMCurveGoodOutsidePrimeSt` is promoted from `M` to `A`.  Remaining M counts
are 30 in `published_results_first` and 35 in `published_results_eigen`, abbreviated 30/35.  No Lean
compilation is claimed, and Schanuel remains untouched.

### `weberRayFieldSt`: root and fixed-field front end (2026-11-24)

The first tranche for the next field contains 488 clean active lines: its 17-line proposition, the
469-line implementation, and the two-line package adapter.  The implementation proves that the
field generated by the level-`n` Weber set equals the modulus-`n` ray class field and then transports
the standard number-field, abelian-Galois, and ray-field instances across that equality.

The field equality is established through automorphism fixed sets.  Artin reciprocity represents an
automorphism by an idele.  The main CM theorem shows congruence-subgroup ideles fix every Weber value;
in the reverse direction, fixed Weber values imply fixed `j`, give a standard-open representative,
and use a level torsion point to construct a diagonal unit correction.  Local valuation inequalities
then place the corrected idele in the congruence subgroup.  The discriminant bound removes the
`j=0,1728` cases through primitive-root/cyclotomic discriminant calculations.

Targeted scans are clean.  Still-open descendants are the project-local `JugendtraumGalois` CM
transport, complete-splitting/stabilizer counts, Bauer comparison, and the associated class-field/
Chebotarev suppliers.  Already audited global Artin reciprocity and lattice uniqueness are reused.
`weberRayFieldSt` remains `M`; counts remain 30/35.  No Lean compilation is claimed, and Schanuel
remains untouched.

### `weberRayFieldSt`: CM transport, splitting counts, and Bauer front end (2026-11-24)

The next 2,260 clean source lines raise the field total from 488 to 2,748.  The fixed-field branch
is not an opaque appeal to complex multiplication: equality of intermediate fields is reduced to
equality of their fixing automorphisms, Artin surjectivity supplies an idele for each automorphism,
and the main CM theorem transports analytic uniformizations and Weber values.  Fixing the CM
`j`-value is converted into a standard-open idele representative through the Hilbert class field.
The underlying suppliers explicitly compare uniformizations by lattice homothety, compute idele
actions on fractional-ideal torsion quotients, and characterize elements fixed by all complex
automorphisms.

The splitting side is also source-visible.  Complete splitting is equivalent to the number of
primes above reaching the extension degree; in the ray field this is converted by Frobenius and
Artin characters into a principal generator congruent to one modulo `n`.  Bauer comparison then
turns equality of splitting behavior outside a finite exceptional set into inclusion of fields.
Its analytic contradiction uses the logarithmic divergence of the prime-ideal sum at `s = 1`,
while the contribution from prime ideals whose absolute norm is not prime is bounded by a
degree-controlled comparison with the convergent square series.

Two imports initially suspected of being only transitive are active.  `DegreeOneDensity` supplies
the complete-splitting/cardinality equivalence used in `ncard_rayClassField_iff`.
`MemConnectedComponentOfOneOfPos` supplies the explicit implication from global Artin reciprocity
to the ray-class-field statement invoked in `isRay_rayClassField`; it constructs the idelic ray
subgroup, proves its openness, and identifies its kernel with ray-principal ideals.

The 2,260 lines consist of 687 immediate CM/splitting/Bauer files, 579 CM uniformization, idele,
Hilbert-class-field, and fixed-element suppliers, 172 prime-sum and non-prime-norm summability
suppliers, 381 degree-one-density lines, and 441 Artin-to-ray-class-field lines.  Targeted scans are
clean.  The remaining boundary is their deeper main-CM, ray-class Artin, prime-zeta, ideal-character,
and idelic-topology imports, with already audited global Artin reciprocity and class-field material
to be reconciled without double counting.  `weberRayFieldSt` remains `M`; counts remain 30/35.  No
Lean compilation is claimed, and Schanuel remains untouched.

### `weberRayFieldSt`: CM, prime-density, and idelic ray machinery (2026-11-24)

The next imported layer contributes 4,660 clean lines and raises the field total from 2,748 to
7,408.  The main CM theorem first proves finiteness of the unit group of an imaginary quadratic
field.  Level-by-level CM transport gives compatible analytic uniformizations on factorial torsion;
an infinite-fiber argument for the finite unit group selects one uniformization valid on every
torsion level, and lattice discreteness proves its uniqueness.  Equality of Weber values is proved
to be exactly an orbit relation for short-Weierstrass automorphisms, including the exceptional
orders four and six.

The class-field comparison is similarly explicit.  Ray class fields are built from open finite-
index idelic norm subgroups, the Artin equivalence sends prime classes to arithmetic Frobenius, and
complete splitting is reduced to triviality of that class.  The Hilbert-class Artin action is
identified on a positive-density set of degree-one Frobenius elements and hence globally.  Complex
fixed elements are handled by extending isomorphisms across transcendence bases, so the descent
argument covers algebraic and transcendental elements separately.

On the Bauer side, nontrivial ideal-character `L`-functions are continued and shown nonzero at one.
Finite-character orthogonality then shows that the reciprocal-norm series in every ray class must
diverge.  Independently, the positive Dirichlet-series expansion of Dedekind zeta and finite Euler
products bound its logarithm by the prime-ideal sum up to an absolutely summable quadratic error,
giving the required `-log(s-1)` divergence.  The semilocal splitting file identifies complete
splitting with every completed factor having degree one.

The Artin-to-ray construction does not assume an idelic kernel description.  Pointwise valuations
reconstruct a fractional ideal from a finite idele; strong approximation identifies global quotient
spaces with direct sums of local quotients; and every quotient linear equivalence is represented by
a unique idele multiplier.  Positivity at real places puts diagonal units in the connected component
of one, while open valuation balls give openness of the ray subgroup.  Decomposition/inertia lifts
and local-uniformizer Frobenius then identify the Artin kernel with ray-principal ideals.

The 4,660 lines comprise 1,205 CM/ray/fixed-field files, 1,196 prime-density and zeta files, 105
semilocal splitting lines, and 2,154 Artin, inertia, connected-component, and idelic-linearization
lines.  Targeted scans are clean.  Newly exposed boundaries include `MainTheoremLevel`, the Weber
function core, ray/local class-field existence, Hilbert-class-field models and Chebotarev, global
symbol reciprocity, four ideal-character continuation suppliers, ray partial-zeta/nonvanishing
suppliers, and the valuation/strong-approximation and connected-component inputs.  The field remains
`M`; counts remain 30/35.  No Lean compilation is claimed, and Schanuel remains untouched.

### `weberRayFieldSt`: low-fanout CM analytic closure (2026-11-24)

Another 902 clean lines raise the field total from 7,408 to 8,310.  The levelwise CM theorem embeds
the needed torsion and roots of unity into a finite Galois model field, chooses a degree-one prime
outside all bad sets, compares its arithmetic Frobenius with the class-group action, and combines
the resulting local variable change with the explicit idelic diagonal correction.  This supplies
the factorial-torsion compatibility used by the preceding infinite-fiber argument.

The Weber function core proves its exact scaling laws under short-Weierstrass variable changes.
The idelic action file reconstructs local fractional-ideal lattices from valuations and proves that
idele multiplication transports every local ideal exactly.  Finite-adele approximation solves
simultaneous local congruences by a global field element.  Finally, the Hilbert-model file places all
CM `j`-models and all pairwise isogenies in one finite Galois extension by adjoining finitely many
fields and then taking a Galois closure.

The five files are `MainTheoremLevel` (230), `WeberFunction` (164), `IdeleAction` (278), adelic
`Approximation` (92), and `HilbertClassFieldModels` (138).  Targeted scans are clean.  Their newly
visible boundaries are the four main-theorem assembly/model/field/bad-prime suppliers, variable-
change points, the basic idele action and valuation-count layer, the simultaneous valuation
approximation theorem, and the Frobenius-at-primes CM file.  `weberRayFieldSt` remains `M`; counts
remain 30/35.  No Lean compilation is claimed, and Schanuel remains untouched.

### `weberRayFieldSt`: main-CM assembly and field control (2026-11-24)

Another 678 clean lines raise the field total from 8,310 to 8,988.  `MainTheoremAssembly` transports
the chosen CM isogeny, local variable changes, and idelic lattice equality through base change and
then checks the required torsion points coordinate by coordinate.  `MainTheoremFields` proves that
torsion coordinates are algebraic by contradiction: a transcendental coordinate would be movable
to infinitely many integer translates while the fixed-order torsion subgroup is finite.  It then
adjoins all coordinates into one finite extension and uses positive-density Chebotarev to realize a
prescribed Galois element as arithmetic Frobenius outside any finite bad set.

`MainTheoremModels` proves short models commute with field embeddings and places all finitely many
CM models and pairwise isogenies in a common finite Galois extension.  `BadPrimesFinite` pushes a
cofinite good-property set upstairs down to a finite exceptional set downstairs.  Previously
counted Hilbert-model, Hilbert-Artin, fixed-element, and idele suppliers are reused.

The new count is 277 assembly lines, 161 short-model lines, 213 torsion/field/Frobenius lines, and
27 bad-prime descent lines.  Scans are clean.  The remaining direct boundary is
`MainTheoremLattice`, `MainTheoremFrobenius`, analytic-uniformization classification, supersingular
reduction, good reduction almost everywhere, and function-field integrality.  The field remains
`M`; counts remain 30/35.  No Lean compilation is claimed, and Schanuel remains untouched.

### `weberRayFieldSt`: lattice/Frobenius analytic bridge and reduction criteria (2026-11-24)

Another 1,366 clean lines raise the field total from 8,988 to 10,354.  `MainTheoremLattice` turns
equality of homomorphism constant sets into equality of CM ideal lattices, forcing the scalar in the
analytic point map to be the embedded image of a CM unit.  `MainTheoremFrobenius` reduces the CM
isogeny at a degree-one prime, separates off Frobenius, classifies the remaining degree-one map as
scaling by a twelfth root of unity, lifts that root locally, and uses injective prime-to-`p` torsion
reduction to recover equality of point maps in characteristic zero.

`AnalyticUniformizationClassification` proves the analytic rigidity used above.  Its coordinate
functions are meromorphic; the quotient of the derivative of the first coordinate by twice the
second has nonnegative order both at and away from the lattice.  Periodicity therefore makes the
quotient constant.  Integration identifies the map with a scaled-and-translated standard
uniformization, and compatibility with addition puts the translation in the lattice.  This yields
the variable-change classification and the lattice-preserving comparison scalar.

`Supersingular` connects the geometric definition to trivial `p`-torsion, pure inseparability of
the multiplication-by-`p` function-field extension, and inseparable degree `p^2`, while deriving
the cyclic ordinary `p^r`-torsion alternative.  `GoodReductionAlmostAll` places a finite family in
integral elliptic models outside finitely many primes and keeps distinct `j`-invariants distinct
after reduction.  `FunctionFieldIntegral` is presently a small equality-transport layer for affine
function fields.

The six counts are 162, 276, 552, 260, 90, and 26 lines respectively.  Targeted scans are clean.
The newly exposed boundary consists of `FrobeniusAtPrimes`, the two degree-one automorphism files,
`MainTheoremPointHom`, `MainTheoremReduction`, `TorsionReduction`, `TateCharpoly`, base analytic
uniformization, dual-isogeny existence, prime localization, and Gauss reduction.  The field remains
`M`; counts remain 30/35.  No Lean compilation is claimed, and Schanuel remains untouched.

### `weberRayFieldSt`: Frobenius descent and reduction infrastructure (2026-11-24)

Another 2,434 clean lines raise the field total from 10,354 to 12,788.  Arithmetic Frobenius is
extended to the prime localization with its norm-power residue action.  The inverse-prime lattice
condition descends the CM isogeny, puts its inverse constant in the maximal ideal, identifies its
degree with the prime norm, and factors its reduction into relative Frobenius followed by a degree-
one isogeny.  Distinct reduced `j`-invariants then turn equality of residue actions into equality of
the Artin and CM prime classes outside a finite exceptional set.

The degree-one and point-hom files classify the remaining isogeny as weighted coordinate scaling,
force the scale to have twelfth power one, uniquely lift the residue root, and promote formulas on
generic points to formulas on all points.  Reduction is shown compatible with both variable changes
and arithmetic Frobenius.  Injectivity on prime-to-residue-characteristic torsion is obtained by
rescaling a hypothetical nonintegral torsion point to a singular cubic and using its cusp map.

On the linear side, the endomorphism action on the rank-two Tate module has determinant equal to
isogeny degree by Weil-pairing covariance and trace equal to the quadratic degree pairing, yielding
the explicit characteristic polynomial.  On the analytic side, the standard Weierstrass
uniformization is checked at affine and infinite charts and transported through variable changes
and lattice homotheties.  The dual-isogeny file constructs the dual at function-field level and
proves both multiplication compositions.  Prime localization and the Gauss DVR tie together the
integral coordinate ring, generic function field, residue field, and reduced function field.

The eleven file counts are 561, 128, 57, 94, 160, 212, 256, 287, 317, 57, and 305 lines.  Scans are
clean.  Beyond the already counted bad-prime file, the new boundary is the Frobenius local/isogeny
pair, algebraicity descent, degree-one automorphisms, supersingular power fields, the lower reduction
stack, Kodaira-Neron and singular cubics, dual quadratics and Tate Weil pairing, CM class action and
`j` homothety, elliptic constants, separable/Frobenius isogeny decomposition, and function-field
points.  The field remains `M`; counts remain 30/35.  No Lean compilation is claimed, and Schanuel
remains untouched.

### `weberRayFieldSt`: inseparability, explicit special fibers, and Tate structure (2026-11-24)

Another 3,434 clean lines raise the field total from 12,788 to 16,222.  CM lattice symmetry and dual
composition identify the prime-action isogeny's degree with the prime ideal norm, while coefficient-
wise Galois descent places its coordinate functions over the chosen model field.  Kernel translations
then identify the separable fixed field and prove
`degree = inseparable degree * card(point kernel)`, with the inseparable factor a characteristic
power.  Relative Frobenius is constructed explicitly and its function-field image is the power
subfield.

Valuations force a degree-one isogeny into weighted short-model scaling, and base-change descent
recovers the scale over the original field.  The reduction stack commutes generic-point evaluation,
constant translations, variable changes, and isogeny maps through the Gauss DVR.  Explicit
Kodaira-Neron formulas preserve the group law and identity component.  Cuspidal and nodal special
fibers are identified with additive, multiplicative, or norm-one groups, providing the actual
torsion obstruction.

On the Tate side, isogeny degree is organized as a quadratic form whose bilinear companion comes
from dual compositions; Weil pairing provides its determinant behavior.  On the analytic side,
equal `j` invariant is proved equivalent to lattice homothety using Eisenstein/Laurent expansions,
analytic continuation, and pole orders.  Generic function-field points and their evaluation maps
are constructed directly, including the degree-two extension over the `x` field.

The twenty files total 3,434 lines and their scans are clean.  The new boundary consists of the
Galois/descent and degree-one foundations, the lower reduction and formal-group stack, split
Kodaira-Neron and dual-Weil/Tate determinant modules, analytic algebraicity and `j` surjectivity,
uniformization Eisenstein series and elliptic functions, differential separability, isogeny-point
machinery, and kernel-cardinality foundations.  Reused files are not recounted.  The field remains
`M`; counts remain 30/35.  No Lean compilation is claimed, and Schanuel remains untouched.

### `weberRayFieldSt`: differential and analytic/base-change bridges (2026-11-24)

Another 1,342 clean lines raise the field total from 16,222 to 17,564.  Isogeny separability is made
equivalent to nonzero invariant-differential pullback, and the pullback scalar is descended from an
algebraic closure to the ground field.  Dual isogenies, degree, and multiplication compositions are
stable under that descent.  Lattice homomorphisms are identified with algebraic homomorphisms and
their kernels with explicit lattice quotients.

The analytic support constructs the compact torus and finite singular-orbit control.  Modular `j`
surjectivity follows because its image is both open and closed, with closedness supplied by a compact
fundamental-domain truncation and cusp growth.  The Galois action on all CM `j` values is organized
as a class-group homomorphism.  Reduction functoriality, Tate pairing determinant identities, and
the full variable-change slope formula fill the remaining local interfaces in this tranche.

The eleven files total 1,342 lines and scans are clean.  Open imports are the lower Tate-module,
reduction-torsion/points, algebraicity-class/converse, base-change degree/descent, differential,
dual-descent-field, and `JInvariant` modules.  The field remains `M`; counts remain 30/35.  No Lean
compilation is claimed, and Schanuel remains untouched.

### `weberRayFieldSt`: descent fields and degree-one isogenies (2026-11-24)

Another 885 clean lines raise the field total from 17,564 to 18,449.  A transcendence-basis free
compositum makes addition-law compatibility descend through base change and reconstructs the
ground-field isogeny from its mapped coordinate functions.  Galois-fixed rational functions have
algebraic coefficients; adjoining the finitely many coefficients gives a finite intermediate model,
and over a number field gives a number-field model.  The same layer descends fixed constant points
and proves injectivity of isogeny transport.

Valuation bounds then make a degree-one isogeny a weighted variable change, so its source and target
have equal `j`.  A characteristic-`p`, degree-`p` isogeny with zero differential factors through
relative Frobenius and this degree-one classification, producing the Frobenius-power relation on
`j`.  The three files total 885 lines and scans are clean.  The newly exposed boundary is
`BaseChangeGalois`, the inseparable-Frobenius factorization and ramification modules, the divisor
translation/valuation/Picard modules, and `VariableChangePoints`.  The field remains `M`; counts
remain 30/35.  No Lean compilation is claimed, and Schanuel remains untouched.

### `weberRayFieldSt`: reduction and invariant differentials (2026-11-24)

Another 1,151 clean lines raise the field total from 18,449 to 19,600.  Coordinate evaluation extends
locally to the Gauss ring and its residue map is evaluation at the reduced generic point.  A direct
valuation-normalized chord-and-tangent argument proves that good-reduction point reduction is a
group homomorphism.  The generic map of an isogeny remains nonzero after reduction by comparison
with the dual and multiplication by its nonzero degree; reduced isogenies consequently preserve
composition and multiplication maps.

The invariant derivation is encoded by a square-zero extension, transported to the Gauss ring, and
shown compatible with both fraction-field inclusion and residue.  Hence the reduced invariant-
differential scalar is the residue of an integral representative upstairs.  The four files total
1,151 lines and scans are clean.  The open direct boundary is `ReductionNonconstant`,
`FormalGroupReduction`, and `ReductionDegree`; already audited imports are not recounted.  The field
remains `M`; counts remain 30/35.  No Lean compilation is claimed, and Schanuel remains untouched.

### `weberRayFieldSt`: the `E0/E1` reduction layer (2026-11-24)

The 888-line `FormalGroupReduction` supplier raises the field total from 19,600 to 20,488.  It
constructs the nonsingular-reduction subgroup `E0`, proves that reduction is additive there, and
identifies the kernel with the formal-neighbourhood subgroup `E1`.  Surjectivity onto the reduced
curve is proved by Hensel lifting in the coordinate whose partial derivative is a unit, yielding the
explicit quotient equivalence `E0 / E1 ≃ E_tilde(k)`.

The file is clean and closes the immediate `ReductionPoints` import.  Its direct lower boundary is
`FormalGroupFiltration`, which contains the deeper formal parameter and filtration facts used here.
The field remains `M`; counts remain 30/35.  No Lean compilation is claimed, and Schanuel remains
untouched.

### `weberRayFieldSt`: function-field symmetries and arithmetic counts (2026-11-24)

Eight files add 2,269 clean lines, taking the field total from 20,488 to 22,757.  Weber-function
fibres are classified as short-model automorphism orbits, while coefficientwise Galois action is
lifted through the coordinate and function fields and shown to conjugate translations correctly.
A single two-generic-point identity is specialized and cancelled to prove the full universal
addition law.  Translation conjugacy then constructs the isogeny point homomorphism and embeds its
kernel into function-field automorphisms.

Divisor pullback and Weil pairing characterize dual isogenies and make duality additive on Hom
groups.  Tate coordinate changes identify the split multiplicative component group with
`ZMod(v(Delta))`.  Laurent-ODE recursion expresses even Eisenstein series polynomially in `g2,g3`
and proves their scaling law.  Finally, division polynomials and a separable regular fibre prove the
exact prime-to-characteristic count `card(E[n]) = |n|^2`.

The files total 2,269 lines and scans are clean.  The open direct boundary is the Weber-function,
Galois-torsion/divisor-pullback, dual-isogeny/reduction-torsion/fixed-field, ramification/Weil-pairing,
Kodaira-Neron-Tate, elliptic-rational/uniformization-addition, and division-point layers.  The field
remains `M`; counts remain 30/35.  No Lean compilation is claimed, and Schanuel remains untouched.

### `weberRayFieldSt`: formal kernel and degree-preserving reduction (2026-11-24)

Another 938 clean lines raise the field total from 22,757 to 23,695.  Evaluation of the formal
Weierstrass series constructs an explicit additive equivalence from maximal-ideal points of the
formal group to the reduction kernel `E1`.  The imported formal torsion result then makes reduction
an equivalence on torsion of order invertible in the residue field.

On function fields, a special-fibre basis is lifted to the Gauss ring and shown linearly independent
upstairs by a minimal-valuation reduction argument.  Thus reduced isogeny degree cannot increase;
applying the inequality to the dual and comparing the multiplication composition proves exact
degree preservation.  The four files total 938 lines and scans are clean.  The direct lower boundary
is `FormalGroupIdeal`, `FormalGroupTorsion`, `ReductionComp`, and `RespectsAddGeneric`.  The field
remains `M`; counts remain 30/35.  No Lean compilation is claimed, and Schanuel remains untouched.

### `weberRayFieldSt`: formal evaluation and compositional reduction (2026-11-24)

Another 674 clean lines raise the field total from 23,695 to 24,369.  Convergent adic evaluation
turns abstract formal-group identities into an additive group on maximal-ideal points.  A formal
homomorphism with unit linear coefficient has an inverse whose evaluation proves multiplication by
an invertible integer bijective on that group and on `E1`.

Reduction is shown to commute with the generic point, integer multiples, generic evaluation, and
composition.  Finally, a nonzero universally additive map is proved nonconstant by descending any
algebraic coordinates to the ground field and applying the two-generic-point identity.  The four
files total 674 lines and scans are clean.  The direct lower boundary is `FormalGroupInverse`, local
formal-group `Basics`, `ReductionIsogeny`, and `DivisorsTranslate`.  The field remains `M`; counts
remain 30/35.  No Lean compilation is claimed, and Schanuel remains untouched.

### `weberRayFieldSt`: formal isomorphisms and translated divisors (2026-11-24)

Another 1,310 clean lines raise the field total from 24,369 to 25,679.  Formal-group homomorphisms
are organized into Hom groups and endomorphism rings, with invertibility equivalent to a unit linear
coefficient.  The explicit elliptic formal inverse is proved universally and specialized to all
commutative rings.

Function-field translation is constructed from the translated generic point; explicit coordinate
and valuation estimates identify translated infinity valuation with point valuation.  The reduction
layer then transports the universal addition identity and constructs an additive map on isogeny Hom
groups.  The four files total 1,310 lines and scans are clean.  The direct lower boundary is
`FormalGroupLaw`, local formal-group `Inverse`, `ReductionRespectsAdd`, `DivisorsValuation`, and
`Isogeny`.  The field remains `M`; counts remain 30/35.  No Lean compilation is claimed, and
Schanuel remains untouched.

### `weberRayFieldSt`: formal-law and divisor-valuation foundations (2026-11-24)

Another 1,701 clean lines raise the field total from 25,679 to 27,380.  The elliptic formal law is
proved associative and commutative by embedding formal points into genuine curve points over a
fraction field and then descending from the universal five-parameter Weierstrass model.  Abstract
formal inverses are constructed independently as unique fixed points of an order-raising
contraction.

The reduction layer identifies two lifted Gauss-generic points with the two universal generic
points on the special fibre, supplying the transport needed for reduced addition.  The valuation
layer reconstructs a height-one prime from the elements of value below one and proves the original
valuation is a positive integral power of its discrete valuation; a separate normalization theorem
uniquely identifies the valuation at infinity.  Finally, multiplication rational maps are packaged
as isogenies and proved to have degree `|n|^2` using division polynomials.

The five files total 1,701 lines and scans are clean.  The direct lower boundary is elliptic
`FormalGroup`, local formal-group `Truncation`, complex-multiplication `BaseChange`, and
`DivisorsOrd`; audited imports are not recounted.  The field remains `M`; counts remain 30/35.  No
Lean compilation is claimed, and Schanuel remains untouched.

### `weberRayFieldSt`: formal parameters and point-order infrastructure (2026-11-24)

Another 1,036 clean lines raise the field total from 27,380 to 28,416.  The Weierstrass parameter
series is obtained from an order-raising fixed point, and explicit divided-difference/secant
formulas produce the formal addition series together with base-change and low-order control.
Substitution estimates quantify exactly how input congruence raises output congruence.

Function fields and isogenies are transported compatibly through scalar extension, including
pullback, composition, and multiplication.  Polynomial norm degrees define and compute the
infinity valuation, while fractional-ideal counts provide the matching orders at affine points.
The four files total 1,036 lines and scans are clean.  The direct lower boundary is
`ExistsUniqueFixedPoint` and `DivisorsNorm`; the other imports were already audited.  The field
remains `M`; counts remain 30/35.  No Lean compilation is claimed, and Schanuel remains untouched.

### `weberRayFieldSt`: fixed-point and norm-count foundations (2026-11-24)

Another 175 clean lines raise the field total from 28,416 to 28,591.  The contraction fixed point is
constructed coefficientwise from stabilized iterates, with existence and uniqueness both proved by
power-series extensionality.  Relative ideal norms then turn principal norm degree into the finite
sum of height-one-prime multiplicities.  The only new direct boundary is `Divisors`; the fixed-point
file imports only Mathlib.  The field remains `M`; counts remain 30/35.  No Lean compilation is
claimed, and Schanuel remains untouched.

### `weberRayFieldSt`: affine point/prime correspondence (2026-11-24)

The clean 186-line `Divisors` file raises the field total from 28,591 to 28,777.  It proves that
nonsingular affine points correspond bijectively to height-one primes of the coordinate ring and
that localization at each such point ideal is a DVR, furnishing the Dedekind-domain structure used
by the valuation and divisor layers.  Its only non-Mathlib import is the already audited
`FunctionFieldPoint`, so this branch is closed.  The field remains `M`; counts remain 30/35.  No
Lean compilation is claimed, and Schanuel remains untouched.

### `weberRayFieldSt`: modular and inseparable CM support (2026-11-24)

Four previously open files add 468 clean lines, raising the field total from 28,777 to 29,245.
They identify lattice and modular `j`, prove its modular invariance, transport nonsingular points
through variable changes, factor nonseparable isogenies through relative Frobenius, and identify
the CM Galois class through homomorphism lattices.  The new direct boundary is `DualDescent` and
`Algebraicity`; other imports were already audited.  The field remains `M`; counts remain 30/35.
No Lean compilation is claimed, and Schanuel remains untouched.

### `weberRayFieldSt`: dual descent and CM algebraicity (2026-11-24)

Another 191 clean lines raise the field total from 29,245 to 29,436.  Dual isogenies are descended
from the algebraic closure with addition, both composition identities, and degree preserved.
Complex automorphisms act on CM curve classes, whose injective `j` invariant has finite conjugate
range, proving CM `j` algebraic and producing a model over its simple field.  The direct lower
boundary is `DualDescentBase`, `AlgebraicityHom`, and `AutCFixed`; the other import was already
audited.  The field remains `M`; counts remain 30/35.  No Lean compilation is claimed, and
Schanuel remains untouched.

### `weberRayFieldSt`: dual pullback and fixed-field support (2026-11-24)

Another 502 clean lines raise the field total from 29,436 to 29,938.  The descended dual pullback is
defined from the multiplication map inside the original isogeny's function-field range and matched
with the algebraic-closure dual.  Fixed elements are characterized by explicit extensions of root
conjugacies or transcendence-basis permutations.  Isogeny Hom groups, endomorphism rings, and
differential constants are then transported through coefficient-field isomorphisms and matched to
analytic lattice homomorphisms.

The direct lower boundary is `DualDescentField`, `BaseChangeDegree`,
`ExistsRingEquivExtendOfIsTranscendenceBasis`, `ClassGroupAction`, and `Endomorphisms`.  The field
remains `M`; counts remain 30/35.  No Lean compilation is claimed, and Schanuel remains untouched.

### `weberRayFieldSt`: automorphism extension and endomorphisms (2026-11-24)

Another 121 clean lines raise the field total from 29,938 to 30,059.  Field isomorphisms are
extended from matched transcendence bases through algebraic-closure uniqueness, while the Hom-level
dual, degree, trace, and point action are packaged into the isogeny endomorphism ring.  These two
branches close; the remaining direct boundary is `DualDescentField`, `BaseChangeDegree`, and
`ClassGroupAction`.  The field remains `M`; counts remain 30/35.  No Lean compilation is claimed,
and Schanuel remains untouched.

### `weberRayFieldSt`: descent, degree, and class-group action (2026-11-24)

Another 755 clean lines raise the field total from 30,059 to 30,814.  Linear disjointness and a
basis-coordinate projection descend function-field range membership.  The negation-fixed subfield
and rational-function degrees prove isogeny degree invariant under scalar extension.  CM curve
classes are identified with the ideal class group, producing its free transitive action and the
normalized CM endomorphism embedding.

The direct lower boundary is `DifferentialBaseChange` and `ClassGroupActionLattice`; other imports
were already audited.  The field remains `M`; counts remain 30/35.  No Lean compilation is claimed,
and Schanuel remains untouched.

### `weberRayFieldSt`: differential transport and ideal lattices (2026-11-24)

Another 656 clean lines raise the field total from 30,814 to 31,470.  Function-field base change is
shown compatible with generic points, isogenies, Kähler differentials, invariant differentials,
and pullback coefficients.  Fractional ideals are converted into rank-two complex lattices, with
their endomorphism rings and class-group equality characterized exactly.

The direct lower boundary is `DifferentialConstant` and `ClassGroupActionIso`; the latter still
lacks an independent audit record.  The field remains `M`; counts remain 30/35.  No Lean
compilation is claimed, and Schanuel remains untouched.

### `weberRayFieldSt`: differential constants and endomorphism rings (2026-11-24)

Another 369 clean lines raise the field total from 31,470 to 31,839.  Translation invariance and
infinitely many curve points force every isogeny differential coefficient into the ground field.
Variable changes conjugate algebraic endomorphism rings, while analytic uniformization identifies
the differential-constant map's range exactly with the lattice endomorphism ring.

The sole still-open direct boundary is `Differential`; other imports were already audited.  The
field remains `M`; counts remain 30/35.  No Lean compilation is claimed, and Schanuel remains
untouched.

### `weberRayFieldSt`: invariant differential and pullback coefficient (2026-11-24)

The clean 536-line `Differential` file raises the field total from 31,839 to 32,375.  Explicit chord
and tangent calculations prove point differentials additive.  Separability makes the generic
invariant differential nonzero and a generator of the Kähler module, so every isogeny pullback has
a unique scalar coefficient with the expected addition and multiplication formulas.

The sole new direct boundary is `KaehlerPlace`; the other imports were already audited.  The field
remains `M`; counts remain 30/35.  No Lean compilation is claimed, and Schanuel remains untouched.

### `weberRayFieldSt`: function-field differential orders (2026-11-24)

The clean 219-line `KaehlerPlace` file raises the field total from 32,375 to 32,594.  Separating
elements generate the one-dimensional Kähler module, and every place receives a uniformizer whose
differential is nonzero.  This gives a well-defined local differential order with the required
scalar law.  The sole new direct boundary is `PlaceBridge`.  The field remains `M`; counts remain
30/35.  No Lean compilation is claimed, and Schanuel remains untouched.

### `weberRayFieldSt`: places and model centers (2026-11-24)

The clean 372-line `PlaceBridge` file raises the field total from 32,594 to 32,966.  Places
containing a Dedekind model are identified with its height-one primes through mutually inverse
valuation-subring and center constructions.  Separating elements give the corresponding integral-
closure model and identify their zero places with primes containing the element.  The sole new
direct boundary is `PlaceSum`.  The field remains `M`; counts remain 30/35.  No Lean compilation is
claimed, and Schanuel remains untouched.

### `weberRayFieldSt`: ramification and inertia over places (2026-11-24)

The clean 358-line `PlaceSum` file raises the field total from 32,966 to 33,324.  Extending places
are identified with primes in the integral closure above the original maximal ideal, with their
ramification and inertia degrees matched.  Finiteness and the exact weighted degree sum follow from
the Dedekind extension formula.  The sole new direct boundary is `PlaceAbove`.  The field remains
`M`; counts remain 30/35.  No Lean compilation is claimed, and Schanuel remains untouched.

### `weberRayFieldSt`: extending places and local degrees (2026-11-24)

The clean 242-line `PlaceAbove` file raises the field total from 33,324 to 33,566.  Every place is
extended to the larger field, and the resulting local map gives the valuation, ramification,
inertia, and place-degree multiplication formulas.  The sole new direct boundary is `PlaceBasic`.
The field remains `M`; counts remain 30/35.  No Lean compilation is claimed, and Schanuel remains
untouched.

### `weberRayFieldSt`: algebraicity through places (2026-11-24)

The clean 119-line `PlaceBasic` file raises the field total from 33,566 to 33,685.  It proves an
element is algebraic over the constant field exactly when it belongs to every place, establishes
place existence and inclusion rigidity, and embeds the algebraic constant closure into residue
fields.  The sole new direct boundary is `PlaceDefs`.  The field remains `M`; counts remain 30/35.
No Lean compilation is claimed, and Schanuel remains untouched.

### `weberRayFieldSt`: foundational place theory (2026-11-24)

The clean 490-line `PlaceDefs` file raises the field total from 33,685 to 34,175.  Valuation and
residue-class independence prove every function-field place ring is a DVR with finite residue
degree.  Its maximal ideal supplies a normalized surjective real valuation, integer order,
uniformizer, and all order arithmetic.  The file imports only Mathlib, closing the complete
place/Kähler branch.  The field remains `M`; counts remain 30/35.  No Lean compilation is claimed,
and Schanuel remains untouched.

### `weberRayFieldSt`: analytic/algebraic Hom converse (2026-11-24)

The clean 176-line `AnalyticAlgebraicConverse` file raises the field total from 34,175 to 34,351.
The invariant-differential constant of an algebraic Hom map is proved to be a genuine lattice
homomorphism, and every algebraic map is recovered by analytic `latticeToHom`, compatibly with
addition, composition, and point action.  The new direct boundary is
`AnalyticAlgebraicIsogeny`; the other import was already audited.  The field remains `M`; counts
remain 30/35.  No Lean compilation is claimed, and Schanuel remains untouched.

### `weberRayFieldSt`: analytic lattice maps as isogenies (2026-11-24)

The clean 309-line `AnalyticAlgebraicIsogeny` file raises the field total from 34,351 to 34,660.
Elliptic-function coordinates attached to a lattice scalar are descended to the source function
field, proved universally additive on two independent points, and packaged as an isogeny whose
differential constant is that scalar.  The new direct boundary is
`AnalyticAlgebraicIndependent` and `AnalyticAlgebraicUnivAdd`; other imports were already audited.
The field remains `M`; counts remain 30/35.  No Lean compilation is claimed, and Schanuel remains
untouched.

### `weberRayFieldSt`: analytic independence for universal addition (2026-11-24)

The clean 206-line `AnalyticAlgebraicIndependent` and 72-line `AnalyticAlgebraicUnivAdd` files raise
the field total from 34,660 to 34,938.  Irrational translation supplies a point avoiding finitely
many singular orbits; a unique lowest-pole-order argument proves the translated Weierstrass germ
transcendental over the evaluated function field.  This extends the embedding to the universal
two-point field and transports generic analytic addition to the universal algebraic identity.
`RespectsAddUniversal` was already audited; the sole new direct boundary is
`AnalyticAlgebraicPoints`.  The field remains `M`; counts remain 30/35.  No Lean compilation is
claimed, and Schanuel remains untouched.

### `weberRayFieldSt`: elliptic fields and meromorphic germs (2026-11-24)

The clean 365-line `AnalyticAlgebraicPoints` file raises the field total from 34,938 to 35,303.
Codiscrete meromorphic identities descend to the germ field, giving analytic Weierstrass points and
their addition laws.  Transcendence of the Weierstrass germ yields the injective function-field
evaluation `ellEval`; generation by `x,y` and the rational-expression theorem identify its image
exactly with elliptic-function germs.  The new unaudited direct boundaries are
`AnalyticAlgebraicGerm`, `UniformizationGroup`, and `DualIsogeny`.  The field remains `M`; counts
remain 30/35.  No Lean compilation is claimed, and Schanuel remains untouched.

### `weberRayFieldSt`: germ derivation and torus-point equivalence (2026-11-24)

The clean 297-line `AnalyticAlgebraicGerm` and 208-line `UniformizationGroup` files raise the field
total from 35,303 to 35,808.  Codiscrete equality of meromorphic functions gives a field of germs
with affine substitutions and a well-defined derivation whose constant field is exactly `C`.
Weierstrass uniformization is then proved additive, injective modulo the lattice, and surjective,
giving the torus-point group equivalence.  The germ file closes at Mathlib; the new unaudited direct
boundaries for the group file are `EllipticRational`, `EllipticDegree`, `Uniformization`, and
`UniformizationAddition`, while `DualIsogeny` remains open from the preceding file.  The field
remains `M`; counts remain 30/35.  No Lean compilation is claimed, and Schanuel remains untouched.

### `weberRayFieldSt`: analytic model and torus degree (2026-11-24)

The clean 261-line `Uniformization` and 270-line `EllipticDegree` files raise the field total from
35,808 to 36,339.  Logarithmic-derivative residues give the global zero/pole degree formula, rule
out degree one, and show the Weierstrass function has degree two.  Its fibres then control equality
modulo sign and the three half-period roots, whose distinctness proves the analytic curve's
discriminant nonzero.  New unaudited boundaries are `EllipticConstant`, `Residue`, `ResidueTheorem`,
and `EllipticResidues`; `EllipticRational`, `UniformizationAddition`, and `DualIsogeny` remain open.
The field remains `M`; counts remain 30/35.  No Lean compilation is claimed, and Schanuel remains
untouched.

### `weberRayFieldSt`: local-to-global residue machinery (2026-11-24)

The clean 87-line `EllipticConstant`, 322-line `Residue`, and 188-line `ResidueTheorem` files raise
the field total from 36,339 to 36,936.  Removable singularities reduce pole-free elliptic functions
to the doubly-periodic constant theorem.  Iterated divided slopes then construct local Laurent
principal parts and residues, including the logarithmic-derivative order formula.  Subtracting and
patching finitely many principal parts proves the rectangle residue theorem.  The first two branches
close at audited `EllipticFunctions` or Mathlib; the sole new unaudited boundary is
`RectangleIntegral`, while `EllipticResidues` remains open.  The field remains `M`; counts remain
30/35.  No Lean compilation is claimed, and Schanuel remains untouched.

### `weberRayFieldSt`: rectangle and torus residue sums (2026-11-24)

The clean 365-line `RectangleIntegral` and 258-line `EllipticResidues` files raise the field total
from 36,936 to 37,559.  Explicit rectangle integration gives zero for derivatives, `2*pi*I` for an
enclosed inverse term, and periodic cancellation.  A boundary-avoiding fundamental rectangle and
unique lattice reduction then prove that all torus residues have finite support and sum to zero.
All imports of these files are Mathlib or already audited, closing the residue/degree branch.
Remaining sibling boundaries are `EllipticRational`, `UniformizationAddition`, and `DualIsogeny`.
The field remains `M`; counts remain 30/35.  No Lean compilation is claimed, and Schanuel remains
untouched.

### `weberRayFieldSt`: elliptic rational-function generation (2026-11-24)

The clean 325-line `EllipticRational` file raises the field total from 37,559 to 37,884.  Pole-order
induction proves every even elliptic function rational in `weierstrassP`; splitting a general
function into its even part and its odd part divided by `derivWeierstrassP` gives the standard
two-term rational representation.  Both imports beyond Mathlib are already audited, closing this
branch.  Remaining sibling boundaries are `UniformizationAddition` and `DualIsogeny`.  The field
remains `M`; counts remain 30/35.  No Lean compilation is claimed, and Schanuel remains untouched.

### `weberRayFieldSt`: analytic addition formulas (2026-11-24)

The clean 483-line `UniformizationAddition` file raises the field total from 37,884 to 38,367.
Local expansions make the elliptic addition defect regular except for at most one simple pole;
degree cannot be one, so the defect is constant, and its value at zero is zero.  This proves chord,
tangent, doubling, and derivative addition formulas, including exceptional two-torsion cases.
All imports are already audited, closing the analytic group-law branch.  `DualIsogeny` remains the
sibling boundary.  The field remains `M`; counts remain 30/35.  No Lean compilation is claimed,
and Schanuel remains untouched.

### `weberRayFieldSt`: generic isogeny evaluation and composition (2026-11-24)

The clean 532-line `DualIsogeny` file raises the field total from 38,367 to 38,899.  Generic-point
evaluation turns universal additivity into functorial pointwise evaluation, constructs isogeny
composition, and proves degree multiplicativity.  Over an algebraically closed base, nongeneric
additive maps are forced to be zero; the resulting endomorphism Hom group is a ring and an integral
domain.  Its only non-Mathlib import, `DivisorsTranslate`, was already audited, closing this branch.
The field remains `M`; counts remain 30/35.  No Lean compilation is claimed, and Schanuel remains
untouched.

### `weberRayFieldSt`: rank-two Tate modules (2026-11-24)

The clean 441-line `TateModule` file raises the field total from 38,899 to 39,340.  Compatible
torsion sequences acquire a `Z_ell` module structure; exact level cardinalities construct lifts and
a basis from two independent first-level points, proving rank two.  Coordinate topology and open
point stabilizers then give continuous linear Galois representations.  The sole new unaudited
boundary is the 155-line `TorsionGalois` file.  The field remains `M`; counts remain 30/35.  No Lean
compilation is claimed, and Schanuel remains untouched.

### `weberRayFieldSt`: Galois point and torsion actions (2026-11-24)

The clean 155-line `TorsionGalois` file raises the field total from 39,340 to 39,495.  Coordinatewise
Galois action gives additive representations on elliptic points and torsion, and finite coordinate
fields make all point stabilizers open, proving discreteness.  New unaudited direct boundaries are
`Torsion` (189 lines), Galois-module `Discrete` (103), and `FixedField` (171).  The field remains
`M`; counts remain 30/35.  No Lean compilation is claimed, and Schanuel remains untouched.

### `weberRayFieldSt`: torsion and discrete Galois modules (2026-11-24)

Five clean files add 659 lines and raise the field total from 39,495 to 40,154.  Exact kernel sizes
give `E[n] = ZMod n x ZMod n`; integral-coordinate fixing subgroups make the standard Galois
representations discrete; and open normal subgroups are identified contravariantly with finite
Galois intermediate fields.  The two representation-foundation files import only Mathlib, while
the torsion file's `KernelCard` dependency was already audited.  This closes the Tate/torsion
Galois branch.  The field remains `M`; counts remain 30/35.  No Lean compilation is claimed, and
Schanuel remains untouched.

### `weberRayFieldSt`: Galois descent of isogenies (2026-11-24)

The clean 219-line `BaseChangeGalois` file raises the field total from 40,154 to 40,373.  It proves
Galois conjugation compatible with function fields, translations, and point maps.  An automorphism
fixing all base-algebraic elements fixes every torsion point; a nonzero difference isogeny would
then have more kernel points than its degree permits.  All imports were already audited, closing
this branch.  The field remains `M`; counts remain 30/35.  No Lean compilation is claimed, and
Schanuel remains untouched.

### `weberRayFieldSt`: isogeny ramification and kernel size (2026-11-24)

The clean 335-line `IsogenyRamification` file raises the field total from 40,373 to 40,708.
Division-polynomial divisors handle multiplication maps; a kernel-translate product proves general
ramification divides inseparable degree; duality and composition then force equality and yield
`ramIdx * card(kernel) = degree`.  `DualIsogenyExists` was already audited.  New unaudited direct
boundaries are `IsogenyValuation` (358 lines) and `WeilPairing` (405).  The field remains `M`;
counts remain 30/35.  No Lean compilation is claimed, and Schanuel remains untouched.

### `weberRayFieldSt`: valuation-theoretic ramification index (2026-11-24)

The clean 358-line `IsogenyValuation` file raises the field total from 40,708 to 41,066.  Point
valuations and their positive powers classify all relevant discrete valuations.  Pulling one back
through an isogeny and comparing with multiplication by two eliminates the possible translation,
giving the unique positive ramification index, local order scaling, and composition law.  Its only
non-Mathlib import, `IsogenyPoints`, was already audited.  `WeilPairing` remains open.  The field
remains `M`; counts remain 30/35.  No Lean compilation is claimed, and Schanuel remains untouched.

### `weberRayFieldSt`: Weil pairing and fixed-field descent (2026-11-24)

Three clean files add 685 lines and raise the field total from 41,066 to 41,751.  Translation of
orders and divisors, surjectivity of prime-to-characteristic multiplication, and the exact `n^2`
torsion count identify the fixed field of all torsion translations with the multiplication-pullback
image.  Divisor data then define a scalar-independent roots-of-unity-valued Weil pairing and prove
bilinearity, alternation, antisymmetry, level compatibility, and nondegeneracy by fixed-field descent.
All lower imports were already independently audited, closing this branch.  Targeted scans found no
`sorry`, `admit`, declared `axiom`, `TODO`, or `FIXME`.  The field remains `M`; counts remain 30/35.
No Lean compilation is claimed, and Schanuel remains untouched.

### `weberRayFieldSt`: principal divisors and `PicZero` (2026-11-24)

The clean 378-line `DivisorsPic` file raises the field total from 41,751 to 42,129.  Height-one-prime
orders and the order at infinity define principal divisors.  Dedekind factorization and the elliptic
curve class-group map prove that a divisor is principal exactly when its degree and point sum both
vanish.  The resulting kernel computation and quotient isomorphism give
`PicZero W ≃+ W.toAffine.Point`.  Its sole project-local import, `DivisorsOrd`, was already audited,
so this branch is closed.  The targeted scan found no `sorry`, `admit`, declared `axiom`, `TODO`, or
`FIXME`.  The field remains `M`; counts remain 30/35.  No Lean compilation is claimed, and Schanuel
remains untouched.

### `weberRayFieldSt`: field closure and promotion (2026-11-24)

The completed field audit covers 42,129 newly counted source lines.  The active theorem proves the
equality between the field generated by level-`n` Weber values and the modulus-`n` ray class field,
then transports the number-field, abelian-Galois, and `IsRay` structures across that equality.  A
final boundary reconciliation confirms that every descendant opened during this audit now has an
independent entry or an explicitly identified, previously audited supplier: CM transport and
Frobenius, splitting density and Bauer comparison, idelic Artin/ray theory, analytic
uniformization, isogeny descent and reduction, Tate modules and Weil pairing, and divisor/Picard
theory are all closed at the field-audit boundary.

Accordingly `weberRayFieldSt` is promoted from `M` to `A`.  The unresolved counts become 30/34.
This does not complete the repository-wide all-declaration RH audit.  No local Lean compilation is
claimed, and Schanuel remains untouched.

### `siegelWeilUnitarySchrodinger`: active front end (2026-11-24)

Eight clean files add 218 newly counted lines.  The active supplier builds the central holomorphic
Siegel--Weil value from a nondegenerate Fourier coefficient, global generation and dilation data,
and Schrödinger matching.  Its bridge separately supplies theta-kernel integrability, parabolic
left invariance, and half-plane Eisenstein convergence.  The new frontier is the global Gauss,
generation/dilation, matching, theta-convergence, Iwasawa, and standard-section subtrees.  Targeted
scans found no `sorry`, `admit`, declared `axiom`, `TODO`, or `FIXME`.  The field remains `M`;
counts remain 30/34.  No local Lean compilation is claimed, and Schanuel remains untouched.

### `siegelWeilUnitarySchrodinger`: integrability and section convergence (2026-11-24)

Eight clean files add 510 lines and raise the field total from 218 to 728.  The already audited
`SiegelCore` supplies theta convergence.  The new files prove measurable and integrable descended
theta series by domination with the absolute theta integral, promote that integral to a continuous
seminorm on adelic Schwartz space, identify the Gram-block and standard unitary models, construct
the unitary Iwasawa height, and prove parabolic left invariance and half-plane convergence of the
standard Eisenstein section.  New boundaries are the direct Schwartz/self-duality/annihilator
inputs and the unitary-chart/doubled-group geometry.  Targeted scans are clean.  The field remains
`M`; counts remain 30/34.  No local Lean compilation is claimed, and Schanuel remains untouched.

### `siegelWeilUnitarySchrodinger`: chart and Iwasawa geometry (2026-11-24)

Four clean files add 189 lines and raise the field total from 728 to 917.  They assemble local
Iwasawa decompositions into the adelic doubled-space result, construct the continuous Levi modulus
with closed parabolic and compact level, identify rational points through the standard unitary
chart, and verify the standard height's determinant transformation law.  The local-place Iwasawa
and explicit chart-matrix statements are the new lower boundary.  The field remains `M`; counts
remain 30/34.  No local Lean compilation is claimed, and Schanuel remains untouched.

### `siegelWeilUnitarySchrodinger`: chart and coset transport (2026-11-24)

Four clean files add 410 lines and raise the field total from 917 to 1,327.  They construct the
standard unitary chart by an explicit doubled-space basis change, identify its Siegel parabolic,
build the required conjugating element from lattice-frame and unimodular Gram data, and transport
left invariance, absolute convergence, and Eisenstein coset sums across the resulting group
equivalence.  Frame/unimodularity, doubled-basis Gram, and local Iwasawa implementations remain the
new boundary.  The field remains `M`; counts remain 30/34.  No local Lean compilation is claimed,
and Schanuel remains untouched.

### `siegelWeilUnitarySchrodinger`: integral frames and local adapters (2026-11-24)

Eleven clean files add 690 lines and raise the field total from 1,327 to 2,017.  They glue finite
lattice and archimedean frame data by adelic idempotents, prove the resulting Hermitian Gram matrix
and inverse integral from self-duality, construct the required half/scalar data, and give an
explicit integral block-matrix change to the standard skew form.  Three adapters then invoke the
real, nonsplit, and split local Iwasawa implementations.  Those implementations and the lower
trace-zero norm/idele/idempotent constructions form the new boundary.  Targeted scans are clean.
The field remains `M`; counts remain 30/34.  No local Lean compilation is claimed, and Schanuel
remains untouched.

### `siegelWeilUnitarySchrodinger`: local Iwasawa implementations (2026-11-24)

Three clean files add 680 lines and raise the field total from 2,017 to 2,697.  The real-place proof
uses signature reduction and explicit swap matrices; the inert proof constructs a hyperbolic basis
over the valuation subring from a self-dual lattice; and the split proof transports ordinary
valuation-ring Iwasawa through the split unitary equivalence.  These branches close at the shared
valuation/local-field and lattice-duality foundations.  The scalar-data branch remains open.  The
field remains `M`; counts remain 30/34.  No local Lean compilation is claimed, and Schanuel remains
untouched.

### `siegelWeilUnitarySchrodinger`: scalar and idele normalization (2026-11-24)

Six clean files add 592 lines and raise the field total from 2,697 to 3,289.  They construct a
trace-zero skew scalar and finite-integral idele normalization from local norm and different-ideal
data, then use an archimedean adelic idempotent and positivity to force the exact real norm
component.  The same tranche proves the unramified CM half-element identity and closes the scaled
frame-stabilizer and similitude-conjugation lemmas needed by the chart.  Targeted scans are clean.
The new lower frontier is the generator/ideal-period-lattice input and any shared CM ideal facts it
opens.  The field remains `M`; counts remain 30/34.  No local Lean compilation is claimed, and
Schanuel remains untouched.

### `siegelWeilUnitarySchrodinger`: concrete host and period lattice (2026-11-24)

Two clean files add 412 nonempty source lines and raise the field total from 3,289 to 3,701.  They
instantiate the CM host at explicit quadratic parameters, prove its half-integrality and
unramifiedness, construct the full host record and a concrete prime norm element, and convert a
nonzero quadratic-field ideal into a complex period basis with exact discriminant and area.  The
latter yields all curve-lattice basis, normalization, and integer-action properties required by
the scalar construction.  Previously closed host/tower/Frobenius and Weber data suppliers are not
recounted.  The remaining direct arithmetic and period suppliers are now the active boundary.  The
field remains `M`; counts remain 30/34.  No local Lean compilation is claimed, and Schanuel remains
untouched.

### `siegelWeilUnitarySchrodinger`: rank-zero norm base (2026-11-24)

Three clean files add 530 nonempty source lines and raise the field total from 3,701 to 4,231.  They
verify the concrete cyclic-frame rank parameters, state the complete finite/infinite valuation and
height-bound interface, and build the adelic double-coset norm package.  The substantive rank-zero
construction reduces the groups, polynomial minors, Weil action, stabilizers, coordinates, and
finsums to unique objects, proving every coordinate and the total norm equal one.  The remaining
direct boundaries are `QuotientMetricDivisors.ProdFormula` and `StandardLatticesGL3`; already audited
rank/frame suppliers are not recounted.  The field remains `M`; counts remain 30/34.  No local Lean
compilation is claimed, and Schanuel remains untouched.

### `siegelWeilUnitarySchrodinger`: explicit primes and quadratic zeta (2026-11-24)

Two clean files add 878 nonempty source lines and raise the field total from 4,231 to 5,109.  One
gives Lucas certificates for both medium level primes and the 116-digit prime by kernel-checked
windowed modular exponentiation, then proves the associated cyclotomic exceptional sets disjoint.
The other reindexes the quadratic ideal norm series by ideal classes into real Eisenstein series,
compares pole and constant terms at one, and derives the class-number and Chowla--Selberg formulas
for eta values, lattice covolumes, and discriminants.  `CyclotomicNorms.StatementI`,
`TendstoRealEisensteinSubPole`, and `ExistsBasisEmbedding` are the new direct boundaries.  The field
remains `M`; counts remain 30/34.  No local Lean compilation is claimed, and Schanuel remains
untouched.

### `siegelWeilUnitarySchrodinger`: frame and host arithmetic (2026-11-24)

Two clean files add 1,346 nonempty source lines and raise the field total from 5,109 to 6,455.
`FrameFacts` derives power-of-two order control, restricted character sums, exact orbit counts, and
the thick-orbit dichotomy from the cyclic frame projection.  The host-field file computes the
explicit Artin image of Frobenius, inertia, and decomposition elements at good and bad primes, then
assembles all CM, splitting, different, discriminant, and root-discriminant obligations into
`HostDer` and `HostAx`.  Previously closed Frobenius-orbit suppliers are not recounted.  The new
direct boundaries are `ZsmulGeneratorEqZeroOfProjection`, `ArtinMapSecondEqJacobiSymOfModEq`, and
`EqOfPowEqOne`.  The field remains `M`; counts remain 30/34.  No local Lean compilation is claimed,
and Schanuel remains untouched.

### `siegelWeilUnitarySchrodinger`: frame and root-of-unity foundations (2026-11-24)

Four clean files add 369 nonempty source lines and raise the field total from 6,455 to 6,824.  They
separate the finite-frame and product/cyclotomic specification layers from the actual
root-of-unity proof.  The latter uses a prime-ideal geometric-sum argument and ramification bounds
to eliminate unwanted roots, prove inertia fixes finite-order elements, and deduce relative norm
one by pairing automorphisms.  The frame's projection-zero property is recorded honestly as a
structure field, not reproved here.  The new boundaries are `ArtinMapSecondEqJacobiSym`,
`DifferentIdealConditions`, and `QuotientMetricDivisors.Statement`; the Frobenius statement layer
was already audited.  The field remains `M`; counts remain 30/34.  No local Lean compilation is
claimed, and Schanuel remains untouched.

### `siegelWeilUnitarySchrodinger`: periods and Eisenstein limit (2026-11-24)

Two clean files add 606 nonempty source lines and raise the field total from 6,824 to 7,430.  The
quadratic-field branch derives embedded basis, norm, unit, fractional-ideal, and period-pair
formulas from the discriminant, including the exact two-point fibers needed to reindex ideal sums.
The analytic branch controls lattice row sums by integral comparison and dominated convergence,
evaluates the cotangent/Lambert contributions, and proves the real Eisenstein constant term after
subtracting its pole at one.  New boundaries are `ExistsIsKroneckerCharOfDiscr`,
`ExistsVariableChangeEqLatticeCurve`, and `SummableAndAbsTsumSubIntegralLe`.  The field remains `M`;
counts remain 30/34.  No local Lean compilation is claimed, and Schanuel remains untouched.

### `siegelWeilUnitarySchrodinger`: Artin congruence calculus (2026-11-24)

One clean file adds 366 nonempty source lines and raises the field total from 7,430 to 7,796.  It
uses Jacobi reciprocity and Chinese remaindering to construct every explicit Artin element, proves
surjectivity, and gives exact inertia and decomposition-group descriptions at `2`, `q`, and `d`,
together with the good-prime Frobenius criterion.  `ArtinMapSecondEqJacobiSym` is the remaining
direct boundary.  The field remains `M`; counts remain 30/34.  No local Lean compilation is
claimed, and Schanuel remains untouched.

### `siegelWeilUnitarySchrodinger`: different-ideal factorization (2026-11-24)

One clean file adds 376 nonempty source lines and raises the field total from 7,796 to 8,172.  It
constructs a unique conjugate half of a Dedekind-ideal factorization, computes the quadratic
different from a square-root generator, and uses decomposition groups to obtain a conjugate-coprime,
CM-type-stable principal factor for the host different.  The closed host closure is not recounted;
`OrbitPointsDistinct` and `HostDensityArith` are the new direct boundaries.  The field remains `M`;
counts remain 30/34.  No local Lean compilation is claimed, and Schanuel remains untouched.

### `siegelWeilUnitarySchrodinger`: Artin host base (2026-11-24)

Three clean files add 517 nonempty source lines and raise the field total from 8,172 to 8,689.  The
frame file honestly treats cyclic-generator injectivity as input data, and the host-interface file
packages the later arithmetic obligations as `HostRaw` and `HostDer` fields.  The implementation
file proves the Gauss-sum and square-root transformation laws, identifies the explicit arithmetic
Galois group with the frame group, checks the cyclotomic action on generators, and constructs the
complete `HostRaw` record.  It supplies the base Artin map but leaves its surjectivity to the already
audited CRT layer above.  Previously audited imports are not recounted; this closes the former
`ArtinMapSecondEqJacobiSym` and `ZsmulGeneratorEqZeroOfProjection` boundaries without introducing a
new project-local boundary.  The field remains `M`; counts remain 30/34.  No local Lean compilation
is claimed, and Schanuel remains untouched.

### `siegelWeilUnitarySchrodinger`: density slice and import correction (2026-11-24)

Ten clean files add 1,130 nonempty source lines and raise the field total from 8,689 to 9,819.
`OrbitPointsDistinct.lean` is a proposition-specification file; the imported `PrincipalStable`
predicate is proved in the different-ideal implementation itself.  The density module is an unused
import there, so it is not a declaration dependency of that theorem.  Independently, its relevant
slice is genuine: residue-class L-functions give arithmetic-progression logarithmic density, CRT
and quadratic-character counts give density `1/8`, and a derivative/monotonicity argument converts
logarithmic density to Dirichlet density.  The wrapper's additional discriminant and host-density
conveniences lead through `HalfTypesFromGeneral` to eleven still-open CM/Galois implementation
modules, but those are not used by `Final.hostDensityArith` or by the different-ideal result.  The
field remains `M`; counts remain 30/34.  No local Lean compilation is claimed, and Schanuel remains
untouched.

### `siegelWeilUnitarySchrodinger`: multiquadratic host closure (2026-11-24)

Fourteen clean files add 1,596 nonempty source lines and raise the field total from 9,819 to 11,415.
The Kummer induction proves degree `2^k`, classifies newly appearing squares, and makes the Galois
sign map bijective.  Frobenius signs are computed by Euler/Jacobi criteria, including the integral
half-generator argument at `2`, then rewritten as Kronecker characters.  The host layer identifies
complex conjugation and the maximal real subfield, determines bad-prime inertia, eliminates all
roots of unity except `+/-1`, and transports group CM types to complex embeddings.  The four
`Statement*` files are correctly classified as specifications.  This closes the previously open
CM/Galois implementation imports behind `HalfTypesFromGeneral`.  The field remains `M`; counts
remain 30/34.  No local Lean compilation is claimed, and Schanuel remains untouched.

### `siegelWeilUnitarySchrodinger`: standard-lattice theta interface (2026-11-24)

One clean file adds 659 nonempty source lines and raises the field total from 11,415 to 12,074.
`StandardLatticesGL3` mostly defines Galois, theta, adelic-support, integrality, moment, and family
contracts; it does not construct the named packages.  Its three theorems only unpack the project
predicate `admitted` and apply explicitly assumed `t0Ex`, `useNorm`, `useAlg`, and `natTie`
hypotheses.  Here `admitted` is a normal identifier, not a proof placeholder.  Already closed
imports are not recounted; the lower frontier moves to
`IsDiscriminantTwelfthRootOfIdealLattice`, `TaylorLogMetric`, and `GL3Theta`.  The field remains `M`;
counts remain 30/34.  No local Lean compilation is claimed, and Schanuel remains untouched.

### `siegelWeilUnitarySchrodinger`: Taylor-log vocabulary (2026-11-24)

Two clean files add 614 nonempty source lines and raise the field total from 12,074 to 12,688.
The discriminant-twelfth-root file is entirely a definition/structure vocabulary for ideal
lattices, theta functions, Weierstrass models, p-adic jets, and local bases.  `TaylorLogMetric`
packages the corresponding norm, determinant, integrality, moment, and family contracts; its only
two proofs pull an injective quotient character back to ideal data.  No named large existence
package is proved here.  Previously closed imports are not recounted, leaving `GL3Theta` as the
remaining lower boundary.  The field remains `M`; counts remain 30/34.  No local Lean compilation
is claimed, and Schanuel remains untouched.

### `siegelWeilUnitarySchrodinger`: GL3-theta interface closure (2026-11-24)

One clean file adds 820 nonempty source lines and raises the field total from 12,688 to 13,508.
`GL3Theta` defines the large local-model, phase, Witt, determinant-character, Weil-operator,
theta-move, integrality, and family packages as proposition interfaces. Its 19 real theorems are
mainly algebraic adapters: ideal-power induction, quotient-character transport, rewriting stored
character identities, substitution into finite lift sums, a finite-sum/ring identity for `XiF`,
and extraction or weakening of aggregate contracts. The substantial final reconstruction theorem
builds an ideal character from the injective pinned determinant map and rewrites already assumed
determinant equations; it does not prove the local theta packages.

All four direct imports (`RhoDetPrimeEqMuTildeMulChiPow`, `ParConsts`, the discriminant vocabulary,
and `TaylorLogMetric`) were already audited, so this direct branch is closed without recounting.
The field remains `M`; counts remain 30/34. No local Lean compilation is claimed, and Schanuel
remains untouched.

### `siegelWeilUnitarySchrodinger`: quadratic-zeta analytic boundaries closed (2026-11-24)

Three clean proof files add 883 nonempty source lines and raise the field total from 13,508 to
14,391. The Kronecker-character file proves the quadratic ideal-count recursion, matches it to a
divisor sum, constructs the relevant Dirichlet character, and derives the Dedekind-zeta product by
Dirichlet convolution. The lattice-curve file computes the modular invariants of a normalized
period lattice and uses negative-weight modular-form vanishing to prove surjectivity of
`E₄^3 / Delta`, yielding the required Weierstrass variable change. The analytic file proves the
integer sum-versus-integral estimate, summability, the Gamma/Fubini integral formula, and the value
and derivative of its beta constant. All three import only `Mathlib`, so these previously listed
direct boundaries are now closed. The field remains `M`; counts remain 30/34. No local Lean
compilation is claimed, and Schanuel remains untouched.

### `siegelWeilUnitarySchrodinger`: quotient-metric product formula (2026-11-24)

Five clean files add 436 nonempty source lines and raise the field total from 14,391 to 14,827.
The two quotient-metric top files and `StatementNorm` define the valuation, Gram, lattice-index,
quotient-metric, and product-formula contracts without proving the large packages. In contrast,
the Hermitian-twist and signed-index implementation files each genuinely prove the logarithmic
number-field product formula by finite prime-ideal factorization, absolute norms, complex
embeddings, and logarithms; the Hermitian version additionally pairs embeddings into infinite
places for totally complex fields. Their HN/Hermitian imports were already audited, and no new
project-local boundary remains in this subchain. The field remains `M`; counts remain 30/34. No
local Lean compilation is claimed, and Schanuel remains untouched.

### `siegelWeilUnitarySchrodinger`: global generation implementation (2026-11-24)

Ten clean files add 960 nonempty source lines and raise the field total from 14,827 to 15,787,
excluding the previously counted `GenAHf` wrapper. They genuinely prove the unitary block
factorization, field and split-field lower-block reductions, infinite-place Weyl correction,
finite-place Levi/Weyl correction, adelic inverse construction, and global component gluing used
to generate the adelic unitary group. The lower-block reductions use maximal surjective coordinate
sets and rank/permutation arguments; the global steps construct elements with prescribed local
components rather than assuming their existence. The next frontier is the listed local-reduction,
continuity, finite-generation, and component-gluing inputs. The field remains `M`; counts remain
30/34. No local Lean compilation is claimed, and Schanuel remains untouched.

### `siegelWeilUnitarySchrodinger`: local-place and adelic gluing layer (2026-11-24)

Nine clean files add 1,098 nonempty source lines and raise the field total from 15,787 to 16,885.
They prove the unique continuous insertion of a unitary matrix at one real place, transport and
split the unitary relation placewise, descend field/split-field block reduction to local integer
rings, establish almost-everywhere integral tensor coordinates, glue finite-adele components, and
construct exact single-place split idempotents. The block-matrix supplier used by generation is a
direct proof; only its later unrelated inhabited-data theorem depends on `AllHypothesesInhabited`,
which remains on the whole-file frontier. Already audited infinite-place equivalence inputs are not
recounted. The remaining local L2/Iwasawa, Fourier, finite-reduction, lattice, and inhabited-data
imports are explicitly left open. The field remains `M`; counts remain 30/34. No local Lean
compilation is claimed, and Schanuel remains untouched.

### `siegelWeilUnitarySchrodinger`: global Gauss/dilation implementation (2026-11-24)

Eleven clean files add 779 nonempty source lines and raise the field total from 16,885 to 17,664,
excluding the already counted `WlocTop` wrapper. They explicitly prove the four-factor local
unitary decomposition, selected-place/global-away decomposition, Weyl Fourier factorization,
away-factor action of all generators, coercive complex-Gaussian Schwartz bounds, and the final
holomorphic/differentiable assembly of the global dilation family. The lower-unipotent action uses
Weyl conjugation and a nonzero test to fix its scalar; the final theorem uses uniform domination
and derivative exchange rather than assuming analytic continuation. The derivative, local-L2,
Gauss, cell, and away-class implementation imports remain the next frontier. The field remains
`M`; counts remain 30/34. No local Lean compilation is claimed, and Schanuel remains untouched.

### `siegelWeilUnitarySchrodinger`: analytic derivative/Siegel-domain implementation (2026-11-24)

Ten clean proof files add 991 nonempty source lines and raise the field total from 17,664 to 18,655.
They prove joint continuity of iterated holomorphic derivatives by uniform Cauchy estimates,
operator/derivative exchange by L2 isometry plus Fatou and continuity, nonvanishing and
positive-imaginary-part preservation for the unitary linear-fractional action, and the complete
induction identifying local dilated-Gaussian operators with derivatives of the holomorphic family.
They also prove dominated holomorphy of the global theta average, temperate growth of polynomial
evaluation, full Schwartz bounds for polynomial times a Gaussian, nonvanishing of the local scale,
and the explicit Gaussian derivative/L2 limit. These are implementation proofs, not proposition
interfaces. The remaining group/action, local-L2, cell, Gauss-law, and away-factor files form the
next frontier. The field remains `M`; counts remain 30/34. No local Lean compilation is claimed,
and Schanuel remains untouched.

### `siegelWeilUnitarySchrodinger`: local action/L2/Gauss-law implementation (2026-11-24)

Seventeen clean files add 1,195 nonempty source lines and raise the field total from 18,655 to
19,850. Three files define the relevant contracts; the remaining fourteen prove the selected-place
block algebra, Weyl and generator actions, continuous Schwartz endomorphisms, nonzero away test
factor, and positive L2 scaling constants for phase, linear substitution, and Fourier transform.
Together they close the local L2 isometry and Gaussian transformation law used by the global
dilation argument. The next frontier consists of the lower decomposition, generator-operator,
Plancherel, local-cell, Gaussian-law, and away-Schwartz implementation files. The field remains
`M`; counts remain 30/34. No local Lean compilation is claimed, and Schanuel remains untouched.

### `siegelWeilUnitarySchrodinger`: generator/Plancherel/vacuum/away implementation (2026-11-24)

Sixteen clean files add 1,037 nonempty source lines and raise the field total from 19,850 to 20,887.
They prove the unitary block identities and Weyl inverse, continuous Schwartz actions of all local
generators, positive local L2 scaling from Haar uniqueness and Fourier-Plancherel, the lower-
unipotent Gaussian law, its KAK extension to the compact subgroup, positive away Gaussian
construction, adele component extensionality, and generator closure of the away factor. Two files
are contract layers and one is a short composition theorem. The imported finite-dimensional
coercivity theorem and the next operator/Gaussian/away implementation layer remain explicit lower
boundaries. The field remains `M`; counts remain 30/34. No local Lean compilation is claimed, and
Schanuel remains untouched.

### `siegelWeilUnitarySchrodinger`: tensor cancellation/global Gaussian transport (2026-11-24)

Twelve clean files add 663 nonempty source lines and raise the field total from 20,887 to 21,550.
Two files are contract/vocabulary layers. The others prove adelic slices with one prescribed real
component, genuine tensor cancellation, uniqueness of selected-place decomposition, the Fourier
transform of the vacuum Gaussian, Levi weight factors, and transport of the Gaussian law from
`iI` to every Siegel point through orbit and Iwasawa decompositions plus the automorphy cocycle.
The lower global-data, coefficient, Gaussian, local-law, and away-space suppliers remain the next
frontier. The field remains `M`; counts remain 30/34. No local Lean compilation is claimed, and
Schanuel remains untouched.

### `siegelWeilUnitarySchrodinger`: Fourier kernel/local character/data interfaces (2026-11-24)

Thirteen clean files add 852 nonempty source lines and raise the field total from 21,550 to 22,402.
They prove the unit-modulus local Fourier kernel and its global Weyl integral realization,
half-angle rotation, coordinate Gaussian laws, a nowhere-zero real character parameter, an
explicit one-place adelic slice with nonzero away factor, tensor cancellation, the Hecke scalar
law, and the upper-unipotent/Levi parabolic Gaussian law. `GlobData` and `CoefDataExists` are
explicitly classified as structure/contract files rather than proofs of their continuation and
coefficient-existence targets. The decay, determinant, Gaussian, local-instance, and lower
coefficient suppliers remain open. The field remains `M`; counts remain 30/34. No local Lean
compilation is claimed, and Schanuel remains untouched.

### `siegelWeilUnitarySchrodinger`: decay/Gaussian Fourier/Iwasawa implementation (2026-11-24)

Nine clean files add 607 nonempty source lines and raise the field total from 22,402 to 23,009.
They prove dimension-sufficient Schwartz decay, the full multivariable Gaussian Fourier formula
from Mathlib's scalar Gaussian theorem, nondegeneracy and explicit unitary generators, KAK weight
factors, a constructive Iwasawa decomposition using the positive square root of `X^*X+Y^*Y`, and
the parabolic global local law. Two files are contract/vocabulary layers. The integrability,
vacuum-rotation, lower local-law, and singular-test suppliers remain the next frontier. The field
remains `M`; counts remain 30/34. No local Lean compilation is claimed, and Schanuel remains
untouched.

### `siegelWeilUnitarySchrodinger`: integrability/compact action/adelic Levi layer (2026-11-24)

Seven clean files add 414 nonempty source lines and raise the field total from 23,009 to 23,423.
They prove the dimension-plus-one decay model is integrable, transfer that bound through the
finite fibre-disintegration measure, compute unitary invariance of the diagonal Gaussian with its
determinant character, and discharge the local-instance linearity, continuity, and compact-action
contracts. They also prove the parity supplier for the archimedean Hecke exponent and construct the
explicit adelic Levi and upper-unipotent block matrices by reconciling their selected infinite,
other infinite, and finite components. The zero-evaluation continuity theorem and several Hecke
character existence results remain visible external dependencies. `GaussJ` is only a pair of
scalar-matrix identities, while `IsSingTest` is definition-only and does not prove its vanishing or
two-sided propagation propositions. The next direct supplier audit starts with `FtLocEqKer`,
`RotDG`, `DRCosSubSin`, `GaussI`, and `FinitePartAdelicPointMatrix`. The field remains `M`; counts
remain 30/34. No local Lean compilation is claimed, and Schanuel remains untouched.

### `siegelWeilUnitarySchrodinger`: Fourier integrand/compact KAK/Siegel orbit (2026-11-24)

Five clean files add 425 nonempty source lines and raise the field total from 23,423 to 23,848.
They expose the signed local Fourier kernel inside the global integrand, prove the compact KAK
decomposition by diagonalizing the relative unitary matrix of `A+iB` and `A-iB`, and compute the
resulting diagonal rotation on the Gaussian with all coordinate and normalization factors. The
rotation theorem is explicitly conditional on the upper/lower unipotent, Levi, multiplication, and
Gaussian-Schwartz interfaces. A separate proof constructs the Siegel-orbit element from the
positive square root of the imaginary part, while the adelic matrix file constructs a `GL` unit
with one prescribed infinite component, identity at the other infinite places, and trivial finite
part. Imported unitary diagonalization, continuity/Schwartz, and real-point component suppliers
remain visible. The next audit begins with `ContinuousBw`, `IsSchwartzSmul`, `DRConjTranspose`,
`ExistsCircleDetNe`, and `GaussG`. The field remains `M`; counts remain 30/34. No local Lean
compilation is claimed, and Schanuel remains untouched.

### `siegelWeilUnitarySchrodinger`: residual continuity/spectral KAK/square roots (2026-11-24)

Four newly counted clean files add 367 nonempty source lines and raise the corrected field total
from 23,848 to 24,215. `ContinuousBw` was re-audited but its 77 lines were already counted earlier
and are excluded from this increment. These files prove continuity and translation invariance of
the residual Fourier factor, together with its
exact norm equality to the away section; identify the diagonal Gaussian with the standard
Schwartz Gaussian under the `GZSch` contract; and establish all real-diagonal rotation and
half-angle identities. The unitary diagonalization needed by compact KAK is derived through a
root-counting choice of Cayley parameter and Mathlib's Hermitian spectral theorem, rather than a
project axiom. The positive-definite square-root factor is likewise built spectrally and proved
invertible. The next project-level suppliers are `PsiInnerSIns`, `ReTraceEq`, `EvXTemperate`,
`FibFact`, `LocCellT`, `CoordGamma`, `GramXDiag`, and `GaussF`; `EvXTemperate` and `LNe` are already
counted and need only dependency cross-checking. Imported theta/Eisenstein
continuity results remain visible external dependencies. The field remains `M`; counts remain
30/34. No local Lean compilation is claimed, and Schanuel remains untouched.

### `siegelWeilUnitarySchrodinger`: phase/Fourier/Haar-fibre closure (2026-11-24)

Eight newly counted clean files add 692 nonempty source lines and raise the corrected field total
from 24,215 to 24,907. Two previously counted files were re-read but excluded. The new layer proves
that the inserted adelic frame section gives exactly the signed local Fourier phase, conjugates the
local transform to the ordinary Euclidean Schwartz Fourier transform, and derives Schwartz
preservation, surjectivity, and sign reversal. A distinct core-path Gaussian/temperate-growth proof
is also counted and cross-checks the longer global implementation. The measure layer proves Haar
scalar factorization for nonnegative and complex fibre weights. Coordinate identities close the
rotated Gaussian constants; signed Gram expansions give the unipotent and Levi Gaussian laws; and
the Siegel action plus automorphy factor satisfy their cocycle laws by explicit block algebra. The
next genuinely new suppliers are `ContinuousInsT` and `GaussE`. The field remains `M`; counts remain
30/34. No local Lean compilation is claimed, and Schanuel remains untouched.

### `siegelWeilUnitarySchrodinger`: continuous section/Siegel action (2026-11-24)

Two clean files add 134 nonempty source lines and raise the corrected field total from 24,907 to
25,041. They construct a continuous adelic section supported at one infinite place with zero finite
part, prove that the frame projection is its left inverse, and derive preservation of the Siegel
domain by rewriting the transformed imaginary part as an invertible congruence of the original
positive-definite matrix. The next direct suppliers are `PsiEqOfFin` and `GaussD`. The field remains
`M`; counts remain 30/34. No local Lean compilation is claimed, and Schanuel remains untouched.

### `siegelWeilUnitarySchrodinger`: character support/Siegel denominator (2026-11-24)

Two clean files add 129 nonempty source lines and raise the corrected field total from 25,041 to
25,170. They convert zero finite support of an adelic element into the exact archimedean additive-
character phase and prove invertibility of the Siegel action denominator from positive definiteness,
then establish the block-composition identities used by the cocycle. The next direct supplier is
`GaussC`. The field remains `M`; counts remain 30/34. No local Lean compilation is claimed, and
Schanuel remains untouched.

### `siegelWeilUnitarySchrodinger`: symplectic denominator base (2026-11-24)

One clean file adds 39 nonempty source lines and raises the corrected field total from 25,170 to
25,209. It derives the master block identity from the symplectic relations and uses Siegel positive
definiteness to prove `CZ+D` has no kernel. The next direct supplier is `GaussB`. The field remains
`M`; counts remain 30/34. No local Lean compilation is claimed, and Schanuel remains untouched.

### `siegelWeilUnitarySchrodinger`: Gram/symplectic algebra base (2026-11-24)

Two clean files add 104 nonempty source lines and raise the corrected field total from 25,209 to
25,313. They identify the polynomial Gram forms with explicit matrix forms, prove right-multiplication
covariance and the unipotent Gaussian translation law, then extract all symplectic and compact block
relations from `g^*Jg=J`. This branch closes at the already audited `GaussSt`. The field remains `M`;
counts remain 30/34. No local Lean compilation is claimed, and Schanuel remains untouched.

### `siegelWeilUnitarySchrodinger`: top assembly/gate map (2026-11-24)

Sixteen clean files add 183 nonempty source lines and raise the corrected field total from 25,313
to 25,496. The top-level theorems are conditional assemblers: `top7` still requires `GenA`, `GIdil`,
and `CoefND`, while the wider `VanishTop` assembly requires the absolute-convergence, local-action,
Eisenstein, singular-vanishing, coefficient, and published theta-convergence packages. Several
short files merely wrap imported Iwasawa, convergence, or local-interface results, and `SplitSt`/
`DilDSt` are definition-only contracts. A source/ledger difference check found 117 never-mentioned
files before this batch; 101 remain. The next audit follows the concrete `VanishTop` suppliers. The
field remains `M`; counts remain 30/34. No local Lean compilation is claimed, and Schanuel remains
untouched.

### `siegelWeilUnitarySchrodinger`: main internals/global symmetries (2026-11-24)

Eight clean files add 463 nonempty source lines and raise the corrected field total from 25,496 to
25,959. They construct the full `GlobData` record for one polynomial-times-away section, reduce a
general Fock test function to a finite sum, and reassemble componentwise holomorphic values. They
also prove compact covariance, theta-integral additivity, polynomial section linearity, nonzero
archimedean character parameters, and the continuous selected-place group embedding. Global theta
automorphy and strong Eisenstein bounds remain assumed inputs at their wrapper points. The next
direct suppliers are `ConvRight`, `HolValueAtFinsum`, and `HasTemperateGrowthEvalPoly`; `GenA`,
`GIdil`, and `CoefND` remain unresolved top gates. The field remains `M`; counts remain 30/34. No
local Lean compilation is claimed, and Schanuel remains untouched.

### `siegelWeilUnitarySchrodinger`: finite Fock/temperate closure (2026-11-24)

Three clean files add 275 nonempty source lines and raise the corrected field total from 25,959 to
26,234. One file is purely contractual and one proves finite-sum transport. The substantive file
splits global polynomials into selected-place and away factors, lifts the split through the Fock
span, proves polynomial evaluation has temperate growth, and uses a genuine Gaussian Schwartz
supplier to embed the Fock space into the adelic Schwartz space. The next concrete suppliers are
`ExistsUnitaryDiag`, `ValZeroOfTens`, `ThetaIntSmul`, and `LamTop`. The field remains `M`; counts
remain 30/34. No local Lean compilation is claimed, and Schanuel remains untouched.

### `siegelWeilUnitarySchrodinger`: frame/global split/singular bridge (2026-11-24)

Four clean files add 447 nonempty source lines and raise the corrected field total from 26,234 to
26,681. They construct the signature frame by positive normalization and Hermitian diagonalization,
prove the global section split through global/local Iwasawa decompositions, derive complex-coordinate
invariance from Lie derivatives, and identify the adelic unipotent phase with the local Hermitian
Fourier character. The singular theorem still explicitly requires `FourierZeroN`, `TwoSided`,
`DenseTau`, and imported coefficient-data existence. The next layer is `SplitA`, `SplitB`,
`ZReAddZImStar`, `LamSing`, `UnipotentBlockMulAdd`, and `HermFourierZero`. The field remains `M`;
counts remain 30/34. No local Lean compilation is claimed, and Schanuel remains untouched.

### `siegelWeilUnitarySchrodinger`: local/global Iwasawa and Lie split (2026-11-24)

Four clean files add 498 nonempty source lines and raise the corrected field total from 26,681 to
27,179. They construct the local Iwasawa decomposition by spectral normalization, transport the
compact and parabolic factors into the adelic group, compute the modulus/height determinant, and
split the complex polynomial Lie operator into two real unitary directions. `InvGroup` is only a
contract file. The remaining direct singular branch is `LamSing`, `UnipotentBlockMulAdd`, and
`HermFourierZero`. The field remains `M`; counts remain 30/34. No local Lean compilation is claimed,
and Schanuel remains untouched.

### `siegelWeilUnitarySchrodinger`: Hermitian Fourier/singular propagation (2026-11-24)

Three clean files add 474 nonempty source lines and raise the corrected field total from 27,179 to
27,653. They prove Fourier uniqueness on the cocompact Hermitian adelic quotient, establish the
continuous additive unipotent map, annihilate singular and nonsingular Fourier coefficients by
different hypotheses, and then propagate one-sided vanishing through `DenseTau` and `TwoSided`.
Those two propagation inputs and coefficient-data existence remain genuine gates. The next direct
file is `HermCocompact`. The field remains `M`; counts remain 30/34. No local Lean compilation is
claimed, and Schanuel remains untouched.

### `siegelWeilUnitarySchrodinger`: compact-domain lambda bound (2026-11-24)

One clean file adds 60 nonempty source lines and raises the corrected field total from 27,653 to
27,713. It moves periodic Hermitian arguments into a compact fundamental set and combines compact
boundedness, unit character norm, and volume one to prove linearity and the lambda-functional norm
bound. The remaining singular propagation inputs are `DenseTau` and external `TwoSided`. The field
remains `M`; counts remain 30/34. No local Lean compilation is claimed, and Schanuel remains
untouched.

### `siegelWeilUnitarySchrodinger`: rational adelic density (2026-11-24)

Five clean files add 609 nonempty source lines and raise the corrected field total from 27,713 to
28,322. They prove generation by unipotent, Levi, and Weyl elements, approximate these generators
by rational adelic points through density of the nonreal CM embedding, and obtain a rational finite
point in every real-group neighborhood whose residual adelic factor commutes with the embedded real
group. `DenseTau` is therefore fully discharged; the remaining propagation input is the external
analytic-determinant `TwoSided` chain. The field remains `M`; counts remain 30/34. No local Lean
compilation is claimed, and Schanuel remains untouched.

### `AnalyticDeterminants`: two-sided/vanishing core (2026-11-24)

Ten clean files add 1,497 nonempty source lines and raise the corrected field total from 28,322 to
29,819. They prove two-sided propagation by dominated convergence from a dense sequence, build the
main contradiction from nonzero rising-factorial coefficients and a strictly positive compact-group
integral, derive determinant-differential vanishing from singular Fourier tests using integration by
parts and normalized bump functions, establish all iterated holomorphic derivatives vanish on the
real group, isolate the top rotational weight, and compute the dual determinant formula by explicit
Cayley-block algebra. The negative integer powers in `DpDual` are restricted to a proven nonvanishing
neighborhood. `TwoSided` itself is a wrapper around the substantive `LVs.twoSided` theorem.

The direct chain is discharged, but its imported implementation frontier still includes the Cayley
identity files, derivative/integration infrastructure, singular-test support, top-component block
calculus, and infinitesimal-invariance suppliers listed in the top-chain ledger. The field remains
`M`; counts remain 30/34. No local Lean compilation is claimed, and Schanuel remains untouched.

### `AnalyticDeterminants`: top-weight calculus (2026-11-24)

Nine clean files add 827 nonempty source lines and raise the corrected field total from 29,819 to
30,646. They prove differentiation under compact-parameter integration, derivative extraction along
real one-parameter subgroups, the singular-test and infinitesimal-invariance interfaces, polynomial
extraction of the highest rotational weight, symmetry and nesting laws for iterated derivatives,
and the block-preserving permutation decomposition that equates the full and nested determinant
differentials. This closes the local calculus used by `TopComp`; its own imported algebraic geometry
of rotations and block permutations remains the next upstream layer. The field remains `M`; counts
remain 30/34. No local Lean compilation is claimed, and Schanuel remains untouched.

### `AnalyticDeterminants`: rotation/Cayley algebra (2026-11-24)

Eight clean files add 340 nonempty source lines and raise the corrected field total from 30,646 to
30,986. They define and verify the block embeddings and permutations, prove the Cayley matrices are
mutual inverses, establish group closure and inversion, compute diagonal Cayley conjugation, factor
supported `mX` blocks, and prove the complete low/middle/top rotational weight formula. This closes
the `TopComp` implementation within the directory. Its support-zero step still imports an external
Capelli block lemma, which remains outside the audited field. The field remains `M`; counts remain
30/34. No local Lean compilation is claimed, and Schanuel remains untouched.

### `AnalyticDeterminants`: Cayley derivative formula (2026-11-24)

Twelve clean files add 804 nonempty source lines and raise the corrected field total from 30,986
to 31,790. They prove reindexing and left-multiplication covariance of the determinant differential,
reduce arbitrary finite index types to `Fin N`, and derive the rising-factorial formula by a dimension
recurrence. The recurrence is grounded in exact column perturbation and first-row expansion, together
with symmetry and slot-removal laws for iterated derivatives. Analyticity of negative integer powers
is always guarded by a proved determinant-nonzero neighborhood. This fully discharges the project
Cayley package. The field remains `M`; counts remain 30/34. No local Lean compilation is claimed,
and Schanuel remains untouched.

### `AnalyticDeterminants`: infinitesimal invariance (2026-11-24)

Three clean files add 596 nonempty source lines and raise the corrected field total from 31,790 to
32,386. They prove the compact Haar derivative integral vanishes using matrix-exponential curves and
differentiation under the integral, derive the parabolic differential character on an explicit
spanning set of tangent directions, and prove the pointwise derivative identity by decomposing
`x Z x^*` into a matrix basis whose commutator sums cancel or yield the required trace difference.
This fully discharges `LeftDeriv`, `LawDeriv`, `PtId`, `CDiff`, and hence the local `InfInv` package.
The field remains `M`; counts remain 30/34. No local Lean compilation is claimed, and Schanuel
remains untouched.

### `AnalyticDeterminants`: singular integration by parts (2026-11-24)

Three clean files add 209 nonempty source lines and raise the corrected field total from 32,386 to
32,595. They express complex matrix-unit differentiation through paired real Hermitian directions,
prove all differentiated test functions retain smoothness and compact support, justify the full-
space integration-by-parts identity with explicit integrability and support control, and identify
the iterated real operators with iterated complex Frechet derivatives. This closes the analytic
foundation used by `SingToDiff`. The field remains `M`; counts remain 30/34. No local Lean
compilation is claimed, and Schanuel remains untouched.

### `AnalyticDeterminants`: compact translation and transposition (2026-11-24)

Seven clean files add 1,544 nonempty source lines and raise the corrected field total from 32,595 to
34,139. They prove Cayley-block nondegeneracy, stability and smoothness of the common section domain,
parabolic covariance and modular-character cancellation, positivity of the compact integral,
continuity and integrability of compactly parameterized iterated derivatives, Fubini interchange,
and repeated transfer of pairwise-zero right-translation derivatives between two factors. This
closes the local implementation used by `lv_of`; two cross-directory support/derivative inputs
remain to be audited. The field remains `M`; counts remain 30/34. No local Lean compilation is
claimed, and Schanuel remains untouched.

### Cross-directory operational inputs (2026-11-24)

Three clean files add 220 nonempty source lines and raise the corrected field total from 34,139 to
34,359. They prove the complementary-block support product is zero, establish permutation symmetry
of arbitrary iterated Frechet derivatives from second-derivative symmetry and permutation
decomposition, and verify that an accompanying bounded-multi-index count is unrelated to the RH
derivative path. The operational cross-directory gates used by `AnalyticDeterminants` are discharged.
The field remains `M`; counts remain 30/34. No local Lean compilation is claimed, and Schanuel
remains untouched.

### `AnalyticDeterminants`: real-line and spanning closure (2026-11-24)

Two clean files add 227 nonempty source lines and raise the corrected field total from 34,359 to
34,586. They prove that constancy on a real affine line annihilates the corresponding direction of
a complex Frechet derivative, and that the upper/lower Hermitian directions, their bracket
directions, and the identity span the full block matrix space. The latter proof explicitly reduces
arbitrary complex blocks to Hermitian parts and reconstructs every matrix unit, closing the tangent-
span step used by `FderivEqZeroOfVanish`. The imported real-subspace derivative module is not named
or invoked in these proof bodies and is therefore classified as a compile-environment import rather
than an operational RH gate. Focused placeholder scans are clean. All 53 local
`AnalyticDeterminants` files have now been read; manifest reconciliation with the wider RH field is
next. The field remains `M`; counts remain 30/34. No local Lean compilation is claimed, and Schanuel
remains untouched.

### `AnalyticDeterminants`: manifest reconciliation (2026-11-24)

The 53 local files contain 6,010 nonempty lines. The accumulated eight batch counts are 54 files
and 6,044 lines solely because the differential-infrastructure batch includes the 34-line sibling
file `IsSingTest`; hence both differences reconcile exactly. The nine locally audited files that
were previously described only by role are `AnalyticAtDet`,
`AnalyticAtDeterminantPowerZeroInt`, `CayleyA`, `ContDiffOnSecondCayleyBlockEntries`,
`FderivDeterminantPowerColumnSum`, `FderivDeterminantPowerCornerInt`, `InGOne`,
`IteratedFderivRightTranslation`, and `ScalarSectionCompactBlockInvariant`. Exact filename coverage
of the local directory is now complete. This records manifest closure only; no local Lean
compilation is claimed, and Schanuel remains untouched.

### `siegelWeilUnitarySchrodinger`: coefficient/nondegeneracy implementation (2026-11-24)

Eleven clean files add 1,718 nonempty source lines and raise the corrected field total from 34,586
to 36,304. They supply the real implementations behind the thin BlockDecomposition statement
adapters used by `coefND_of`: absolutely convergent Gram-fibre decomposition and Fourier-character
extraction, big-cell Eisenstein unfolding with a compact-uniform majorant, Weyl/Fourier
identification, Iwasawa reduction of the Whittaker integral, finite monomial decomposition of Fock
vectors, local lattice/Haar matching, the dimension-versus-anisotropy alternative, finite
holomorphic-value assembly, and continuity/automorphy of the theta mean through Sobolev control.

The proofs explicitly justify sum/integral exchanges, determinant moduli, central-value power
cancellation, and compact domination. Focused placeholder scans are clean. Their imported
fibre-sum and Fourier-unfolding lemmas, local Haar/lattice suppliers, compact Sobolev estimates, and
doubled-space theta-kernel identities form the next operational frontier. The field remains `M`;
counts remain 30/34. No local Lean compilation is claimed, and Schanuel remains untouched.

### `siegelWeilUnitarySchrodinger`: fibre/Fourier/local-measure base (2026-11-24)

Twelve clean files add 1,439 nonempty source lines and raise the corrected field total from 36,304
to 37,743. They prove Gram-fibre reindexing and quotient-average summability, transport self-dual
measures through explicit additive equivalences, identify the rational Hermitian annihilator,
establish rational-unipotent invariance, and implement the complete Fourier unfolding by geometric
cells. The big cell is exactly the invertible-lower-block locus; smaller cells vanish after an
explicit rank-one Hermitian translation and parabolic absorption. They also prove compact Fock
stability, finite decomposition into clopen adelic boxes, existence of local additive Haar
measures, and the exact local-lattice-factor equals inverse-height formula using the adelic product
formula.

Focused placeholder scans are clean. The lower cell-geometry, compact-box, Fock-preservation,
local-scaling, Sobolev, and theta-kernel implementations remain the next frontier. The field remains
`M`; counts remain 30/34. No local Lean compilation is claimed, and Schanuel remains untouched.

### `siegelWeilUnitarySchrodinger`: local scaling/height normalization (2026-11-24)

Seven clean files add 449 nonempty source lines and raise the corrected field total from 37,743 to
38,192. They derive the Iwasawa lower-row identities, prove compact-level lower blocks cover the
standard local lattice, compute additive Haar scaling from the restricted-scalar determinant norm,
rewrite the two-lattice convolution domain as one exact linear image, and cancel its finite positive
measure. The archimedean compact-unitary block identity gives `det(1+C^2)=|det d|^2`; the CM-place
parametrization and adelic product formula then combine finite and infinite factors to obtain the
inverse-height normalization used by `MatchingMonomial`.

Focused placeholder scans are clean. Lower product-formula/local-module inputs and the remaining
Sobolev/theta-kernel branches still require reconciliation. The field remains `M`; counts remain
30/34. No local Lean compilation is claimed, and Schanuel remains untouched.

### `siegelWeilUnitarySchrodinger`: Schrodinger-Fock/Cartan compact-finiteness closure (2026-11-24)

Thirteen clean implementation files add 862 nonempty source lines and raise the corrected field
total from 38,192 to 39,054. They construct and identify the doubled Schrodinger Weil datum, prove
that the Schrodinger transform is a linear bijection onto Schwartz-Bruhat functions, reduce Fock
membership to a finite annihilation test, and derive polynomial-Gaussian slices from repeated
annihilation. The shifted standard character is descended explicitly to the base field and its
archimedean parameters are computed exactly.

On the group side, block-matrix conjugation and positivity prove that the standard doubled
involution is Cartan. The standard unitary chart, its inverse, the Levi block, and its determinant
are continuous; the parabolic is closed and the standard level subgroup compact, giving the
Iwasawa height. Weil action by compact elements commuting with Cartan transports annihilation
operators and preserves Fock degree. A common finite level for compact translates, together with
finite dimensionality at fixed level and degree, then proves compact-finiteness of Fock vectors.

Focused placeholder scans are clean. The lower annihilation/polynomial-Gaussian suppliers,
common-level and fixed-degree finite-dimensionality implementations, and remaining doubled-basis
inputs form the next frontier. The field remains `M`; counts remain 30/34. No local Lean
compilation is claimed, and Schanuel remains untouched.

### `siegelWeilUnitarySchrodinger`: annihilation/polynomial-Gaussian Fock equivalence (2026-11-24)

Seven clean implementation files add 781 nonempty source lines and raise the corrected field total
from 39,054 to 39,835. They compute the exact intertwining of doubled theta annihilation with the
Schrodinger differential operator, decompose arbitrary doubled annihilation directions through the
inverse doubled basis and Cartan involution, and solve the resulting finite-dimensional slice PDE
as a polynomial times the standard Gaussian.

The converse is also implemented: a finite set of evaluations reconstructs the relevant
finite-dimensional finite-adelic function space, allowing polynomial-Gaussian slices to be
reassembled into the global Fock span. Direct differentiation proves that each annihilation lowers
polynomial degree, so every sufficiently long arbitrary annihilation word vanishes. Injectivity of
the Schrodinger transform follows from Heisenberg translation, theta periodisation, uniqueness of a
summable series, and nonvanishing of the additive character. The two directions of the adelic
Schwartz-Bruhat characterization are then joined.

Focused placeholder scans are clean. Twelve newly identified coordinate, doubled-basis,
compact-level, Cartan, and finite-dimensionality implementations remain on this branch. The field
remains `M`; counts remain 30/34. No local Lean compilation is claimed, and Schanuel remains
untouched.

### `siegelWeilUnitarySchrodinger`: coordinate/compact-level finite-dimensional closure (2026-11-24)

Twelve clean implementation files add 1,586 nonempty source lines and raise the corrected field
total from 39,835 to 41,421. They close the remaining twelve of the nineteen direct implementations
identified below the Schrodinger-Fock/Cartan branch.

The proofs give the doubled basis Gram identity and explicit inverse; uniqueness of an adelic
matrix from its CM-type complex components and finite part; an explicit theta-periodisation inverse
to the Schrodinger transform; and the open-level, compact finite-support, rapid-decay proof that the
transform is Schwartz-Bruhat. A Leibniz-word induction proves that tensor/delta Fock degrees add.

Compactness supplies one open level for all compact translates. At fixed level, annihilation gives
a Cauchy-Riemann equation and a quantitative local norm contraction; a finite compact subcover makes
finitely many evaluations injective. Induction on words in finitely many annihilation directions
then proves finite dimensionality at fixed Fock degree. The required compact Cartan element is
constructed from adelic idempotents and a normalized phase, and all main hypotheses receive
explicit witnesses.

The rational-move proof tracks unitary decomposition, self-dual lattices, determinant roots, Weil
actions, and true-theta factors before cancelling a nonzero scalar. The comparison layer also
identifies Siegel parabolics, Witt indices, self-dual measures, Weil representations, sections,
convergence predicates, and theta sums across the two formulations.

Focused placeholder scans are clean. Lower periodisation/decay, adelic phase, finite-generation,
and rational-move suppliers remain to be reconciled. The field remains `M`; counts remain 30/34.
No local Lean compilation is claimed, and Schanuel remains untouched.

### `siegelWeilUnitarySchrodinger`: polynomial PDE/half-space derivative core (2026-11-24)

Three clean implementation files add 458 nonempty source lines and raise the corrected field total
from 41,421 to 41,879. Removing the nonzero Gaussian conjugates annihilation to constant
directional differentiation; multilinearity reduces arbitrary directions to coordinates, and the
finite-order derivative criterion yields a polynomial in real/imaginary coordinates, then in
`z`/`conj z`.

The diagonal-half formula is proved by differentiating under the covolume-one integral with an
explicit uniform theta bound. The dual-half formula rewrites the Heisenberg phase as a complex
exponential and evaluates its derivative, with Hermitian trace conjugation fixing the exact sign
and linear coefficient.

Focused placeholder scans are clean. The finite-derivative polynomial theorem and the two lower
mixed-model derivative suppliers are the next direct frontier. The field remains `M`; counts
remain 30/34. No local Lean compilation is claimed, and Schanuel remains untouched.

### `siegelWeilUnitarySchrodinger`: finite Taylor/mixed-source derivative closure (2026-11-24)

Three clean implementation files add 280 nonempty source lines and raise the corrected field total
from 41,879 to 42,159. Exact finite Taylor expansion, diagonal iterated Frechet derivatives, and an
explicit polynomial for every diagonal multilinear form prove the finite-derivative polynomial
criterion used above.

For the dual mixed-model direction, a uniform derived-theta bound justifies differentiation under
the finite fundamental-domain integral. The resulting character is an explicit exponential; its
derivative and the positive `2*pi` factor yield the required norm lower bound.

Focused placeholder scans are clean. The shared mixed-source Heisenberg functional identity is the
next direct frontier. The field remains `M`; counts remain 30/34. No local Lean compilation is
claimed, and Schanuel remains untouched.

### `siegelWeilUnitarySchrodinger`: mixed-source Heisenberg functional identity (2026-11-24)

One clean 77-line implementation raises the corrected field total from 42,159 to 42,236. It proves
the translation, character-multiplication, and anisotropic-action laws for the three mixed
Heisenberg directions, establishes parameter continuity through quotient integration, and proves
periodisation by separate rank-zero and positive-rank Witt-coordinate arguments.

The focused placeholder scan is clean. Quotient-integral continuity and the two Witt-coordinate
suppliers are the next direct frontier. The field remains `M`; counts remain 30/34. No local Lean
compilation is claimed, and Schanuel remains untouched.

### `siegelWeilUnitarySchrodinger`: quotient continuity/Witt-coordinate bridge (2026-11-24)

Three clean implementation files add 239 nonempty source lines and raise the corrected field total
from 42,236 to 42,475. Periodicity and compactness of one fundamental domain give uniform local
control, continuity, and a local bound for parameterized quotient integrals; continuous additive
equivalences preserving the rational lattice transport the Haar measure and fundamental domain and
hence preserve the integral.

The positive-rank Witt bridge identifies the isotropic splitting, coordinate maps, mixed integral,
restriction model, and unipotent subgroup memberships by explicit matrix identities. The rank-zero
case is proved independently: all isotropic matrices are zero, the integrand is constant, volume
one evaluates the integral, and all Levi/unipotent terms are identities.

Focused placeholder scans are clean. Positive-rank restriction and theta-summability suppliers
remain the next frontier. The field remains `M`; counts remain 30/34. No local Lean compilation is
claimed, and Schanuel remains untouched.

### `siegelWeilUnitarySchrodinger`: adjoint-decomposition interface/Heisenberg laws (2026-11-24)

Two clean files add 113 nonempty source lines and raise the corrected field total from 42,475 to
42,588. The adjoint-decomposition file supplies the exact coordinate and restriction-integral API
and one explicit dimension-three split, but its general tower constant-term formulas remain
proposition contracts. A separate thin theorem combines the already proved Heisenberg closure,
composition, and symplectic-invariance laws.

Focused placeholder scans are clean. Theta-series summability on the covolume domain is the next
direct supplier. The field remains `M`; counts remain 30/34. No local Lean compilation is claimed,
and Schanuel remains untouched.

### `siegelWeilUnitarySchrodinger`: covolume-domain theta Fourier reconstruction (2026-11-24)

One clean 614-line implementation raises the corrected field total from 42,588 to 43,202. It first
proves abstract Fourier reconstruction at zero for continuous periodic functions on a
covolume-one additive quotient, using character orthogonality, absolute summability, and character
separation.

An open theta level then supplies finitely many scaled rational directions. Their symplectic
frequency map is injective, and level invariance forces every nonzero Fourier coefficient onto an
integer lattice. Repeated Heisenberg differentiation gives a product of inverse quadratic weights,
proving absolute summability. Explicit isotropic-coordinate pairing identities identify these
coefficients with the restriction integrals, so their total sum is exactly `f 0`.

Focused placeholder scans are clean. The restriction-properties, rational annihilator,
character-separation, and adelic-coordinate suppliers remain below this result. The field remains
`M`; counts remain 30/34. No local Lean compilation is claimed, and Schanuel remains untouched.

### `siegelWeilUnitarySchrodinger`: isotropic restriction properties (2026-11-24)

One clean 155-line implementation raises the corrected field total from 43,202 to 43,357. It proves
the coordinate maps' continuity and lattice compatibility, fundamental-domain translation
invariance, restricted-integral integrability and continuity, quasi-periodicity, open level, and
the middle/isotropic Heisenberg action laws. Hence restriction produces a genuine theta function
on the residual space.

The nonzero-restriction existence assertion still uses an independent supplier. Focused placeholder
scans are clean. Character separation and the rational symplectic annihilator remain next. The
field remains `M`; counts remain 30/34. No local Lean compilation is claimed, and Schanuel remains
untouched.

### `siegelWeilUnitarySchrodinger`: Fourier uniqueness and rational annihilator (2026-11-24)

Two clean implementations add 437 nonempty lines, raising the corrected field total from 43,357 to
43,794. The Fourier-uniqueness file proves that quotient characters generate a self-adjoint algebra
which separates points, invokes Stone-Weierstrass density, and upgrades vanishing character
coefficients to vanishing against every continuous test function. Testing against the conjugate and
using continuity turns zero mean square into pointwise zero.

The annihilator file proves scalar adelic rationality from archimedean trace duality, density, strong
approximation, and local character nontriviality; descends tensor coordinates through a trace-dual
basis; and uses explicit matrix entries plus inverse symplectic Gram matrices to identify the
rational matrix lattice with its exact character annihilator.

Focused placeholder scans are clean. Local-character/trace inputs and the compact-domain mean-square
supplier are next. The field remains `M`; counts remain 30/34. No local Lean compilation is claimed,
and Schanuel remains untouched.

### `siegelWeilUnitarySchrodinger`: local characters and mean square (2026-11-24)

Six clean implementations add 383 nonempty lines, raising the corrected field total from 43,794 to
44,177. They establish continuity and derivative transport for adelic one-parameter groups; local
nontriviality of the standard character; extension of rational-integral character identities to
integral finite adeles by strong approximation; and rational, alternating biadditivity of the
adelic symplectic form.

The trace-character construction builds a continuous finite-adele character modulo the integral
lattice, couples it to an arbitrary continuous archimedean trace extension, proves cancellation on
rational points, and gives an explicit nontrivial value. The compact-quotient mean-square result
normalizes Haar measure, controls periodic functions on a compact covering set, and proves the same
mean-square constant works for every fundamental domain and Haar normalization.

Focused placeholder scans are clean. Strong approximation, openness of the integral lattice, and
the underlying standard-character construction are next. The field remains `M`; counts remain
30/34. No local Lean compilation is claimed, and Schanuel remains untouched.

### `siegelWeilUnitarySchrodinger`: approximation and quotient-measure base (2026-11-24)

Five clean implementations add 1,054 nonempty lines, raising the corrected field total from 44,177
to 45,231. They prove finite-adele strong approximation modulo a positive integer by simultaneous
integral congruences and valuation control; openness of scaled completed lattices by finite-basis
coordinates and denominator clearing; and uniqueness of the standard global character from its
archimedean component. The CM-type computation pairs conjugate embeddings to recover field trace
and hence the finite rational character formula.

The quotient-measure file constructs measurable orbit sections from a countable basis, defines the
quotient measure through section pushforwards, proves independence of section together with the
corresponding integral formulas, and specializes the theory to properly discontinuous actions and
discrete subgroups. Three early open-lattice results are compatibility wrappers over lower proved
lemmas; the later coordinate proof is substantive.

Focused placeholder scans are clean. Simultaneous congruence/local-neighborhood suppliers and the
independent nonzero theta-restriction result remain below the current frontier. The field remains
`M`; counts remain 30/34. No local Lean compilation is claimed, and Schanuel remains untouched.

### `siegelWeilUnitarySchrodinger`: nonzero restriction supplier (2026-11-24)

One clean 142-line implementation raises the corrected field total from 45,231 to 45,373. It proves
that an isotropic frame has the required matrix right inverse and exactly reflects membership in the
rational lattice. A nonzero theta function is translated to be nonzero at the origin; if every
isotropic restriction vanished, those integrals would be all Fourier coefficients of a continuous
periodic function on the compact quotient. Character separation and rational symplectic
self-annihilation then force that function to vanish identically, a contradiction.

Focused placeholder scans are clean. The formerly independent nonzero-restriction input is now
audited as a substantive theorem rather than an unchecked contract. Nonzero-theta existence and
the remaining adelic coordinate suppliers are next. The field remains `M`; counts remain 30/34. No
local Lean compilation is claimed, and Schanuel remains untouched.

### `siegelWeilUnitarySchrodinger`: initial nonzero theta (2026-11-24)

One clean 113-line implementation raises the corrected field total from 45,373 to 45,486. Spectral
decomposition and eigenvalue signs construct the Cartan involutions that turn the Hermitian Gram
forms positive definite. The self-dual vacuum theorem then supplies a nonzero oriented theta
function, and explicit symplectic coordinate equivalences transport it to arbitrary rank order
without losing rational, finite, or infinite compatibility.

Focused placeholder scans are clean. The remaining core nonvanishing dependency is
`VacuumO.exists_ne_zero`; the current file discharges its Cartan and coordinate hypotheses rather
than proving the vacuum theorem itself. The field remains `M`; counts remain 30/34. No local Lean
compilation is claimed, and Schanuel remains untouched.

### `siegelWeilUnitarySchrodinger`: vacuum Gaussian construction (2026-11-24)

Eight clean implementations add 1,009 nonempty lines, raising the corrected field total from 45,486
to 46,495. Seven accompanying statement interfaces were checked separately and merely forward
proved implementation theorems; they contain no axioms or proof gaps.

The vacuum is an explicit Heisenberg Gaussian series. Coercive positivity and finite lattice-point
counts prove convergence, a separating-character argument chooses a nonzero member of the family,
and differentiated exponential-series estimates prove the real Fock annihilation equations.
Reindexing gives rational theta quasi-periodicity, while an open completed lattice supplies the
finite level. Explicit real symplectic forms, half-form algebra, a completed-lattice semicharacter,
and a nonzero mean-square normalization complete the global theta vacuum.

Focused placeholder scans are clean. Thus `VacuumO.exists_ne_zero` is now audited as a substantive
construction. Its four direct analytic suppliers (differentiated exponential series, character
nonvanishing, Gaussian summability, and coercivity) are next. The field remains `M`; counts remain
30/34. No local Lean compilation is claimed, and Schanuel remains untouched.

### `siegelWeilUnitarySchrodinger`: Gaussian analytic base (2026-11-24)

Four clean implementations add 378 nonempty lines, raising the corrected field total from 46,495
to 46,873. Uniform exponentially weighted majorants justify all derivatives of the infinite
exponential series. A finite character-killing argument plus an `l1` tail bound guarantees a
nonzero member. Completing the square and inverse-power lattice summability handle Gaussian cosets,
while compactness of the unit sphere turns pointwise positivity into a uniform quadratic lower
bound.

Focused placeholder scans are clean, and these four files depend only on `Mathlib`; the analytic
nonvanishing branch has therefore reached the library boundary. The field remains `M`; counts
remain 30/34. No local Lean compilation is claimed, and Schanuel remains untouched.

### `siegelWeilUnitarySchrodinger`: self-dual completed lattice (2026-11-24)

Two clean implementations add 417 nonempty lines, raising the corrected field total from 46,873 to
47,290. Matrix saturation and an inverse-Gram rank-one expansion show that every rational matrix
enters the rational lattice after one positive integer scaling. Strong approximation then splits
finite adelic coordinates into rational and completed-lattice parts, and the standard character
identifies the completed lattice with its exact annihilator.

Integral split idempotents decompose lattice elements into half-lattice pieces plus doubles. Together
with the Heisenberg composition law this proves that every lattice translation acts on all vacuum
functions by one common sign. The accompanying statement files are proof-forwarding interfaces.

Focused placeholder scans are clean. Dual-family, rank-one self-duality, and split-idempotent
suppliers remain next. The field remains `M`; counts remain 30/34. No local Lean compilation is
claimed, and Schanuel remains untouched.

### `siegelWeilUnitarySchrodinger`: dual lattices and dyadic splitting (2026-11-24)

Four clean implementations add 432 nonempty lines, raising the corrected field total from 47,290 to
47,722. Projective lifting and localization construct finite dual lattice families. Trace-dual
fractional ideals and those families prove the exact rank-one self-duality criterion for the
rational matrix lattice.

At primes over `2`, Hensel lifting produces a quadratic root with invertible derivative, and an
explicit tensor identity converts it into complementary integral idempotents. The finitely many
dyadic places plus an integral `1/2` outside them yield the global finite-place decomposition needed
for the uniform Heisenberg sign.

Focused placeholder scans are clean; the four statement files only forward these proofs. Trace-dual
ideal and local-completion suppliers remain next. The field remains `M`; counts remain 30/34. No
local Lean compilation is claimed, and Schanuel remains untouched.

### `siegelWeilUnitarySchrodinger`: principal ideal datum (2026-11-24)

Two clean implementations add 358 nonempty lines, raising the corrected field total from 47,722 to
48,080. A quadratic minimal-polynomial and discriminant computation identifies the different ideal
with the ideal generated by the imaginary quadratic element. Galois conjugation gives the field
norm formula, and equality of absolute norms upgrades an inclusion to the exact formula for an
extended ideal times its conjugate.

The short principal-datum module merely combines these proved results; it adds no assumption.
Focused placeholder scans are clean. `HostInt` trace duality and finite local-completion foundations
remain next. The field remains `M`; counts remain 30/34. No local Lean compilation is claimed, and
Schanuel remains untouched.

### `siegelWeilUnitarySchrodinger`: integral trace representation (2026-11-24)

The clean `HostInt` implementation adds 374 nonempty lines, raising the corrected field total from
48,080 to 48,454. Integral trace control, trace separation, localized-module denominator clearing,
and finite-rank Riesz representation identify the dual of the host lattice with the lattice itself.
The trace-dual fractional-ideal formula and base-lattice unimodularity return the representing
vector to the integral lattice, proving the integral pairing map bijective; the two sign branches
then give `efW_unimod_of`.

The focused placeholder scan is clean. Finite residue fields and adic completion remain the next
local foundation. The field remains `M`; counts remain 30/34. No local Lean compilation is claimed,
and Schanuel remains untouched.

### `siegelWeilUnitarySchrodinger`: finite local normal forms (2026-11-24)

The clean `FiniteResidueFieldAdicCompletionIntegers` implementation adds 876 nonempty lines,
raising the corrected field total from 48,454 to 49,330. Adic completeness, finite residue fields,
semi-local PID frames, common-denominator Gram control, and a precise completed-lattice membership
criterion feed a Henselian Hermitian factorization. The result is a lattice-preserving orthogonal
frame, local isometry for modular lattices at every finite place, and finiteness of the places where
the chosen isometry is nontrivial.

The last global-congruence step calls the published `Landherr` and `HasseNormSt` interfaces. The
focused placeholder scan is clean, but those interfaces remain to be traced and audited below this
file. The field remains `M`; counts remain 30/34. No local Lean compilation is claimed, and
Schanuel remains untouched.

### `siegelWeilUnitarySchrodinger`: Hasse norm S-unit core (2026-11-24)

The Hasse norm implementation, its S-unit core, and the Landherr/Hasse assembler add 215 fully read
nonempty lines, raising the corrected field total from 49,330 to 49,545. Auxiliary places identify
the relevant local-square intersection with S-unit squares; upper and lower subgroup-index bounds
then force the global-norm subgroup to equal the local-norm subgroup on S-units. This supplies the
quadratic Hasse norm interface used by the finite local-normal-form package.

There are no Lean proof placeholders; `admitted` is a mathematical predicate name here. Its
auxiliary-place and index-bound inputs, plus the separate 308-line Landherr core, remain active
frontiers. The field remains `M`; counts remain 30/34. No local Lean compilation is claimed, and
Schanuel remains untouched.

### `siegelWeilUnitarySchrodinger`: Landherr isotropy core (2026-11-24)

The Landherr core and standard-form adapter add 317 clean nonempty lines, raising the corrected
field total from 49,545 to 49,862. Local valuation arguments settle high-dimensional finite-place
isotropy; Hasse norm handles the quaternary case. Simultaneous weak approximation then supports an
induction that converts local isotropy and real indefiniteness into global isotropy, which the
imported isotropy-to-Hermitian-classification theorem turns into `Landherr` and `LandherrSt`.

The trace-form congruence conversion and the Hasse S-unit auxiliary/index lemmas remain active
frontiers. Focused placeholder scans are clean. The field remains `M`; counts remain 30/34. No
local Lean compilation is claimed, and Schanuel remains untouched.

### `siegelWeilUnitarySchrodinger`: trace to Hermitian isometry (2026-11-24)

The clean 193-line trace-form conversion raises the corrected field total from 49,862 to 50,055.
An involution-fixed-field argument bounds the extension dimension, polarization recovers trace
cross terms, and orthogonal-line induction upgrades a fixed-field trace isometry to an
extension-linear Hermitian isometry. Matrix conversion yields the required congruence with
nonzero determinant.

The Hermitian diagonalization and Witt extension suppliers, plus the remaining Hasse S-unit index
inputs, remain next. The field remains `M`; counts remain 30/34. No local Lean compilation is
claimed, and Schanuel remains untouched.

### `siegelWeilUnitarySchrodinger`: diagonalization and Witt extension (2026-11-24)

The clean Hermitian diagonalization and Witt-extension implementations add 703 nonempty lines,
raising the corrected field total from 50,055 to 50,758. Orthogonal-kernel induction constructs a
diagonalizing basis. Explicit quasi-reflections and a well-founded graph-extension argument then
extend arbitrary subspace isometries to full general-linear isometries. The matrix layer also proves
cancellation of a shared nondegenerate block under stable congruence.

Focused placeholder scans are clean. The seven direct Hasse S-unit suppliers total 725 nonempty
lines and remain next. The field remains `M`; counts remain 30/34. No local Lean compilation is
claimed, and Schanuel remains untouched.

### `siegelWeilUnitarySchrodinger`: Hasse S-unit index suppliers (2026-11-24)

Seven clean implementations add 725 nonempty lines, raising the corrected field total from 50,758
to 51,483. Exact S-unit square-class size and an inductive auxiliary-place construction realize all
local square patterns. Valuation correction then proves generation by enlarged S-units and local
squares. Independent finite and real nonnorms give the local-norm lower bound, while local unit
square indices and the norm of `2` give the complementary upper bound. A quadratic-extension
involution formula plus S-unit Hilbert 90 supplies the first inequality.

Focused placeholder scans are clean. Twenty-three direct lower proof modules/adapters remain,
including specified square/nonsquare places, square approximation, Hilbert 90, local nonnorms, and
local unit-square indices. The field remains `M`; counts remain 30/34. No local Lean compilation is
claimed, and Schanuel remains untouched.

### `siegelWeilUnitarySchrodinger`: local square patterns and S-unit Hilbert 90 (2026-11-24)

Five clean implementations add 457 nonempty lines, raising the corrected field total from 51,483
to 51,940. Weak approximation realizes simultaneous finite square classes and real signs. Explicit
valuation-parity obstructions produce local nonnorms. A finite-index contradiction proves existence
of places with prescribed square/nonsquare behavior without assuming Chebotarev. Ordinary Hilbert
90 is corrected by a base-field valuation adjustment to produce an S-unit witness.

Focused placeholder scans are clean. Quadratic-extension structure, nonsquare normal forms,
even-norm valuation control, valuation correction, and the local-norm non-fullness theorem remain
active lower dependencies. The field remains `M`; counts remain 30/34. No local Lean compilation is
claimed, and Schanuel remains untouched.

### `siegelWeilUnitarySchrodinger`: quadratic extensions and square-class algebra (2026-11-24)

Five clean implementations add 314 nonempty lines, raising the corrected field total from 51,940
to 52,254. The adjoined-root construction proves all quadratic-extension structure and Hilbert 90
by coordinates. Finitely generated abelian-group decomposition gives the exact square-class index,
while independent subgroup obstructions inject a Boolean cube into the quotient and give the
needed power-of-two lower bound.

The short involution formula still depends on two lower index identities. S-unit rank, local
unit-square indices, and quadratic place-counting suppliers also remain active. The field remains
`M`; counts remain 30/34. No local Lean compilation is claimed, and Schanuel remains untouched.

### `siegelWeilUnitarySchrodinger`: S-unit rank and local square indices (2026-11-24)

Eleven clean implementations add 590 nonempty lines, raising the corrected field total from 52,254
to 52,844. A valuation exact sequence, class-group supported elements, and Dirichlet unit rank give
the exact S-unit rank. Unit filtrations and residue representatives bound local square classes;
divisibility by `(2)` controls their global product. Lying-over, quadratic split-place counts, and
real embedding extensions supply the finite and infinite place inequalities. Explicit uniformizer
products realize the needed valuation corrections, and the two norm-index inequalities prove the
local-norm join is not full.

Focused placeholder scans are clean. High-unit filtration, uniformizer/residue construction,
quadratic Galois and split-prime results, and two involution-index identities remain below this
boundary. The field remains `M`; counts remain 30/34. No local Lean compilation is claimed, and
Schanuel remains untouched.

### `siegelWeilUnitarySchrodinger`: local quadratic defect closure (2026-11-24)

Eleven clean implementations add 1,146 nonempty lines, raising the corrected field total from
52,844 to 53,990. Uniformizers and finite residue representatives make the high-unit filtration
quantitative and lift its square-index bound to the entire local multiplicative group. Explicit
quadratic embeddings prove local splitting, while pure subgroup arguments close the two missing
involution-index identities.

Quadratic-defect descent reduces every local nonsquare to a valuation-parity, odd-defect, or
even-norm normal form. In residue characteristic two, finite-field squaring supplies square
approximations and a missing Artin--Schreier residue class constructs the required even-order norm
unit.

Focused placeholder scans are clean. Three lower defect/even-norm suppliers and any remaining
direct local square adapter stay active. The field remains `M`; counts remain 30/34. No local Lean
compilation is claimed, and Schanuel remains untouched.

### `siegelWeilUnitarySchrodinger`: quadratic-defect foundations (2026-11-24)

Four clean implementations add 276 nonempty lines, raising the corrected field total from 53,990
to 54,266. Finite-field Frobenius and density provide the residue-square approximation; an explicit
factorization proves the even-order norm statement; a scaled unit-square correction strictly
improves even quadratic defect; and a closed-ball contraction proves the local square criterion.

Focused placeholder scans are clean, with no further proof-module imports below these files. The
local quadratic-defect branch is therefore closed. A new full import-closure comparison is still
required before the RH package can be declared completely audited or any Schanuel work can begin.
The field remains `M`; counts remain 30/34. No local Lean compilation is claimed, and Schanuel
remains untouched.

### `siegelWeilUnitarySchrodinger`: finite-place `GenA` reduction closure (2026-11-24)

Ten clean files add 792 nonempty lines, raising the corrected field total from 54,266 to 55,058.
They prove the finite-place integral-unit package used by global unitary generation: conjugation
orbits of maximal ideals, fixed and exchanged residue-field reductions, simultaneous CRT lifting,
Schur-complement invertibility, and the lift back to completed integer rings.

The resulting `locFin_of` is applied by the already counted `GenAHf` wrapper to the previously
audited field/split reduction, gluing, and unit theorems. Thus the finite-place conditional inputs
are discharged and the former `GenA` finite-reduction frontier is closed. Focused placeholder scans
are clean. The field itself remains `M` pending reconciliation of its other open branches; counts
remain 30/34. No local Lean compilation is claimed, and Schanuel remains untouched.

### `siegelWeilUnitarySchrodinger`: root reconciliation and promotion (2026-11-24)

The final source proof has now been reconciled at every actual root call. `lit` applies `top7` to
`genA_hf`, `gIdil_gen wtc genA_hf`, and `coefND`. The finite-place gap beneath `genA_hf` was closed
in the preceding tranche. The `gIdil_gen` branch is the already audited global Gauss/dilation chain,
ending at the explicit local actions, Plancherel law, Gaussian transformations, and matrix algebra.

The `coefND` call expands into ten BlockDecomposition implementations plus the `IfrBAdd` and
Schrodinger-matching records. Their exact 1,718-line implementation batch was previously audited;
the matching record's real, finite, Fock-height, Haar, Iwasawa, and value-side suppliers are the
subsequent chain ending in the self-dual-lattice, finite-local-normal-form, Landherr, and Hasse-norm
closures above. Finally, the published bridge uses the audited theta-integrability, unitary Iwasawa
section, standard-section coset convergence, and `wtc` from the audited Siegel core.

A focused scan of the six root assemblers is clean. No conditional proposition remains at the
field's operational boundary, so `siegelWeilUnitarySchrodinger` is promoted from `M` to `A`. The
corrected audited total remains 55,058 nonempty lines because the root assemblers were counted in
the initial front-end batches. Unresolved counts become 29/34. This does not complete the full RH
audit. No local Lean compilation is claimed, and Schanuel remains untouched.

### `siegelEisensteinContinuation`: root and section/divisibility front end (2026-11-24)

Five clean implementations establish a new field subtotal of 511 nonempty lines. The standard
section is built from the explicit `Psi` chart and its rational, parabolic, compact, and block-
determinant laws. The general chart section transports it across the continuous doubled-unitary
chart and the conjugated compact subgroup. The scalar section pulls wall continuation and its
growth bound back through a continuous group equivalence while preserving compact finiteness.

The divisibility implementation factors an entire multiplier at each point into a finite zero
order times a nonvanishing analytic unit; the quotient then defines a meromorphic continuation,
and uniform inverse-unit bounds preserve moderate growth. The 200-line `tTop` implementation
constructs the correct induced section, rewrites its height through the chart, obtains two positive
coset-sum growth bounds, and applies that divisibility mechanism to produce the published
continuation.

Focused placeholder scans are clean. The next active boundaries are positive-sum growth beneath
`GrowPf`, the spherical wall-continuation package, and the local/global dictionary, block-
determinant, extension, and parabolic laws. Previously audited unitary-chart and Iwasawa suppliers
will be cross-checked without recounting. The field remains `M`; unresolved counts remain 29/34.
No local Lean compilation is claimed, and Schanuel remains untouched.

### `siegelEisensteinContinuation`: positive-sum and spherical growth (2026-11-24)

Four clean implementations add 383 nonempty lines and raise this field's subtotal from 511 to 894.
The short front end rewrites the required positive coset sum as a translated spherical Eisenstein
series. The spherical implementation bounds an arbitrary induced section on the compact Iwasawa
factor, sums the resulting height power over Siegel cosets, and propagates the estimate under right
translation by the global height's submultiplicativity.

The quantitative foundation proves local algebra norms are bounded by squared completion norms,
bounds Levi determinants by adelic matrix height at every finite and infinite place, and combines
this with compact Iwasawa decomposition to obtain a uniform polynomial estimate for
`hgt(x*y)`. This supplies exactly the growth input consumed by `tTop`. The same source file contains
a separate Lagrangian-term application; it was read but is not treated as a dependency of the
current root theorem.

Focused placeholder scans are clean. The next active boundaries are the spherical coset-series
absolute convergence theorem and the wall/dictionary/block-determinant continuation packages.
The field remains `M`; unresolved counts remain 29/34. No local Lean compilation is claimed, and
Schanuel remains untouched.

### `siegelEisensteinContinuation`: spherical coset absolute convergence (2026-11-24)

The clean 282-line `DetGramSmul` implementation raises this field's subtotal from 894 to 1,176.
Its real reduction constructs a uniformly bounded matrix representative by integral lattice
generators, successive binary row rescaling, Gram-determinant index comparison, and a bounded-
inverse theorem. Its adelic reduction joins that representative to a compact finite-adele set and
uses a normalized half-idele to control both matrix and inverse entries.

For Siegel cosets, Iwasawa decomposition and rational-coset injectivity reduce the height series to
a lattice family with uniformly bounded fibres; a power-summability theorem then gives absolute
convergence whenever the exponent exceeds the doubled rank. This proves `sphConv`, the precise
input used by the preceding spherical-growth layer.

Focused placeholder scanning is clean. Active lower suppliers now include the compact adelic
cover, skew-Hermitian cover, lattice generator/index and bounded-inverse lemmas, fibre-cardinality
power summability, and the normalized half-idele identity. The continuation field remains `M`;
unresolved counts remain 29/34. No local Lean compilation is claimed, and Schanuel remains
untouched.

### `siegelEisensteinContinuation`: adelic cover and lattice-count closure (2026-11-24)

Twelve clean implementations add 939 nonempty lines and raise this field's subtotal from 1,176 to
2,115. Real-place rounding and powers of the half-idele give compact adelic representatives with
explicit exponential cardinality. A trace-zero CM basis converts this to skew-Hermitian matrix
covers, while discreteness makes rational points in compact tensor-adele sets finite and forces
sufficiently contracted representatives to vanish.

On the lattice side, integral generators of the exact rank, scalar-extension linear independence,
Gram-determinant index comparison, and compact boundedness of matrix inverses produce the real
reduction constants. Finite-adele denominator clearing and strong approximation construct the
integral translating lattice. Explicit CM tensor splitting and the spanning theorem for all complex
embeddings then glue finite and infinite reductions. Finally, bounded fibre cardinalities reduce
the height series to a finite product of geometric series.

Focused placeholder scans are clean. This closes the main cover/counting mechanism below
`sphConv`; its remaining imported strong-approximation and tensor-splitting foundations still need
overlap reconciliation. The wall-continuation and dictionary/block-law branches remain active.
The field stays `M`; unresolved counts remain 29/34. No local Lean compilation is claimed, and
Schanuel remains untouched.

### `siegelEisensteinContinuation`: shared adelic topology and base change (2026-11-24)

Eight clean implementations add 634 nonempty lines and raise this field's subtotal from 2,115 to
2,749. Finite strong approximation uses Dedekind-domain valuations and Chinese remaindering to
move a finite adele, including modulo a prescribed natural number, into the integral finite
adeles. Infinite rounding in an integral basis and the finite approximation theorem then produce
a compact fundamental set for the adele ring modulo the number field; finite-dimensional tensor
coordinates transfer both discreteness and cocompactness to the lattice spaces used above.

The base-change layer explicitly distributes the tensor product over infinite and finite adeles,
identifies the archimedean tensor factor with the product over a CM type, and identifies the finite
tensor factor with finite adeles after scalar extension. The implementations prove continuity in
both directions, preservation of integral subgroups and prime idempotents, and compatibility of
CM conjugation with complex conjugation. The normalized half-idele and its tensor lift supply the
conjugation-invariant scaling element used by the compact-cover argument.

Focused placeholder scans are clean. The remaining lower imports include the local quotient-idele
construction, finite-adele base-change equivalence, openness of integral adelic lattices, and the
infinite-embedding/tensor-bijectivity infrastructure. The separate wall-continuation and
dictionary/block-law branches remain active. The field stays `M`; unresolved counts remain 29/34.
No local Lean compilation is claimed, and Schanuel remains untouched.

### `siegelEisensteinContinuation`: idelic quotient and adelic base-change foundations (2026-11-24)

Five clean implementations add 1,346 nonempty lines and raise this field's subtotal from 2,749 to
4,095. The largest implementation identifies fractional-ideal membership with local valuation
bounds, packages those bounds as adelic ideals, constructs the idelic action on fractional
ideals, and proves that every quotient-space linear equivalence is multiplication by a unique
finite idele. Its proof includes the approximation and completeness argument that reconstructs
the multiplier locally rather than assuming a class-field-theoretic black box.

The finite base-change implementation constructs the maps on every completed place, glues them
to the restricted product, and proves the tensor-to-finite-adele map bijective. Strong
approximation and completeness of integral finite adeles supply surjectivity, while coordinate
denominator control supplies injectivity; the resulting equivalence preserves integral elements,
prime support, and local valuation bounds. A separate open-lattice proof turns integral finite
adeles into explicit neighbourhoods after natural-number scaling and transfers them through a
tensor basis.

The archimedean side constructs and proves uniqueness of the continuous embedding attached to
each CM embedding. The LCSC layer proves local compactness, second countability, and Hausdorffness
for finite, infinite, and full adeles and transfers these properties to adelic unitary groups.
Previously audited `InfAdeleTensorBijective`, `Hat1`, and the inactive `T2SpaceAdeleRing` import
were not recounted.

Focused placeholder scans are clean. The new lower frontier consists of valuation/count
compatibility, integral finite-adele completeness, finite sets of places above a base set,
natural-multiple/open-neighbourhood lemmas, and the uniqueness theorem for infinite embeddings.
The field stays `M`; unresolved counts remain 29/34. No local Lean compilation is claimed, and
Schanuel remains untouched.

### `siegelEisensteinContinuation`: adelic arithmetic/topology leaf closure (2026-11-24)

Eleven clean implementations add 491 nonempty lines and raise this field's subtotal from 4,095 to
4,586. The arithmetic leaves identify completion valuations with fractional-ideal factor counts,
prove finiteness and existence of places above a base place together with ramification scaling,
and establish separatedness and compatible-system completeness for integral finite adeles.
Natural-number denominator lemmas move spanning vectors into integral lattices.

The topology leaves prove that integral finite adeles are open and that their positive
natural-number multiples form neighbourhoods of zero, first locally and then uniformly over the
restricted product. The diagonal number-field embedding is shown discrete by combining finite
integrality with a strict archimedean unit ball. The infinite tensor embedding is unique because
density of the base field determines its continuous restriction and pure tensors determine the
ring homomorphism. The small `CdScaleTieIff` interface supplies the exact `IsInfEmb` predicate used
by that argument.

Focused placeholder scans are clean. This closes the active shared adelic arithmetic/topology
branch beneath the spherical counting proof down to Mathlib and named formalism interfaces;
previously audited imports were not recounted. The independent wall continuation,
local/global-dictionary, block-determinant, extension, and parabolic-law branches remain active.
The field stays `M`; unresolved counts remain 29/34. No local Lean compilation is claimed, and
Schanuel remains untouched.

### `siegelEisensteinContinuation`: dictionary, section, determinant, and root induction front (2026-11-24)

Eight clean implementations add 885 nonempty lines and raise this field's subtotal from 4,586 to
5,471. The finite dictionary proves that tensor finite parts, integral subgroups, and the adelic
base-change equivalence agree; the archimedean dictionary identifies every CM embedding with one
of the two conjugate local realizations. The section law descends continuity through the compact
Iwasawa quotient and obtains a uniform operator bound from compactness.

The standard-section package identifies its abstract compact subgroup with the usual adelic
maximal compact, transports unitary conditions across real and complex completions, and proves
compactness and Iwasawa decomposition after reindexing. The block-determinant package proves
multiplicativity, inversion, continuity on the parabolic stabilizer, rational origin, and
vanishing of the logarithmic character on the compact factor. The extension law makes the
parabolic additive character into a continuous left-equivariant, right-compact-invariant function.
Closed embeddings of matrix units supply all required LCSC properties for general linear and
unitary subgroups.

The 107-line `SiegelMultOf` root assembly has also been read in full. It exposes the preceding
inputs and builds `sgAll` by strong induction on rank from rank one and the gallery induction
step. That assembly is clean, but its wall crossing, tube gallery, Levi quotient/decomposition,
unipotent convergence, test-function, mirabolic-generation, and rank-one suppliers still require
their own reconciliation.

Focused placeholder scans are clean. The direct dictionary/section/topology/block-law inputs are
closed, while the `sgAll` supplier graph is now the active frontier. The field stays `M`;
unresolved counts remain 29/34. No local Lean compilation is claimed, and Schanuel remains
untouched.

### `siegelEisensteinContinuation`: wall, parabolic, and CM transport laws (2026-11-24)

Three implementations and their statement bridges add 438 clean nonempty lines, raising this
field's subtotal from 5,471 to 5,909. The wall-law proof establishes left rational invariance and
right compact equivariance first in an absolute-convergence half-plane, extends both identities by
the identity theorem, and uses Phragmen--Lindelof on a vertical strip to obtain the required
uniform operator bound from the two boundary Eisenstein estimates.

The parabolic-law proof derives the GL and unitary characters from the block determinant, extends
their logarithms across compact Iwasawa decompositions, and proves closedness and continuity for
the relevant stabilizers. The CM transport proof transfers maximal compactness and Iwasawa
decomposition through the adelic conjugation ring equivalence, proves conjugation preserves the
integral tensor lattice, and matches the infinite embeddings and residue character.

Focused placeholder scans are clean. These are the exact three combination theorems consumed
directly by the continuation root. Their lower `StripEntire`/CM interfaces and the independent
`sgAll` rank-one/gallery supplier graph remain to be reconciled. The field stays `M`; unresolved
counts remain 29/34. No local Lean compilation is claimed, and Schanuel remains untouched.

### `siegelEisensteinContinuation`: tube crossing and gallery skeleton (2026-11-24)

The core interface, six implementations, and six statement bridges add 970 clean nonempty lines,
raising this field's subtotal from 5,909 to 6,879. `StripEntire` fixes the exact notions of tube
holomorphy, vertical-strip bounds, Eisenstein sections, walls, crossings, galleries, Levi pulls,
and transfer laws used throughout the induction rather than leaving them as informal predicates.

The identity-tube theorem propagates equality along complex lines in an open convex tube. The
tube-chain theorem applies Gaussian transforms on overlapping chambers, proves independence of
the real base point, and reconstructs one global holomorphic function by inverse transform. The
height lemma gives uniform compact-translation control, while the staged estimate proves the
bijective double-coset reindexing and justified iterated summation needed to localize a series.

The crossing theorem combines wall bounds, height Lipschitz estimates, and uniform summability to
continue an outer coset sum through a wall. The gallery theorem then glues five such continuations
through explicit affine chamber coordinates; analytic nonvanishing controls the scalar factors,
and the final one-variable slice recovers the desired Eisenstein family for the rank-induction
step.

Focused placeholder scans are clean. The analytic skeleton is explicit, but its Gaussian Fourier
transform/inversion estimates, uniform holomorphic-series and coarse coset bounds, and chamber
geometry helpers remain active imports. The transfer/twist, Levi, unipotent, mirabolic, and
rank-one branches of `sgAll` also remain. The field stays `M`; unresolved counts remain 29/34. No
local Lean compilation is claimed, and Schanuel remains untouched.

### `siegelEisensteinContinuation`: Levi transfer, twist, and scale laws (2026-11-24)

Three implementations and their statement bridges add 293 clean nonempty lines and raise this
field's subtotal from 6,879 to 7,172. The transfer theorem restricts a compact representation to a
Levi factor, identifies the corresponding section subspaces, and transports ordinary, first, and
last wall packages back through continuous comparison maps while preserving their asymptotic
operators and special values.

The twist theorem multiplies the compact representation by a unitary global character and proves
exact identities for section spaces, sections, Eisenstein series, and every component of a wall.
The scale theorem performs a positive rescaling of the complex parameter, including the induced
height twist, half-plane convergence, nonvanishing multiplier, left operator, local boundedness,
and the two Eisenstein boundary formulas.

Focused placeholder scans are clean. These close the transfer/twist/scale combinators used by
`sgStep`; their `CorrESymmCoe` and `Descend` foundations remain to be reconciled. The Levi
decomposition/quotient, convergence, unipotent, mirabolic, and rank-one branches remain active.
The field stays `M`; unresolved counts remain 29/34. No local Lean compilation is claimed, and
Schanuel remains untouched.

### `siegelEisensteinContinuation`: comparison extension and Levi geometry (2026-11-24)

Four implementations and two statement bridges add 1,645 clean nonempty lines and raise this
field's subtotal from 7,172 to 8,817. The descent interface fixes the exact twist, positive-scale,
and comparison maps consumed by the preceding combinators. `CorrESymmCoe` then realizes the
comparison map on the Levi-kernel fixed subspace: it restricts the compact representation,
extends sections through an Iwasawa representative, proves that the result is independent of the
noncanonical representative, and recovers continuity via compactness and ultrafilter limits.

The comparison proof also identifies section spaces, Eisenstein series, convergence packages,
and every field of the wall structures. Thus it closes the previously outstanding foundation of
the transfer theorem rather than merely supplying a pointwise formula. The full-block Levi proof
constructs the block projection and section, preserves unitary, compact, and rational points,
proves the Iwasawa factorization and height identity, and packages the result as the required
Levi decomposition.

For an arbitrary block subset, the quotient proof builds explicit coordinate projection and
extension matrices, proves multiplicativity and compatibility with the Hermitian form, splits the
determinant across the chosen block and its complement, transports the lower-rank Iwasawa
decomposition, and proves the pulled-back height formula. This supplies the concrete Levi quotient
used in the gallery induction.

Focused placeholder scans across all six files are clean. The comparison/descent and Levi
geometry foundations are now closed; convergence-group, unipotent, test-function, mirabolic,
rank-one, and lower analytic/gallery helpers remain active. The field stays `M`; unresolved counts
remain 29/34. No local Lean compilation is claimed, and Schanuel remains untouched.

### `siegelEisensteinContinuation`: block and unipotent convergence (2026-11-24)

Two implementations and their statement bridges add 445 clean nonempty lines and raise this
field's subtotal from 8,817 to 9,262. The block-convergence proof constructs the Pluecker/exterior-
power matrix from all fixed-cardinality minors and proves its multiplication, identity,
base-change, conjugate-transpose, integrality, compactness, and rationality laws. A determinant
and Cramer-rule argument reflects stabilization of the distinguished exterior basis vector back
to stabilization of the original coordinate block, so the induced map on parabolic cosets is
injective and preserves the height.

Every nontrivial coordinate subset is then embedded as one distinguished point among at least two
exterior basis vectors. The wall supplied by the rank-induction hypothesis gives convergence on
that one-point stabilizer, and injective reindexing pulls it back to the original block parabolic;
empty and full subsets reduce to the trivial quotient.

The unipotent proof develops reusable quotient-series lemmas: convergence pulls back along a group
homomorphism when stabilizers are reflected, and two nonnegative quotient sums combine over the
intersection stabilizer by an injection into the product of the two quotient spaces. Applying the
parabolic height law to the unitary subgroup then yields both required unipotent convergence
bounds from the block convergence group.

Focused placeholder scans across all four files are clean. The convergence-group and unipotent
branches used by `sgStep` are closed; test-function, mirabolic, rank-one, induction assembly, and
lower analytic/gallery helpers remain active. The field stays `M`; unresolved counts remain
29/34. No local Lean compilation is claimed, and Schanuel remains untouched.

### `siegelEisensteinContinuation`: gallery induction assembly (2026-11-24)

The `SiegelInductionFromGallery` implementation and statement bridge add 154 clean nonempty lines
and raise this field's subtotal from 9,262 to 9,416. Height packages are first shown stable under
subgroups, linear combinations, and extensional equality. A Levi quotient then converts each
proper complementary block's lower-rank `Sg` hypothesis into the two intermediate walls, while
the full Levi decomposition, twisting, and the mirabolic generator supply the first and last wall
packages with the exact affine height coordinates.

`sgStep` selects a coordinate, obtains uniform convergence constants for it and its complement,
normalizes the finite-cardinality coefficients, and feeds the five wall packages plus their
summability bounds to the gallery theorem. This is a genuine assembly node: it introduces no new
analytic continuation principle beyond the already exposed gallery, transfer, convergence, and
height interfaces.

Focused placeholder scans across both files are clean. The `SgStep` assembly is closed; its
mirabolic supplier, the independent rank-one base case, test-function branch, and lower
analytic/gallery helpers remain active. The field stays `M`; unresolved counts remain 29/34. No
local Lean compilation is claimed, and Schanuel remains untouched.

### `siegelEisensteinContinuation`: spherical test function (2026-11-24)

The implementation and statement bridge add 295 clean nonempty lines and raise this field's
subtotal from 9,416 to 9,711. A proper quadratic norm on the product of archimedean mixed spaces
is proved smooth with bounded sublevel sets, allowing a compactly supported Schwartz bump to be
built from `smoothTransition`. At finite places the construction uses the characteristic function
of integral finite adeles, with an explicit criterion showing that integrality is preserved and
reflected along a unimodular line.

For a column of an adelic maximal-compact matrix, unitary norm one at every infinite place and
integrality of the matrix and its inverse identify the tensor test function with the same radial
one-variable function. The associated global zeta integral is nonzero because its real integrand
is everywhere nonnegative and is strictly positive at the identity; continuity makes the positive
support an open set of positive Haar measure. These data assemble the exact `TestSph` package.

Focused placeholder scans across both files are clean. The spherical test-function branch is
closed; the mirabolic supplier, rank-one base case, and lower analytic/gallery helpers remain
active. The field stays `M`; unresolved counts remain 29/34. No local Lean compilation is claimed,
and Schanuel remains untouched.

### `siegelEisensteinContinuation`: CM mirabolic mirror (2026-11-24)

The implementation and statement bridge add 340 clean nonempty lines and raise this field's
subtotal from 9,711 to 10,051. The file proves that base change along the CM-Adele equivalence
reflects coordinate stabilizers and transports block determinants, rational points, maximal-
compact points, continuity, and logarithmic heights. The transpose-inverse automorphism exchanges
a coordinate block with its complement, preserves the compact subgroup, and turns the relevant
height into its negative.

These two comparison maps are packaged as mirabolic data for the direct and mirrored
configurations. Applying an abstract `MirGen` to them yields the first, middle, and last constant-
multiplier wall objects required by the CM continuation, with the complement and sign identities
proved explicitly rather than hidden by coercions.

Focused placeholder scans across both files are clean. The CM mirabolic transport layer is
closed, but its analytic `MirGen` supplier is still an active dependency; the rank-one base case
and lower analytic/gallery helpers also remain active. The field stays `M`; unresolved counts
remain 29/34. No local Lean compilation is claimed, and Schanuel remains untouched.

### `siegelEisensteinContinuation`: mirabolic generator assembly (2026-11-24)

The mirabolic implementation, statement bridge, and `MirGen` root wrapper add 122 clean nonempty
lines and raise this field's subtotal from 10,051 to 10,173. Haar averaging first projects an
arbitrary section to the compact-invariant subspace. The abstract core theorem supplies its wall,
residue, and endpoint data; a second application with the spherical scalar test function and its
nonvanishing zeta integral normalizes the scalar endpoint. Average membership and invariance then
turn the remaining endpoint operator into a continuous map between the exact section spaces.

The root wrapper makes the dependency boundary explicit: `SecLaw`, standard adelic data, block
determinants, Epstein convergence and main identity, general and spherical test functions are fed
through average membership/invariance, the master and principal identities, side-term unfolding
and convergence, and the zeta value at one to produce `MirGen`.

Focused placeholder scans across all three files are clean. The final mirabolic assembly is now
understood, but its `EpConv`/`EpMain`/`TestFun`, master/principal identity, and side-term analytic
suppliers still require reconciliation; the rank-one base case and lower gallery analysis also
remain active. The field stays `M`; unresolved counts remain 29/34. No local Lean compilation is
claimed, and Schanuel remains untouched.

### `siegelEisensteinContinuation`: rank-one assembly (2026-11-24)

`SgOneHd` and `SgOneOfParts` add 84 clean nonempty lines and raise this field's subtotal from
10,173 to 10,257. The unique coordinate of a rank-one index is used to instantiate the CM base
quadratic space and its embedded group. The assembly collects the embedded group's extension,
topology, compactness, parabolics, Iwasawa decomposition, rational points, sections, character,
and mirabolic data into the hypotheses required by the two-step descent theorem.

On the doubled space, `MirGen` supplies a wall. Twisting removes the auxiliary character, positive
scaling by two normalizes the spectral coordinate, and `Descend2` transports the resulting wall
through the embedded group back to the original rank-one Eisenstein series. All affine height and
cardinality identities used in that normalization are proved explicitly in the assembly.

Focused placeholder scans across both files are clean. The rank-one assembly is closed, but its
`BaseCM`, `JEx/JTop/JCpt/JPar/JIwa/JRat/JSec/JCh/JMir`, and two-step descent suppliers still require
reconciliation. The mirabolic analytic and lower gallery suppliers remain active as separate
frontiers. The field stays `M`; unresolved counts remain 29/34. No local Lean compilation is
claimed, and Schanuel remains untouched.

### `siegelEisensteinContinuation`: rank-one CM base and cover geometry (2026-11-24)

Eight implementations add 422 clean nonempty lines and raise this field's subtotal from 10,257 to
10,679. The cover group is realized as a closed subgroup of an idelic scalar times a general linear
group; its explicit embedding is continuous and the closed-subgroup model supplies local
compactness and second countability. Compactness of its maximal compact follows from a compact
product together with a compact scalar-coordinate preimage. The determinant logarithm supplies
the required character and height laws.

At finite places, every base prime has a prime above it and positive ramification makes integral-
Adele membership both preserved and reflected by extension. At infinite places, total reality
removes the conjugate-embedding ambiguity; equality on the dense ground field extends to the
completions. The CM logarithm is identified with twice the base-field idele logarithm through the
norm map, while a tensor-product linear retraction reflects rational scalar elements.

`BaseCM` assembles these finite, infinite, rational, and logarithmic facts, constructs the needed
Hecke character by quotienting an idelic character trivial on diagonal elements, and handles the
two sign choices. Focused placeholder scans across all eight files are clean. These CM base and
cover-topology components are closed, but `BFix/BDel` and the remaining `J*`/descent suppliers are
active; mirabolic analytic and lower gallery helpers remain separate frontiers. The field stays
`M`; unresolved counts remain 29/34. No local Lean compilation is claimed, and Schanuel remains
untouched.

### `siegelEisensteinContinuation`: rank-one embedded group and Iwasawa (2026-11-24)

Three implementations add 393 clean nonempty lines and raise this field's subtotal from 10,679 to
11,072. The embedded cover homomorphism is an idelic scalar times a conjugated base-change matrix;
an explicit two-by-two computation proves that its image preserves the Hermitian form. For a
one-element index, membership in the line stabilizer is equivalent to vanishing of the unique
lower-left entry, both for a matrix and its inverse. Injectivity of base change therefore reflects
the parabolic condition and yields exact formulas for the two block determinants.

The Iwasawa proof starts from the standard GL factorization, extracts the determinant of its
compact factor, and divides it out by a diagonal compact matrix. The normalized compact factor has
determinant one and lifts to the cover; integrality and unitary norm at every infinite place prove
that its image stays in the target maximal compact. The remaining factor lies in the reflected
line stabilizer by direct block calculation.

Focused placeholder scans across all three files are clean. `JEx`, `JPar`, and `JIwa` are closed;
the remaining height, rational-point, section, mirabolic, `BFix/BDel`, and descent suppliers remain
active. The separate mirabolic analytic and lower gallery frontiers also remain. The field stays
`M`; unresolved counts remain 29/34. No local Lean compilation is claimed, and Schanuel remains
untouched.

### `siegelEisensteinContinuation`: rank-one rational reflection and mirabolic heights (2026-11-24)

Two implementations add 465 clean nonempty lines and raise this field's subtotal from 11,072 to
11,537. Rational reflection is proved entrywise rather than assumed from base change: unitary
two-by-two identities show that the determinant times conjugation fixes every entry after a
diagonal normalization. Choosing one nonzero entry normalizes all entries into the base field,
reconstructs a base-field general linear element, and proves equality of the cover's rational image
with the target rational subgroup. A determinant-one correction supplies the companion coset
representative in the line stabilizer.

For the mirabolic data, the target height is pulled back along the continuous cover embedding and
combined with the cover determinant-log height by half-sum and half-difference. The cover kernel
identity proves that the scalar logarithm is the negative of the base determinant logarithm and
that the associated Hecke character squares to one. Together with the two block-determinant
formulas, these identities give the exact endpoint characters and heights and complete `JMir`.

Focused placeholder scans across both files are clean. `JRat` and `JMir` are closed; the section,
two-step descent, and `BFix/BDel` suppliers remain active. Mirabolic analytic and lower gallery
frontiers also remain separate. The field stays `M`; unresolved counts remain 29/34. No local Lean
compilation is claimed, and Schanuel remains untouched.

### `siegelEisensteinContinuation`: CM fixed space and idele normalization (2026-11-24)

Two implementations add 306 clean nonempty lines and raise this field's subtotal from 11,537 to
11,843. A normalized half-trace gives a continuous linear retraction from the CM Adele tensor
space to the base Adele ring. Its composite with the base inclusion is the identity, and the
opposite composite is the average of an element with its CM conjugate; hence the fixed subspace is
exactly the base-Adele image, closing `BFix`.

For `BDel`, an anti-invariant nonzero CM element is chosen whose square lies in the base field. At
finite places, unramified valuation identities and local uniformizers build an idele with half the
square's valuation. At real infinite places, square roots of the absolute value give local factors
whose squares agree up to sign. Combining them makes the residual CM factor a unit at every finite
place and norm one at every infinite place, with the inverse integrality proved separately.

Focused placeholder scans across both files are clean. `BFix`, `BDel`, and therefore the internal
`BaseCM` supplier chain are closed. The rank-one section and two-step descent remain active, as do
the separate mirabolic analytic and lower gallery frontiers. The field stays `M`; unresolved counts
remain 29/34. No local Lean compilation is claimed, and Schanuel remains untouched.

### `siegelEisensteinContinuation`: explicit rank-one section (2026-11-24)

The `TriangularLowerRightDiag` implementation adds 329 clean nonempty lines and raises this field's
subtotal from 11,843 to 12,172. Rank-one parabolic matrices are reduced to explicit two-by-two
upper-triangular matrices. The unitary and inverse relations determine four scalar combinations;
CM fixed-point reflection sends those combinations to the base Adele ring, where they form an
invertible triangular cover element. Direct matrix-entry calculations prove that its image is the
original parabolic element.

For compact inputs, finite-place integrality of the matrix and inverse and infinite-place unitary
relations show that the constructed base matrix lies in the conjugated standard maximal compact.
The scalar and four triangular entries depend continuously on the original parabolic element, so
the chosen lift is a continuous section and preserves compact points, completing `JSec`.

Focused placeholder scans are clean. `JSec` is closed; the rank-one two-step descent remains the
main direct gap in this branch. The separate mirabolic analytic and lower gallery frontiers remain
active. The field stays `M`; unresolved counts remain 29/34. No local Lean compilation is claimed,
and Schanuel remains untouched.

### `siegelEisensteinContinuation`: two-step wall descent (2026-11-24)

The `IsParComap` implementation adds 365 clean nonempty lines and raises this field's subtotal from
12,172 to 12,537. It first proves that the source and target parabolic coset spaces are bijective
when the rational subgroup maps onto the target. This gives exact reindexing identities for
convergence sums and Eisenstein series, while the continuous parabolic section identifies the two
section subspaces.

An analytic family on the source is extended to the target by an arbitrary Iwasawa factorization.
Equivariance removes the choice: compactness supplies convergent compact-factor subnets for
continuity, and compact-set induction supplies uniform local operator bounds. The identity theorem
extends compact equivariance from the convergence half-plane to the entire family. Convergence,
the meromorphic operator, holomorphy, strip boundedness, and both Eisenstein boundary identities
are then transported field by field to form the descended wall.

Focused placeholder scans are clean. `Descend2` is closed, so the direct `BaseCM/J*/Descend2`
rank-one supplier chain has been reconciled. The rank-one result still depends on the shared
`MirGen` analytic chain, which remains active together with lower gallery helpers. The field stays
`M`; unresolved counts remain 29/34. No local Lean compilation is claimed, and Schanuel remains
untouched.

### `siegelEisensteinContinuation`: Haar average and unfolding (2026-11-24)

Three implementations and their statement bridges add 278 clean nonempty lines and raise this
field's subtotal from 12,537 to 12,815. Haar averaging of a scalar test function times the compact
representation is proved to preserve the Eisenstein section space by translating the integral and
using the section law. A quantitative near-identity decomposition bounds the averaged operator by
half the norm of a positive scalar multiple of the identity; positivity of the Haar mass then
makes the averaged endomorphism injective and hence invertible in finite dimension.

For unfolding, the coset summands are promoted to continuous functions on the compact group and
dominated uniformly. Summability in that Banach space justifies interchanging the coset sum, Haar
integral, and evaluation. Haar translation and the Iwasawa section formula then identify the
result term by term with the Eisenstein series applied to the averaged vector.

Focused placeholder scans across all six files are clean. `AvgMem`, `AvgInv`, and `Unfold` are
closed. The diagonal/height/boundary terms, master and principal identities, side terms, Epstein
inputs, and test-function inputs of `MirGen` remain active; lower gallery helpers remain separate.
The field stays `M`; unresolved counts remain 29/34. No local Lean compilation is claimed, and
Schanuel remains untouched.

### `siegelEisensteinContinuation`: diagonal, height, and boundary analytic terms (2026-11-24)

Three implementations and their statement bridges add 496 clean nonempty lines and raise this
field's subtotal from 12,815 to 13,311. Explicit estimates show that the Gaussian factor
`exp(z^2)` dominates the polynomial growth of the diagonal term on every vertical strip. For the
height term, pointwise holomorphy is lifted to holomorphy in a compact-domain continuous-function
space by the Banach-valued Cauchy formula; applying the integration continuous linear map then
preserves holomorphy, continuity, and the Gaussian strip bound.

For the boundary family on the left half-plane, a local Cauchy derivative estimate on nested
closed balls supplies a uniform integrable derivative bound. The parameter-dependent integral may
therefore be differentiated under the integral sign. Multiplication by `exp(z^2) * (z - 1)` turns
the assumed quadratic strip growth into the `LeftGood` bounds, both before and after an additional
factor of `z`.

Focused placeholder scans across all six files are clean. `DGood`, `HGood`, and `BGood` are closed;
their master/principal assembly, side terms, Epstein inputs, and test-function inputs remain active.
Lower gallery helpers remain separate. The field stays `M`; unresolved counts remain 29/34. No
local Lean compilation is claimed, and Schanuel remains untouched.

### `siegelEisensteinContinuation`: master and principal identities (2026-11-24)

Two implementations and their statement bridges add 342 clean nonempty lines and raise this
field's subtotal from 13,311 to 13,653. `Master` uses a continuous projection onto the finite-
dimensional section subspace to combine the diagonal, averaged-height, and boundary terms into a
single wall. Continuous-linear transport preserves left-half-plane estimates, while the explicit
nonvanishing condition removes the potential zero introduced by the Gaussian-polynomial factor.

The principal assembly inserts the entire Epstein continuation and its Fourier functional
equation. On the right it matches Haar unfolding with the original Epstein series and Tate factor;
on the left it uses transpose-inverse data, the total-height exponential, and the dual test
function. Modulus powers and the shift by the rank are tracked explicitly. Evaluating the resulting
family at zero and at the rank produces the two constant endpoint operators, with nonzero scalar
normalizations proved from the zeta value at one.

Focused placeholder scans across all four files are clean. `Master` and the principal `Core`
assembly are closed conditionally on their listed inputs. The side-term, Epstein continuation/main
identity, zeta special-value, and general test-function suppliers remain active; lower gallery
helpers remain separate. The field stays `M`; unresolved counts remain 29/34. No local Lean
compilation is claimed, and Schanuel remains untouched.

### `siegelEisensteinContinuation`: side geometry and line terms (2026-11-24)

Three implementations and their statement bridges add 524 clean nonempty lines and raise this
field's subtotal from 13,653 to 14,177. Transpose-inverse is shown to exchange a coordinate
parabolic with its complement, preserve rational and compact data, invert the block determinant,
and negate the logarithmic height. This constructs the mirrored `SideOf` data and proves the exact
functional-equation determinant factor.

The rational parabolic quotient is then identified bijectively with base-field projective space.
Injectivity follows from the stabilizer criterion for a distinguished column; surjectivity is
proved by explicitly completing any nonzero vector to an invertible matrix and using rational
transitivity. Finally, block-determinant and matrix-vector formulas turn each projective line into
a one-dimensional Tate integral. Its scaling under ideles, rational scalars, and parabolic elements
gives the precise character, modulus-power, and height factors required by the side term.

Focused placeholder scans across all six files are clean. `SideOf`, `Lines`, and `Term` are closed;
side unfolding/convergence, Epstein continuation/main identity, zeta value, and general test
function remain active. Lower gallery helpers remain separate. The field stays `M`; unresolved
counts remain 29/34. No local Lean compilation is claimed, and Schanuel remains untouched.

### `siegelEisensteinContinuation`: side unfolding and convergence (2026-11-24)

Two implementations and their statement bridges add 242 clean nonempty lines and raise this
field's subtotal from 14,177 to 14,419. The unfolding proof first bounds every line zeta integral
by an integral of the absolute test function times the idele module. It then uses the quotient-to-
projective-space bijection, the exact scaling laws for line terms, and the Epstein uniform
dominating series on a compact family to promote the summands to continuous functions, exchange
their sum with Haar averaging, and identify the result with the Eisenstein series of the averaged
vector.

The convergence proof replaces the character by the trivial one and inserts the spherical test
function whose global zeta value is nonzero for real part greater than one. Every line-zeta norm is
thereby identified with the same positive zeta/modulus scalar times the exponential height. An
injection from rational parabolic cosets into projective indices and the Epstein dominating series
then prove summability of the height series on the quotient.

Focused placeholder scans across all four files are clean. `SideUnfold` and `SideConv` are closed;
the Epstein continuation/main identity, zeta special value, general test-function suppliers, and
lower gallery helpers remain active. The field stays `M`; unresolved counts remain 29/34. No local
Lean compilation is claimed, and Schanuel remains untouched.

### `siegelEisensteinContinuation`: zeta-control and spherical-test bridges (2026-11-24)

Three implementations and their statement bridges add 420 clean nonempty lines and raise this
field's subtotal from 14,419 to 14,839. The first bridge turns the compact-uniform majorants of
`EpConv` into `ZetaK`: dominated differentiation gives holomorphy of every line zeta integral on
the right half-plane, while dominated parameter integration gives joint continuity in the complex
variable and compact-group variable together with uniform strip bounds. Thus the misleadingly
named file supplies analytic control of the zeta integral rather than a new value identity.

The spherical-test bridge uses compact-group neighborhood geometry and the closed coordinate
stabilizer to refine a general test function. Block-determinant continuity controls its phase near
the identity; support factorization then gives the required parabolic covariance, local
nonvanishing, and factorization of all line zeta integrals. Its exact interface is
`StdGood -> BdetLaw -> TestFun -> TestK`.

Finally, the zeta-at-one bridge observes that projective space in rank one has a single point, so
the rank-one Epstein series is exactly the Tate zeta integral. Restricting the entire Epstein
continuation to the identity matrix yields `EpMain -> ZetaOne`, including vertical-strip bounds.

Focused placeholder scans across all six files are clean. These three implication bridges are
closed, but their `EpConv`, `EpMain`, `TestFun`, `StdGood`, and `BdetLaw` suppliers must still be
reconciled in the lower dependency graph. The field stays `M`; unresolved counts remain 29/34. No
local Lean compilation is claimed, and Schanuel remains untouched.

### `siegelEisensteinContinuation`: standard adelic and block-determinant suppliers (2026-11-24)

Two implementations and their statement bridges add 430 clean nonempty lines and raise this
field's subtotal from 14,839 to 15,269. The standard-adelic proof transports Euclidean norm
preservation through real and complex completion equivalences, identifies the abstract compact
subgroup with the classical adelic `maxCompact`, and proves compactness after finite-index
relabeling. An arbitrary coordinate stabilizer is relabeled to a standard upper-triangular
position, where adelic Borel-Iwasawa decomposition supplies the required factorization. Together
with injectivity, logarithmic additivity/continuity, and the product formula this closes `StdGood`.

For `BdetLaw`, block-triangular matrix multiplication gives multiplicativity and inversion of the
block determinant. The stabilizer is closed and the restricted determinant is continuous; a
rational matrix gives a rational determinant by injectivity of the structure map. Integrality of
the block and its inverse, plus unitary norm one at every archimedean place, place the determinant
in the compact kernel. The logarithm vanishes there because all powers remain in a compact set
while logarithmic additivity would otherwise grow without bound. The full-block case recovers the
ordinary determinant.

Focused placeholder scans across all four files are clean. `StdGood` and `BdetLaw` now have closed
unconditional suppliers. `EpConv`, `EpMain`, and `TestFun` and their lower analytic imports remain
active. The field stays `M`; unresolved counts remain 29/34. No local Lean compilation is claimed,
and Schanuel remains untouched.

### `siegelEisensteinContinuation`: global test-function assembly (2026-11-24)

The conditional implementation and its final wiring file add 187 clean nonempty lines and raise
this field's subtotal from 15,269 to 15,456. The construction tensors an archimedean Schwartz
function with a finite-adelic test function and uses the column laws to prove factorization along
idele lines. For a quadratic Hecke character, `chi * chi = 1` identifies the character of the
inverse local factor with the original character, producing the exact block-determinant covariance.
Finite support and an archimedean near-identity neighborhood give the parabolic support statement;
zeta splitting, archimedean nonvanishing, finite positivity, and a large-parameter finite limit
give the required nonzero global zeta values.

The final `TestFun` theorem explicitly wires nine suppliers into this assembly: `ColLaw`, `InMTop`,
`Supp`, `ArchFun`, `FinFun`, `ZSplit`, `ZInf`, `ZFinPos`, and `ZFinLim`, together with `StdGood`.
All fifteen imported local-proof files were inventoried; fourteen of them, totaling about 1,810
nonempty lines, remain to be read before this unconditional root is counted as audit-closed.

Focused placeholder scans across the two files are clean. The assembly layer is closed
conditionally and the final wiring is present, but the newly exposed local test-function supplier
chain remains active. `EpConv`, `EpMain`, and lower gallery helpers also remain active. The field
stays `M`; unresolved counts remain 29/34. No local Lean compilation is claimed, and Schanuel
remains untouched.

### `siegelEisensteinContinuation`: archimedean bump and sign suppliers (2026-11-24)

Three implementations add 323 clean nonempty lines and raise this field's subtotal from 15,456 to
15,779. Real and complex radial/angular bump functions are constructed explicitly. Their radial
factors vanish on a neighborhood of the origin, so quotient expressions involving a norm or
square root extend smoothly across the apparent singularity. Coordinate-square bounds put their
support in a fixed closed ball, while exact scaling formulas give the one-dimensional factors and
the desired angular concentration and positivity.

For a quadratic Hecke character, finite order forces every positive real component to be one, each
negative real component to be a sign encoded by a parity exponent, and every complex component to
be one. Multiplication over the infinite places therefore yields the explicit archimedean sign
character consumed by the test-function assembly.

Focused placeholder scans across all three files are clean. `RealBump`, `CplxBump`, and `SignChar`
are closed; the finite-adelic, support, and zeta suppliers in the same chain remain active, as do
`EpConv`, `EpMain`, and lower gallery helpers. The field stays `M`; unresolved counts remain 29/34.
No local Lean compilation is claimed, and Schanuel remains untouched.

### `siegelEisensteinContinuation`: archimedean product test function (2026-11-24)

One implementation adds 240 clean nonempty lines and raises this field's subtotal from 15,779 to
16,019. Products of the real-place bumps and the complex-place bump are pulled back through the
mixed-space equivalence. Compactness is proved by mapping the finite product of the individual
compact supports, and smooth compact support is then converted to an actual Schwartz map.

Placewise norm identities transfer unit-vector conditions to the real and complex coordinates.
They combine the local scaling laws into an infinite-adelic factorization, prove that nonvanishing
forces the required coordinate concentration at every place, and turn parity-adjusted real factors
plus complex positivity into positivity near the identity. This closes the `ArchFun` supplier from
`RealBump`, `CplxBump`, and `SignChar`.

The focused placeholder scan is clean. `ArchFun` is closed; finite-adelic support and zeta suppliers,
`EpConv`, `EpMain`, and lower gallery helpers remain active. The field stays `M`; unresolved counts
remain 29/34. No local Lean compilation is claimed, and Schanuel remains untouched.

### `siegelEisensteinContinuation`: finite-adelic congruence topology (2026-11-24)

Three implementations add 292 clean nonempty lines and raise this field's subtotal from 16,019 to
16,311. Continuity of the finite-idelic restriction of a Hecke character gives a finite-level open
kernel. A product of prime-ideal absolute norms is chosen so that every integral unit congruent to
one modulo this integer lies in that kernel, closing `CondM`.

A nonarchimedean valuation lemma then shows that an approximate multiplicative relation modulo the
chosen integer forces the relevant local coordinate to be a unit at every place where the integer
has positive valuation. Piecewise local inverses assemble as a restricted-product integral unit,
with the remaining error divisible by the integer; this closes `LiftUnit`. Finally, each lattice
`M * O_hat` is both open and closed, and their intersection over nonzero natural `M` is zero: at a
fixed nonzero coordinate, powers of the absolute norm of its prime ideal eventually have valuation
strictly below that coordinate, contradicting divisibility. This closes `InMTop`.

Focused placeholder scans across all three files are clean. `CondM`, `LiftUnit`, and `InMTop` are
closed; the remaining finite support and zeta suppliers, `EpConv`, `EpMain`, and lower gallery
helpers remain active. The field stays `M`; unresolved counts remain 29/34. No local Lean
compilation is claimed, and Schanuel remains untouched.

### `siegelEisensteinContinuation`: finite Schwartz-Bruhat test function (2026-11-24)

One implementation adds 280 clean nonempty lines and raises this field's subtotal from 16,311 to
16,591. The finite Hecke character is extended by zero from congruence neighborhoods of integral
units. Independence of the chosen unit follows from the character-kernel modulus; local constancy
comes from translation by the open lattice, and compact support comes from containment in the
compact integral finite adeles.

A valuation-based unit-lifting argument proves multiplicativity on integral inputs, including the
zero cases. The coordinate function `gFun` combines this character with integrality in every
coordinate and divisibility away from one distinguished coordinate. It is finite
Schwartz-Bruhat, normalized at the standard basis vector, has norm at most one, is nonnegative for
the trivial character, and obeys the exact scalar factorization and primitive-vector support laws.
With the already closed `CondM`, `LiftUnit`, and `InMTop`, this closes `FinFun` without a dependency
cycle.

The focused placeholder scan is clean. `FinFun` is closed; the remaining support and zeta suppliers,
`EpConv`, `EpMain`, and lower gallery helpers remain active. The field stays `M`; unresolved counts
remain 29/34. No local Lean compilation is claimed, and Schanuel remains untouched.

### `siegelEisensteinContinuation`: zeta splitting and positivity (2026-11-24)

Three implementations add 257 clean nonempty lines and raise this field's subtotal from 16,591 to
16,848. The tensor-product zeta integrand separates exactly under the idele equivalence with the
product of infinite and finite ideles. Measure preservation and product integration then identify
the global zeta integral with the product of its infinite and finite factors, closing `ZSplit`.

At infinity, a Schwartz decay bound dominates the norm by the standard integrable infinite-zeta
majorant for real part greater than one. The phase relation converts the integral to a nonnegative
real integral, and continuity plus nonvanishing at the identity gives an open support set of
positive Haar measure; hence the integral is nonzero, closing `ZInf`. At finite places, local
constancy and compact support give an integrable finite-zeta majorant. For the trivial character the
integrand is nonnegative, and its constant nonzero value on an open identity neighborhood again
forces a strictly positive integral, closing `ZFinPos`.

Focused placeholder scans across all three files are clean. `ZSplit`, `ZInf`, and `ZFinPos` are
closed; `ZFinLim`, coordinate/support suppliers, `EpConv`, `EpMain`, and lower gallery helpers remain
active. The field stays `M`; unresolved counts remain 29/34. No local Lean compilation is claimed,
and Schanuel remains untouched.

### `siegelEisensteinContinuation`: finite zeta limit and support completion (2026-11-24)

Three implementations add 418 clean nonempty lines and raise this field's subtotal from 16,848 to
17,266. For the finite zeta limit, integral support bounds the finite module by one, with strict
inequality away from the integral-unit group. The normalized integrand therefore converges
pointwise to that group's indicator. A fixed finite-zeta majorant gives dominated convergence, and
the normalized Haar volume of the integral units makes the limiting integral one, closing
`ZFinLim`.

The column laws identify the distinguished inverse-matrix column. Unitarity of the standard compact
gives a unit vector at every infinite place, while integrality of the matrix and its inverse gives
a primitive finite vector. On a coordinate stabilizer the column scales by the inverse block
determinant, whose infinite component has norm one and whose finite component is an integral unit.
This closes `ColLaw`.

Finally, `Supp` is proved by a compactness argument with a decreasing sequence of closed sets. If
arbitrarily fine finite divisibility and archimedean concentration could remain outside the desired
parabolic neighborhood, a common compact-limit point would have every non-distinguished column
coordinate equal to zero. The inverse-column criterion would put that point in the stabilizer,
contradicting its exclusion from the neighborhood.

Focused placeholder scans across all three files are clean. All fourteen local supplier files
exposed by the global test-function wiring, exactly 1,810 nonempty lines, have now been read and
reconciled. Together with the previously audited assembly and `StdGood`, this audit-closes the
unconditional `TestFun` chain. `EpConv`, `EpMain`, and lower gallery helpers remain active. The field
stays `M`; unresolved counts remain 29/34. No local Lean compilation is claimed, and Schanuel
remains untouched.

### `siegelEisensteinContinuation`: Epstein absolute convergence (2026-11-24)

The main implementation and its two essential lower suppliers add 766 clean nonempty lines and
raise this field's subtotal from 17,266 to 18,032. A clopen finite-adelic lattice indicator times an
archimedean inverse-polynomial weight gives a continuous adelic weight. Uniformly over a compact
matrix family, every Schwartz-Bruhat function is bounded by a constant times a product of these
coordinate weights; the proof first handles tensor generators and then passes through the span.

The arithmetic theta estimate combines a uniform bound on the finite module with a geometric
packing theorem in the Minkowski space of the number field. The packing theorem is itself proved,
not postulated: separated points carry disjoint Haar balls, ball volumes scale by the real
dimension, and an integrable radial weight bounds the sum over all balls. This yields summability
of the one-coordinate rational-point weight with explicit dependence on the idele module.

For projective vectors, one nonzero coordinate is normalized to one. Injectivity of this
normalization reduces finite projective sums to products of the one-coordinate theta sum. Two
endpoint powers of the idele module dominate every exponent in a compact strip, giving an
integrable line-zeta majorant; a second pair of endpoint exponents absorbs the dimension loss in
the projective sum. These are exactly the two clauses of `EpConv`.

Focused placeholder/axiom scans across all three files are clean. The 583-line `EpConv` proof, the
58-line adelic-weight supplier, and the 125-line Haar packing proof are directly audited, so
`EpConv` is audit-closed. `EpMain` and lower gallery helpers remain active. The field stays `M`;
unresolved counts remain 29/34. No local Lean compilation is claimed, and Schanuel remains
untouched.

### `siegelEisensteinContinuation`: Epstein main continuation layer (2026-11-24)

The main implementation adds 447 clean nonempty lines and raises this field's subtotal from 18,032
to 18,479. The theta function and its Fourier transform are organized as a weak functional-
equation pair. Subtracting their constant terms gives rapid decay at infinity; Mellin splitting
then supplies a meromorphic function with possible poles only at zero and the rank. Multiplication
by `z * (z - rank)` and explicit constant-term corrections produces an entire family.

Uniform theta decay on compact matrix families, together with compact bounds for the determinant
module and both constant terms, yields the required vertical-strip polynomial bound. Fourier
transform under linear change, transpose-inverse involutivity, and double Fourier inversion identify
the transformed weak pair with the symmetric original pair, proving the exact functional equation
under `z <-> rank - z`. At the trivial character the volume normalization computes both endpoint
values explicitly.

The focused placeholder scan of the main file is clean, and it establishes `EpConv -> EpMain`
conditionally on its imported analytic suppliers. Thirteen previously unregistered local supplier
files, totaling 1,439 nonempty lines, were exposed and remain to be read before `EpMain` is marked
audit-closed. Lower gallery helpers also remain active. The field stays `M`; unresolved counts
remain 29/34. No local Lean compilation is claimed, and Schanuel remains untouched.

### `siegelEisensteinContinuation`: Epstein functional-equation glue (2026-11-24)

Six lower implementations add 188 clean nonempty lines and raise this field's subtotal from 18,479
to 18,667. A quadratic Hecke character has zero archimedean exponent because inversion negates the
exponent while the character equals its inverse. The Mellin entire part of a weak functional-
equation pair is bounded explicitly by two rational terms, one from each side of one, after the
small-argument integral is transformed by the functional equation.

Negation and scalar multiplication commute with the adelic theta sum and theta integral. A scalar
identification of two weak functional-equation pairs therefore passes to their Mellin entire parts.
For the trivial character, `volChar` is identified with the finite, nonzero Haar measure of the
norm-one fundamental domain, giving the positive normalization used at the continuation endpoints.

Focused placeholder scans across all six files are clean. These algebraic, Mellin-bound, and volume
normalization suppliers are closed. Seven local `EpMain` suppliers totaling 1,251 nonempty lines
remain active, along with lower gallery helpers. The field stays `M`; unresolved counts remain
29/34. No local Lean compilation is claimed, and Schanuel remains untouched.

### `siegelEisensteinContinuation`: parameter-continuous Mellin tails (2026-11-24)

One implementation adds 227 clean nonempty lines and raises this field's subtotal from 18,667 to
18,894. Continuity of an integral over the unbounded interval `(1, infinity)` is proved by splitting
at a large radius. On the compact initial segment, joint pointwise continuity becomes uniform in a
parameter neighborhood; on the tail, a locally uniform cubic-decay majorant makes the integral
arbitrarily small. This avoids applying a compact-domain theorem to an unbounded integral.

The Mellin entire part of a weak functional-equation pair is then rewritten as the sum of two such
tails: the direct theta remainder and the Fourier-side remainder with parameter `rank - s`.
Continuous theta families, continuous constant terms, and compact-local rapid-decay bounds therefore
give joint continuity in the complex Mellin variable and the external matrix parameter.

The focused placeholder scan is clean. The parameter-integral continuity supplier is closed. Six
local `EpMain` suppliers totaling 1,024 nonempty lines remain active, along with lower gallery
helpers. The field stays `M`; unresolved counts remain 29/34. No local Lean compilation is claimed,
and Schanuel remains untouched.

### `siegelEisensteinContinuation`: linear change and theta-integral transport (2026-11-24)

Five implementations add 453 clean nonempty lines and raise this field's subtotal from 18,894 to
19,347. Linear changes preserve the Schwartz-Bruhat space by transporting the archimedean Schwartz
map through a continuous linear equivalence and the finite locally constant compact support through
a homeomorphism. Reindexing reduces the measure-change calculation to `Fin n`; the resulting
Jacobian is exactly the inverse adelic module of the determinant. This yields the Fourier transform
formula under transpose-inverse linear change.

The theta integrand is invariant under rational diagonal norm-one elements, and inversion on the
norm-one group transports a fundamental domain to another fundamental domain. Poisson summation
then proves the theta-integral equation under `t <-> 1/t`. Joint continuity of translated theta
integrals follows from compact-uniform summability of the lattice sum. Subtracting the constant term
inside the fundamental-domain integral lets a compact-uniform theta-minus-zero decay estimate pass
through integration, giving rapid decay of the averaged theta remainder.

Focused placeholder scans across all five files are clean. Their direct transport and integration
arguments are audited, but they expose four transitive local suppliers totaling 601 nonempty lines:
the scalar theta identity, lattice-sum majorant, generic compact parameter integral, and theta rapid
decay. The 571-line general Schwartz majorant also remains among the original `EpMain` suppliers.
Thus `EpMain` is not yet audit-closed. The field stays `M`; unresolved counts remain 29/34. No local
Lean compilation is claimed, and Schanuel remains untouched.

### `siegelEisensteinContinuation`: scalar theta and compact parameter integration (2026-11-24)

Two implementations add 110 clean nonempty lines and raise this field's subtotal from 19,347 to
19,457. The scalar theta transformation follows by applying the already audited linear-change
Fourier formula to a scalar matrix, computing its determinant and transpose-inverse, and invoking
adelic Poisson summation. For a jointly continuous integrand over a set with compact closure and
finite measure, uniform continuity on the compact parameter fiber bounds the integral difference by
a constant times the measure, proving continuity of the parameter integral.

The second file also proves continuity of the rank-two theta sum from a compact-uniform summable
lattice majorant and applies the generic integral theorem to the norm-one fundamental domain. Its
249-line `SchwartzBruhatUniformSummableMajorant` supplier is newly exposed and remains active.

Focused placeholder scans across both files are clean. The scalar theta identity and generic compact
parameter-integral theorem are closed; the new 249-line rank-two majorant, the 203-line general
lattice majorant, 288-line theta decay, and 571-line general Schwartz majorant remain active. The
field stays `M`; unresolved counts remain 29/34. No local Lean compilation is claimed, and Schanuel
remains untouched.

### `siegelEisensteinContinuation`: compact-uniform lattice majorant (2026-11-24)

One implementation adds 203 clean nonempty lines and raises this field's subtotal from 19,457 to
19,660. Compactness of the matrix family and of the finite-adelic coset support produces one
fractional ideal containing every possible rational coordinate. Bounds for inverse matrices on the
compact family transfer archimedean Schwartz decay to a product of inverse-polynomial Minkowski
lattice weights. The coordinate product is summable, so each tensor-coset generator has a single
summable majorant uniform over the compact family.

Span induction then extends the result to every Schwartz-Bruhat function, with explicit closure
under zero, addition, and scalar multiplication. This supplies the arbitrary-rank uniform lattice
majorant used for continuity of theta sums.

The focused placeholder scan is clean. The direct 203-line construction is audited, but its
coordinate-product summability lemma and the 249-line rank-two base majorant remain to be audited.
The 288-line theta decay and 571-line general Schwartz majorant also remain active, so `EpMain` is
not yet audit-closed. The field stays `M`; unresolved counts remain 29/34. No local Lean compilation
is claimed, and Schanuel remains untouched.

### `siegelEisensteinContinuation`: coordinate products and rank-two uniform majorant (2026-11-24)

Two implementations add 278 clean nonempty lines and raise this field's subtotal from 19,660 to
19,938. The 29-line coordinate lemma bounds every finite partial sum of a nonnegative product over
a finite coordinate type by the product of the one-coordinate total sums, yielding summability.

The 249-line rank-two construction first extracts one fractional ideal from the compact family of
finite-adelic inverse-matrix entries and coset translations. A compact archimedean inverse-matrix
bound then transfers a Schwartz seminorm estimate to two summable Minkowski lattice weights. The
tensor-coset estimate handles support and decay separately, and span induction extends the uniform
majorant through zero, addition, and scalar multiplication to every rank-two Schwartz-Bruhat
function.

Focused placeholder scans across both files are clean. The proof exposes the 22-line
`Theta2Integral` interface and the 205-line `AdelePoissonUniform` implementation as transitive
suppliers still requiring direct audit. The 288-line theta decay and 571-line general Schwartz
majorant also remain active, so `EpMain` is not yet audit-closed. The field stays `M`; unresolved
counts remain 29/34. No local Lean compilation is claimed, and Schanuel remains untouched.

### `siegelEisensteinContinuation`: theta interface and uniform adelic summability (2026-11-24)

Two files add 227 clean nonempty lines and raise this field's subtotal from 19,938 to 20,165. The
22-line interface defines the rank-two theta sum, scalar idele matrix, norm-one averaged theta
integral, its extension by zero, and the zero-vector constant term. It contains no analytic proof.

The 205-line implementation clears finite-adelic denominators uniformly on compact sets, transfers
inverse-power summability from an ideal lattice to the number field, and constructs a compact-uniform
majorant for each archimedean-Schwartz/finite-coset tensor. Span induction handles an arbitrary
Schwartz-Bruhat function. The resulting majorant proves uniform convergence of both the original
theta series and the Fourier-transformed inverse-scaled series on compact idele sets.

Focused placeholder scans across both files are clean. The implementation imports the 281-line
base `AdelePoisson` file, whose directly used lattice, Schwartz-Bruhat, and Fourier infrastructure
still requires dependency-level audit. The 288-line theta decay and 571-line general Schwartz
majorant remain active, so `EpMain` is not yet audit-closed. The field stays `M`; unresolved counts
remain 29/34. No local Lean compilation is claimed, and Schanuel remains untouched.

### `siegelEisensteinContinuation`: theta-minus-zero rapid decay (2026-11-24)

Four implementations add 752 clean nonempty lines and raise this field's subtotal from 20,165 to
20,917. The 34-line product lemma proves summability of a nonnegative finite-coordinate product.
The 108-line helper clears compact finite-adelic denominators into one fractional ideal, derives a
positive algebraic-norm lower bound for its nonzero elements, and proves the module-section norm
comparison used to recover powers of the scaling parameter.

The 322-line one-dimensional Tate layer computes the module section at finite and infinite places,
constructs compact-uniform Schwartz majorants with arbitrary inverse powers of the scale, removes
the zero theta term, integrates the estimate over the compact norm-one fundamental domain, and
proves continuity by dominated convergence. The 288-line higher-rank layer repeats the mechanism
for matrix action: compact inverse matrices control every coordinate, finite support confines all
rational vectors to one ideal, a nonzero coordinate supplies the algebraic-norm lower bound, and a
coordinate-product majorant yields arbitrary-order decay. Span induction and tsum estimates then
give the stated `thetaC - F 0` bound.

Focused placeholder scans across all four files are clean. The 209-line `TateTheta` implementation
is newly exposed and remains active; it in turn imports the active 281-line base `AdelePoisson`
layer. The 571-line general Schwartz majorant also remains active, so `EpMain` is not yet
audit-closed. The field stays `M`; unresolved counts remain 29/34. No local Lean compilation is
claimed, and Schanuel remains untouched.

### `siegelEisensteinContinuation`: positive Schwartz majorant and Epstein unfolding (2026-11-24)

Two implementations add 715 clean nonempty lines and raise this field's subtotal from 20,917 to
21,632. The 144-line supplier constructs a nonnegative Schwartz majorant by summing dilated compact
bumps with coefficients chosen as infima of all Schwartz seminorm bounds. Geometric estimates make
every derivative-weighted series summable, while a nearby dyadic scale proves pointwise domination.

The 571-line unfolding file extends this majorant to arbitrary adelic product spaces, restricts a
Schwartz-Bruhat function to every nonzero rational line, and proves the bijection between nonzero
vectors and scalar/projective-line pairs. For large scale it uses arbitrary-order theta-minus-zero
decay; for small scale it uses the scalar theta Fourier equation. Both bounds are absorbed by the
integrable function `exp (-delta * |log t|)`. This supplies a uniform bound for finite line sums,
proves summability of their norm integrals, justifies exchanging the projective-line sum with the
idele integral, and identifies the Epstein series with the shifted Mellin transform. The empty-rank
case is handled separately.

Focused placeholder scans across both files are clean, and the direct 571-line general-majorant
supplier is now audit-closed. Its lower 209-line `TateTheta` and 281-line `AdelePoisson` dependencies
remain active, so `EpMain` is not yet transitively audit-closed. The field stays `M`; unresolved
counts remain 29/34. No local Lean compilation is claimed, and Schanuel remains untouched.

### `siegelEisensteinContinuation`: Tate theta and adelic Poisson (2026-11-24)

Two implementations add 490 clean nonempty lines and raise this field's subtotal from 21,632 to
22,122. The 209-line Tate-theta layer proves diagonal invariance, continuity from compact-uniform
summability, invariance of fundamental-domain integrals under inversion and translation, the
vanishing/volume alternatives for character integrals, and the theta-integral functional equation.

The 281-line adelic-Poisson layer characterizes rational membership in fractional ideals by all
finite valuations, moves finite-adelic cosets to ideal-lattice cosets, and identifies the Fourier
side with the trace-dual ideal. Ideal-lattice Poisson summation proves the formula for tensor-coset
generators; span induction extends it to all Schwartz-Bruhat functions, and idele scaling gives the
general theta transformation with its inverse module factor.

Focused placeholder scans across both files are clean. The 63-line `TraceLatticePoisson` core is
newly exposed and remains active, together with its Euclidean/lattice Poisson suppliers. The
162-line `SchwartzBruhat` and 254-line `ClassGroup` infrastructure imports also remain to be
reconciled at dependency level. `EpMain` is not yet transitively audit-closed. The field stays `M`;
unresolved counts remain 29/34. No local Lean compilation is claimed, and Schanuel remains untouched.

### `siegelEisensteinContinuation`: trace-lattice and abstract lattice Poisson (2026-11-24)

Three implementations add 397 clean nonempty lines and raise this field's subtotal from 22,122 to
22,519. The 55-line transport file identifies the Euclidean image of a fractional-ideal lattice,
computes its covolume using the self-dual measure, and proves that its inner-product dual is the
Euclidean image of the trace-dual ideal. The 63-line bridge then gives explicit equivalences on both
the primal and dual lattice sums and matches the mixed Fourier kernel term by term.

The 279-line abstract proof constructs the dual basis and identifies the dual lattice with an
integer-coordinate lattice. It periodizes a Schwartz function, descends it through the quotient map
to a finite torus, computes each torus Fourier coefficient by integrating over a lattice fundamental
domain, proves absolute summability of the coefficients, and invokes Fourier-series reconstruction.
The resulting identity has the inverse covolume factor and is then rewritten as the shifted lattice
Poisson summation formula used by the number-field bridge.

Focused placeholder scans across all three files are clean. The 69-line `TraceDualLattice` and
91-line `LatticePoissonBasic` suppliers remain active, as do the previously noted 162-line
`SchwartzBruhat` and 254-line `ClassGroup` infrastructure boundaries. `EpMain` is not yet
transitively audit-closed. The field stays `M`; unresolved counts remain 29/34. No local Lean
compilation is claimed, and Schanuel remains untouched.

### `siegelEisensteinContinuation`: trace-dual and lattice summability bases (2026-11-24)

Two implementations add 160 clean nonempty lines and raise this field's subtotal from 22,519 to
22,679. The trace-dual file identifies the dual fractional ideal using a trace-dual basis, proves
its Minkowski lattice is exactly the bilinear-form dual submodule, and computes the ideal-lattice
covolume under the self-dual measure. The lattice-basic file proves inner-product nondegeneracy and
the dual-lattice instances, derives inverse-polynomial pointwise bounds from Schwartz seminorms,
and uses lattice inverse-power summability to obtain compact-uniform translated majorants and
continuity of periodized lattice sums.

Focused placeholder scans across both files are clean. The 137-line `TraceFourier` supplier is
newly exposed and remains active, together with the 162-line `SchwartzBruhat` and 254-line
`ClassGroup` infrastructure boundaries. `EpMain` is not yet transitively audit-closed. The field
stays `M`; unresolved counts remain 29/34. No local Lean compilation is claimed, and Schanuel
remains untouched.

### `siegelEisensteinContinuation`: trace Fourier and Minkowski lattice closure (2026-11-24)

Three implementations add 319 clean nonempty lines and raise this field's subtotal from 22,679 to
22,998. The 83-line pairing file reconstructs the algebraic trace by grouping complex embeddings
over infinite places, defines the multiplicative trace form, and proves nondegeneracy from sums of
real squares and complex norm squares. The 137-line Fourier file scales each complex coordinate by
`sqrt 2`, proving that the resulting determinant exactly converts `2^r2 * volume` into Euclidean
volume. A conjugated companion map turns the trace form into the Euclidean inner product, reducing
mixed Fourier transform and inversion to the standard Euclidean theorems.

The 99-line lattice base identifies infinite adeles with mixed Minkowski space, constructs the
integer fundamental set from a lattice basis, proves compactness of its closure, and obtains a
unique integer translate using lattice floor and fractional-part identities. It imports only
Mathlib, so the trace/lattice Poisson branch is now transitively closed at this boundary.

Focused placeholder scans across all three files are clean. The 162-line `SchwartzBruhat` and
254-line `ClassGroup` infrastructure imports remain active, so `EpMain` is not yet transitively
audit-closed. The field stays `M`; unresolved counts remain 29/34. No local Lean compilation is
claimed, and Schanuel remains untouched.

### `siegelEisensteinContinuation`: adelic Schwartz-Bruhat Fourier layer (2026-11-24)

One implementation adds 162 clean nonempty lines and raises this field's subtotal from 22,998 to
23,160. It defines the adelic Schwartz-Bruhat space as the span of archimedean Schwartz and finite
locally constant compactly supported tensors, proves their integrability, and factors the adelic
Fourier transform into the mixed-space and finite-adele transforms. Closure under Fourier and the
two component inversion formulas give adelic Fourier squared as reflection. A measurable idele
scaling substitution then yields the inverse-module Jacobian formula.

The focused placeholder scan is clean. The 342-line finite Schwartz-Bruhat/Fourier supplier and
146-line adele-scaling supplier are newly exposed and remain active, along with the 254-line
`ClassGroup` boundary. `EpMain` is not transitively audit-closed. The field stays `M`; unresolved
counts remain 29/34. No local Lean compilation is claimed, and Schanuel remains untouched.

### `siegelEisensteinContinuation`: adele-measure scaling (2026-11-24)

One implementation adds 146 clean nonempty lines and raises this field's subtotal from 23,160 to
23,306. It computes the determinant of multiplication on mixed Minkowski space and identifies its
absolute value with the archimedean module. This gives the infinite-adele Haar scaling law. The
finite-place finproduct scaling law is combined with it under the product measure, and the two
factors are rewritten as the global idele module, yielding both the pushforward Jacobian and image
measure formulas used by Fourier change of variables.

The focused placeholder scan is clean. Its 109-line `AdeleMeasure`, 343-line
`FiniteAdeleScaling`, and 204-line `IdeleNorms` suppliers remain active. The 342-line finite
Schwartz-Bruhat/Fourier layer and 254-line `ClassGroup` boundary also remain active, so `EpMain` is
not transitively audit-closed. The field stays `M`; unresolved counts remain 29/34. No local Lean
compilation is claimed, and Schanuel remains untouched.

### `siegelEisensteinContinuation`: finite Schwartz-Bruhat Fourier transform (2026-11-24)

One implementation adds 342 clean nonempty lines and raises this field's subtotal from 23,306 to
23,648. Fractional-ideal finite-adele subgroups are proved open and compact and shown to form a
neighborhood basis at zero. Compact support plus local constancy gives one uniform period ideal,
so every finite Schwartz-Bruhat function is a finite linear combination of coset indicators.

The Fourier transform of a coset indicator is computed by translating to the ideal subgroup. Its
integral vanishes off the trace-dual ideal by a nontrivial character translation and equals the
subgroup volume on the dual ideal. These generator formulas prove Fourier stability by span
induction; dualizing twice and multiplying the two ideal volumes yields reflection under the second
finite Fourier transform.

The focused placeholder scan is clean. The 170-line `SchwartzBruhatDual` supplier is newly exposed
and remains active. The 109-line measure, 343-line finite-scaling, 204-line idele-norm, and 254-line
class-group boundaries also remain active, so `EpMain` is not transitively audit-closed. The field
stays `M`; unresolved counts remain 29/34. No local Lean compilation is claimed, and Schanuel
remains untouched.

### `siegelEisensteinContinuation`: finite character annihilator and dual volume (2026-11-24)

One implementation adds 170 clean nonempty lines and raises this field's subtotal from 23,648 to
23,818. It gives an exact valuation description of the local inverse different, constructs the
finite adelic character from the global character, and proves that the annihilator of an
ideal-finite-adele subgroup is precisely the subgroup for the trace-dual ideal. The converse uses a
uniformizer test at each place. It also proves trace duality is involutive and computes ideal-subgroup
volumes, whose product for a dual pair is one by the different-ideal norm/discriminant formula.

The focused placeholder scan is clean. The 132-line `AdeleIdealMeasure` and 334-line
`AdelicCharDual` suppliers are newly exposed and remain active. The finite-scaling, idele-norm, and
254-line class-group boundaries also remain active, so `EpMain` is not transitively audit-closed.
The field stays `M`; unresolved counts remain 29/34. No local Lean compilation is claimed, and
Schanuel remains untouched.

### `siegelEisensteinContinuation`: idele class-group infrastructure (2026-11-24)

Two implementations add 467 clean nonempty lines and raise this field's subtotal from 23,818 to
24,285. The 213-line base splits ideles into infinite and finite units, defines continuous single
place embeddings and projections, and constructs the open subgroup integral at every finite place.
The 254-line class-group file assigns to an idele the finite product of prime ideals raised to its
local orders, proves this map is surjective with the standard open subgroup as kernel, identifies
diagonal ideles with principal ideals, and derives the explicit quotient equivalences from the idele
group and idele class group to the ideal class group.

Focused placeholder scans across both files are clean, and the class-group boundary closes down to
Mathlib. The 132-line ideal-measure, 334-line adelic-character-duality, 343-line finite-scaling,
204-line idele-norm, and related measure suppliers remain active, so `EpMain` is not transitively
audit-closed. The field stays `M`; unresolved counts remain 29/34. No local Lean compilation is
claimed, and Schanuel remains untouched.

### `siegelEisensteinContinuation`: fractional-ideal finite-adele volume (2026-11-24)

One implementation adds 132 clean nonempty lines and raises this field's subtotal from 24,285 to
24,417. Local uniformizers realize every fractional-ideal valuation exponent as a finite idele.
The associated ideal finite-adele subgroup is proved to be exactly the idele scaling of the integral
finite adeles. The local norm finproduct is then identified with the inverse absolute norm of the
fractional ideal, giving the exact subgroup-volume formula including the discriminant square-root
normalization.

The focused placeholder scan is clean. Its Adele-measure and finite-scaling suppliers remain
active, as do the 334-line adelic-character-duality and 204-line idele-norm layers. `EpMain` is not
transitively audit-closed. The field stays `M`; unresolved counts remain 29/34. No local Lean
compilation is claimed, and Schanuel remains untouched.

### `siegelEisensteinContinuation`: adelic character duality (2026-11-24)

One implementation adds 334 clean nonempty lines and raises this field's subtotal from 24,417 to
24,751. Continuous additive characters on mixed Minkowski space are classified by restricting to
each real line of an integral lattice basis; triviality on integers quantizes the frequencies, and
the trace-dual basis reconstructs a unique number-field parameter. A finite-adele neighborhood is
uniformly cleared by a nonzero integer, while the circle's no-small-subgroups lemma forces the
resulting character to vanish on the integral finite adeles. Combining the infinite and finite
parts proves that every continuous adelic character trivial on the diagonal number field is
uniquely `x |-> psi(xi*x)`, and hence classifies characters of the additive Adele quotient.

The focused placeholder scan is clean. Newly exposed active suppliers are 292-line
`AdelicCharLocal`, 88-line `ArchChars`, 123-line `NoSmallSubgroups`, 149-line `IdeleBasis`, and
42-line `Adele.Compact`, with their lower dependencies. Adele measure, finite scaling, and idele
norms also remain active, so `EpMain` is not transitively audit-closed. The field stays `M`;
unresolved counts remain 29/34. No local Lean compilation is claimed, and Schanuel remains untouched.

### `siegelEisensteinContinuation`: archimedean character classification and no small subgroups (2026-11-24)

Two implementations add 211 clean nonempty lines and raise this field's subtotal from 24,751 to
24,962. The archimedean file lifts a continuous real-line character through the universal covering
of the circle, proves its lift is additive and therefore real-linear, and obtains the unique
exponential parameter. Splitting a complex-unit-valued character into norm and circle parts gives
the analogous unique complex exponential parameter.

The no-small-subgroups file proves quantitatively that repeated squaring forces any nonidentity
element out of a fixed half-radius neighborhood of one. This yields the no-small-subgroups property
for the circle and complex units. A continuous homomorphism from a profinite group therefore has an
open kernel and finite range.

Focused placeholder scans across both files are clean; both import only Mathlib and are closed.
The 292-line local adelic character, 149-line idele-basis, 42-line compactness, measure,
finite-scaling, and idele-norm suppliers remain active, so `EpMain` is not transitively audit-closed.
The field stays `M`; unresolved counts remain 29/34. No local Lean compilation is claimed, and
Schanuel remains untouched.

### `siegelEisensteinContinuation`: local adelic characters and global product decomposition (2026-11-24)

One implementation adds 292 clean nonempty lines and raises this field's subtotal from 24,962 to
25,254. It constructs continuous additive embeddings of every finite and infinite completion into
the adeles and restricts the global character to them. The infinite restrictions are computed
explicitly at real and complex places. Weak approximation supplies a number-field representative
for a local element with integral behavior elsewhere, which proves that the annihilator of the
local integers is exactly the local inverse different. Finally, only finitely many local character
values are nontrivial, and the global character is decomposed into the product over infinite places
and the finite-place finproduct.

The focused placeholder scan is clean. The 301-line global `AdelicChar` implementation is newly
exposed and remains active. Idele-basis, compactness, measure, finite-scaling, and idele-norm
suppliers also remain active, so `EpMain` is not transitively audit-closed. The field stays `M`;
unresolved counts remain 29/34. No local Lean compilation is claimed, and Schanuel remains untouched.

### `siegelEisensteinContinuation`: global adelic character and approximation closure (2026-11-24)

Four implementations add 511 clean nonempty lines and raise this field's subtotal from 25,254 to
25,765. The 301-line global layer builds the inverse-different adelic neighborhood and defines the
global character by choosing a rational correction to the finite component; trace integrality proves
choice independence. It proves additivity, continuity, triviality on the diagonal number field, and
nontriviality using an explicit element of trace `1/2`.

The 78-line approximation layer converts density in each completion plus a finite-place valuation
approximation theorem into one rational element that approximates all exceptional finite components
and is integral elsewhere. The 69-line valuation theorem proves that approximation from a common
denominator and the Dedekind-domain ideal Chinese remainder theorem. The 63-line trace supplier
counts complex embeddings by infinite-place fibers to identify the infinite trace with the algebraic
trace.

Focused placeholder scans across all four files are clean; the approximation and trace leaves import
only Mathlib. The global/local adelic-character core is now transitively closed. Idele-basis,
compactness, Adele-measure, finite-scaling, and idele-norm suppliers remain active, so `EpMain` is
not transitively audit-closed. The field stays `M`; unresolved counts remain 29/34. No local Lean
compilation is claimed, and Schanuel remains untouched.

### `siegelEisensteinContinuation`: idele norms and finite-Adele scaling (2026-11-24)

Two implementations add 547 clean nonempty lines and raise this field's subtotal from 25,765 to
26,312. The 204-line idele-norm file proves that the finite-place norm factors have finite support,
then establishes positivity, multiplicativity and continuity of the finite, infinite and global
modules. It gives an explicit archimedean idele proving surjectivity onto positive reals, applies the
product formula to diagonal elements, and descends the module to the idele-class quotient and its
norm-one subgroup.

The 343-line finite-scaling file first computes measures of open additive subgroups from their finite
quotients. Integral finite adeles are invariant under integral units; a local uniformizer scales Haar
measure by the inverse residue-field cardinality. Every local unit is split into an integer unit and
a uniformizer power, and every finite idele into finitely many exceptional single-place factors.
This proves that the finite-Adele Haar character is the finproduct of local norms and yields the full
finite-Adele measure-scaling formula.

Focused placeholder scans across both files are clean. `IdeleNorms` closes through the previously
audited infinite-place embedding supplier. `FiniteAdeleScaling` still exposes `AdeleMeasure` and
`LocalFieldAtPlace`; the idele-basis and Adele-compactness suppliers also remain active. Therefore
`EpMain` is not transitively audit-closed. The field stays `M`; unresolved counts remain 29/34. No
local Lean compilation is claimed, and Schanuel remains untouched.

### `siegelEisensteinContinuation`: local-field bridge and normalized Adele measure (2026-11-24)

Four implementations add 327 clean nonempty lines and raise this field's subtotal from 26,312 to
26,639. The 108-line `LocalAtPlace` file identifies the residue field of the completed valuation
ring with the quotient by the underlying height-one prime, computes its cardinality as the ideal
norm, and derives compactness of the integers and local compactness of the completion. The 79-line
`LocalFieldAtPlace` file supplies the discrete valuation, normalized absolute value, valuative
topology bridge, and nonarchimedean-local-field instance. The 31-line measurable file installs the
Borel structures on infinite, finite, and full Adele rings.

The 109-line measure file proves sigma compactness of the finite Adele ring, defines its Haar measure
with inverse-square-root-discriminant normalization, transports the mixed-space self-dual measure
to the infinite Adele ring, and takes their product. The two discriminant factors cancel, proving
that the explicit additive fundamental set has measure one and is an additive fundamental domain.

Focused placeholder scans across all four files are clean. The two local files and the measurable
file close directly to Mathlib. The audited `AdeleMeasure` layer still exposes active Adele
compactness, discreteness, and topology suppliers. Finite scaling, idele bases, and Adele compactness
therefore remain active, so `EpMain` is not transitively audit-closed. The field stays `M`;
unresolved counts remain 29/34. No local Lean compilation is claimed, and Schanuel remains untouched.

### `siegelEisensteinContinuation`: Adele topology and measure-chain closure (2026-11-24)

Five implementations add 387 clean nonempty lines and raise this field's subtotal from 26,639 to
27,026. The 99-line integer-lattice file transports the mixed Minkowski lattice fundamental domain
to the infinite Adele ring and proves existence and uniqueness of its integral translate. The
86-line discrete file combines this with finite-place integrality to make the diagonal number field
discrete and closed and to construct the full Adele fundamental set. The 42-line compact file proves
compactness of integral finite adeles and of the Adele quotient. The 101-line restricted-unit file
upgrades the algebraic units equivalence of a restricted product to a homeomorphism. The 59-line
topology file derives local compactness and Hausdorffness for finite adeles, adeles, and ideles.

Focused placeholder scans across all five files are clean. Their only non-Mathlib suppliers are the
already audited local-completion, approximation, and infinite-projection layers. Thus `AdeleMeasure`,
`FiniteAdeleScaling`, and `IdeleNorms` are now transitively audit-closed. The separate idele-basis
path remains to be resolved in the fresh `EpMain` closure audit. The field stays `M`; unresolved
counts remain 29/34. No local Lean compilation is claimed, and Schanuel remains untouched.

### `siegelEisensteinContinuation`: idele topological basis closure (2026-11-24)

One implementation adds 149 clean nonempty lines and raises this field's subtotal from 27,026 to
27,175. It first proves that coordinatewise open sets which agree with the distinguished submonoids
at almost every index form a basis for a restricted product. Transport through the continuous unit
equivalence and the product decomposition of ideles then gives a basis consisting of arbitrary open
conditions at every infinite place and open finite-place conditions equal to integral units outside
a finite set.

The focused placeholder scan is clean. Its imports are exactly the already audited infinite-
projection, restricted-unit, and Adele-topology suppliers, so the former idele-basis branch is now
transitively closed. A direct-import reconciliation of the 447-line `EpMain` implementation is in
progress. The field stays `M`; unresolved counts remain 29/34. No local Lean compilation is claimed,
and Schanuel remains untouched.

### `siegelEisensteinContinuation`: Tate main and Epstein-main closure (2026-11-24)

Three implementations add 556 clean nonempty lines and raise this field's subtotal from 27,175 to
27,731. The 152-line `ArchCharsUnits` file classifies continuous characters of the positive reals,
real units, the circle, and complex units by their discrete angular and complex radial exponents.
The 78-line unitary layer proves that circle-valued characters have purely imaginary radial
exponents. Both close through the previously audited 88-line archimedean-character core.

The 326-line `TateMain` file extracts the pure-imaginary archimedean exponent of a Hecke character,
builds the theta/Fourier-theta weak functional-equation pair, and identifies the convergent global
zeta integral with its Mellin transform. It defines the continued Tate zeta function, proves its
functional equation and the nontrivial-character entire case, and computes the two possible trivial-
character residues from the norm-one class volume and the values of the test function and its
Fourier transform at zero.

Focused placeholder scans across all three files are clean. `TateMain` closes through the already
audited theta-decay chain. A fresh reconciliation of all fifteen non-Mathlib direct imports of the
447-line `ContinuousOnThetaCFunLtr` implementation finds every branch transitively covered,
including the idele topological basis, normalized Adele measure and scaling, and Tate-main paths.
Therefore `EpMain` is now audit-closed. The whole continuation field stays `M` because its remaining
lower gallery and field-level suppliers still need review; unresolved counts remain 29/34. No local
Lean compilation is claimed, and Schanuel remains untouched.

### `siegelEisensteinContinuation`: lower-gallery base interfaces (2026-11-24)

Nine files add 286 clean nonempty lines and raise this field's subtotal from 27,731 to 28,017. The
43-line identity-tube proof restricts two analytic functions to an affine complex line through an
overlap point and uses convex connectedness plus the identity theorem. The 67-line section proof
derives the parabolic-times-compact transformation formula, continuity, and a compact-uniform norm
bound. Its 27-line Iwasawa supplier proves that a compact-times-closed subgroup multiplication map
is a quotient map by factoring it through a closed embedding and a compact projection.

The 25-line height proof bounds right translation by a compact set after Iwasawa decomposition. The
100-line staged-estimate proof constructs an explicit bijection between a one-step parabolic coset
space and the corresponding pair of nested coset spaces, then transports absolute summability and
the iterated sum. Four six-line Statement files merely expose these implementations to the final
assembler.

Focused placeholder scans across all nine files are clean, and their suppliers close through
Mathlib and the already audited `StripEntire` interface. These four lower-gallery base branches are
transitively closed. Tube transforms, wall construction, crossing, and gallery assembly remain
active. The field stays `M`; unresolved counts remain 29/34. No local Lean compilation is claimed,
and Schanuel remains untouched.

### `siegelEisensteinContinuation`: Gaussian tube-chain main layer (2026-11-24)

The 131-line implementation and its six-line Statement bridge add 137 clean nonempty lines and
raise this field's subtotal from 28,017 to 28,154. Each local tube function is multiplied by a
Gaussian and Fourier transformed along the imaginary directions. Independence of the real base
point and equality on adjacent overlaps identify all these transforms with one parameter family.
Midpoint geometry supplies exponential decay, after which inverse Fourier transformation produces
one family that is holomorphic on complex lines, jointly continuous, and locally bounded. Fourier
inversion then recovers every original tube function.

The focused placeholder scan is clean. Nine direct transform, decay, inversion, and continuity
suppliers totaling 591 nonempty lines have been inventoried but not yet read, so `TubeChain` is not
transitively audit-closed. Wall construction, crossing, and gallery assembly remain active. The
field stays `M`; unresolved counts remain 29/34. No local Lean compilation is claimed, and Schanuel
remains untouched.

### `siegelEisensteinContinuation`: Gaussian transform and midpoint decay (2026-11-24)

Five implementations and four eight-line Statement bridges add 315 clean nonempty lines and raise
this field's subtotal from 28,154 to 28,469. The 57-line Gaussian layer turns the local tube bound
into quadratic imaginary decay. The 38-line transform-bound layer evaluates the product Gaussian
integral as `pi`; the 69-line continuity layer applies parameter-dependent dominated convergence.
The 65-line midpoint argument combines estimates around two points whose midpoint is the target,
choosing coordinate signs to gain uniform exponential decay in the Fourier variables.

The 54-line base-point proof uses horizontal and vertical contour invariance to make the transform
locally constant on an open convex tube and hence constant by preconnectedness. Focused placeholder
scans across all nine files are clean. The first four implementations close through Mathlib and the
audited strip layer; base-point independence still exposes the horizontal and vertical contour-shift
lemmas. Together with the remaining inverse-transform suppliers, these keep `TubeChain` active.
Wall, crossing, and gallery assembly also remain active. The field stays `M`; unresolved counts
remain 29/34. No local Lean compilation is claimed, and Schanuel remains untouched.

### `siegelEisensteinContinuation`: Gaussian contour-shift closure (2026-11-24)

Three implementations and three eight-line Statement bridges add 318 clean nonempty lines and
raise this field's subtotal from 28,469 to 28,787. The 77-line shared lemma applies Cauchy's theorem
to an expanding rectangle. The Gaussian bound sends the two horizontal boundary integrals to zero,
while interval integrals on the vertical sides converge to the corresponding full-line integrals.

The 122-line horizontal and 95-line vertical implementations first obtain uniform compact-strip
bounds, justify Fubini by Gaussian integrability, and apply the shared lemma coordinatewise. Focused
placeholder scans across all six files are clean. Their dependencies close through Mathlib and the
audited Gaussian-tube layer, so both contour shifts and the resulting base-point independence are
transitively closed. Only the inverse-transform suppliers remain before `TubeChain` closes. Wall,
crossing, and gallery assembly remain active. The field stays `M`; unresolved counts remain 29/34.
No local Lean compilation is claimed, and Schanuel remains untouched.

### `siegelEisensteinContinuation`: inverse Fourier and TubeChain closure (2026-11-24)

Seven implementations and six eight-line Statement bridges add 500 clean nonempty lines and raise
this field's subtotal from 28,787 to 29,287. The 54-line exponential-kernel estimate evaluates the
one-dimensional `exp (-epsilon * |t|)` integral and obtains the two-coordinate product bound. The
35-line local-bound proof extracts a finite cover of a compact real-base set. The 76-line continuity
proof uses one neighborhood-uniform integrable majorant, while the 129-line line-holomorphy proof
uses a stronger half-decay majorant to justify differentiation under the integral. The independent
24-line integrability helper closes directly to Mathlib.

The 66-line plane Fourier theorem transports the standard Euclidean Fourier inversion formula
through a measure-preserving equivalence with `Real x Real` and computes the exact scaling factor.
The 68-line recovery theorem rewrites the tube transform as a Fourier transform, proves both sides
integrable, and cancels the exponential twists to recover the original Gaussian-corrected function.

Focused placeholder scans across all thirteen files are clean and all dependencies close through
Mathlib and the audited Gaussian/decay layers. Hence `TubeChainHolds`, including continuity, local
boundedness, line holomorphy, and exact recovery, is now transitively audit-closed. Wall construction,
crossing, and gallery assembly form the next active frontier. The field stays `M`; unresolved counts
remain 29/34. No local Lean compilation is claimed, and Schanuel remains untouched.

### `siegelEisensteinContinuation`: wall-law closure (2026-11-24)

The 201-line implementation and its six-line Statement bridge add 207 clean nonempty lines and
raise this field's subtotal from 29,287 to 29,494. It proves arithmetic left invariance and compact
right equivariance of the convergent Eisenstein series from the section law, then extends both
identities to the entire continuation by the identity theorem. On the two boundaries of a vertical
strip, convergent positive coset sums bound the continued operator using the section and intertwiner
norm bounds. Phragmen--Lindelof propagates the combined boundary estimate across the strip.

The focused placeholder scan is clean and the only non-Mathlib supplier is the audited
`StripEntire` interface, so `WallLawOfSectionLaw` is transitively audit-closed. Crossing and gallery
assembly remain active. The field stays `M`; unresolved counts remain 29/34. No local Lean
compilation is claimed, and Schanuel remains untouched.

### `siegelEisensteinContinuation`: wall-crossing closure (2026-11-24)

Five implementations and five Statement bridges add 465 clean nonempty lines and raise this field's
subtotal from 29,494 to 29,959. The 58-line holomorphic-series lemma turns locally uniform summable
majorants into a `TubeGood` sum. The 38-line section-invariance lemma and 26-line shifted-series
lemma use the staged coset decomposition to exchange nested parabolic sums. The 126-line coarse
estimate controls right translation of heights and positive coset sums uniformly on compact
neighborhoods; its four endpoint series provide one summable majorant over the parameter rectangle.

The 142-line crossing implementation applies these tools to the outer quotient sum of a wall family,
proves line holomorphy, joint continuity and compact-tube boundedness, and identifies both convergence
faces with the expected Eisenstein series. The five bridges contain 69 nonempty lines in total.
Focused placeholder scans are clean, and every dependency closes through Mathlib, `StripEntire`, and
the audited section, height, staged-estimate, and wall-law interfaces. Thus
`CrossingOfWallsAndHeights` is transitively audit-closed. Gallery assembly is the remaining active
lower-gallery layer. The field stays `M`; unresolved counts remain 29/34. No local Lean compilation
is claimed, and Schanuel remains untouched.

### `siegelEisensteinContinuation`: gallery assembly closure (2026-11-24)

Four implementations and the six-line Gallery Statement bridge add 1,019 clean nonempty lines and
raise this field's subtotal from 29,959 to 30,978. The 161-line affine layer proves stability of
`TubeGood` and compact-bounded analytic factors under real-affine complex coordinate changes,
scalar multiplication, and composition of continuous linear maps. The 315-line chamber layer gives
four explicit open convex tubes, four nonempty consecutive intersections, and a midpoint cover of
the entire real parameter plane. It uses `TubeChain` to glue the first four local families and
`IdTube` for the final overlap.

The 209-line factor/slice layer converts a globally tube-good two-variable family into a strip-entire
one-variable slice, transports convergence inequalities into each chamber, and proves that products
of nonzero entire factors remain nonzero somewhere. The 328-line final implementation constructs
five wall crossings, verifies all four overlap identities by explicit affine parameter algebra,
applies the chamber core, removes the last nonzero scalar factor, and packages the resulting slice
as the requested gallery wall.

Focused placeholder scans across all five files are clean. They form a closed chain through the
already audited `StripEntire`, `IdTube`, `TubeChain`, and `Cross` interfaces. Therefore the complete
lower-gallery frontier is transitively audit-closed. `sgAll`, `SiegelMultOf`, and the published root
still need a fresh direct-import reconciliation before the field status changes. The field remains
`M`; unresolved counts stay 29/34. No local Lean compilation is claimed, and Schanuel remains
untouched.

### `siegelEisensteinContinuation`: root reconciliation and promotion (2026-11-24)

The eight-line published root, twelve-line `_of` assembler, and 107-line `SiegelMultOf` file have
been reread against their actual theorem bodies and rescanned for placeholders. The published root
supplies `dict`, `dictInf`, `secLaw`, the derived wall law, `stdGood`, `cmGood`, group topology,
block determinant, extension and parabolic laws, and `sgAll` to `siegelEisensteinContinuation_of`.
That assembler passes them, together with the audited standard/chart/scalar sections and
divisibility theorem, to the audited `tTop` continuation constructor.

The active `sgAll` body is a strong induction on the finite rank. Its equality case is the audited
rank-one `SgOne` chain; its strict case is the audited `SgStep` chain assembled from gallery,
transfer, twist, Levi geometry, convergence-group and unipotent convergence. The constant-
multiplier input closes through the audited dictionary, standard section, Epstein continuation,
general and spherical test functions, `MirGen`, and CM mirror layers. The final lower-gallery gap
has now closed through `IdTube`, `TubeChain`, wall law, crossing, and gallery assembly.

All active Statement bridges in `SiegelMultOf` therefore resolve to audited implementations.
`OneAddInvPowMulRpowLe` occurs only as an unused source import in this file. The multiplicativity
Statement and `LocalFactorisationHolomorphic` feed the separate `eisBL` declaration, not `sgAll` or
the published continuation theorem, so they are outside this field's active constant dependency
closure. Focused scans of all three root files found no `sorry`, `admit`, local `axiom`, placeholder,
TODO, or FIXME.

No new implementation lines are added by this reconciliation, so the corrected field subtotal
remains 30,978 nonempty lines. The field is promoted from `M` to `A`; unresolved counts become
28/33. This does not complete the full RH audit. No local Lean compilation is claimed, and Schanuel
remains untouched.

### `siegelEisensteinSimplePole`: actual record specification (2026-11-24)

The final record field does not have type `GlobalTheory.Published.SiegelEisensteinSimplePole`.
Its actual type is `GlobalTheory.Published.UnusedSlot72`, defined by an eight-line interface file
as the abbreviation `True`. The supplying theorem in `EveryCharacterOfLiteratureOfVWin.lean` is
therefore exactly `trivial` and does not project any field of `OpenLiteratureStatements`.

The downstream doubling adapter also takes `UnusedSlot72`, but its body calls `dm_of_two` from the
cusp-rapid-decay and Eisenstein-continuation inputs; the `True` argument supplies no mathematical
content. Focused scans of the abbreviation, adapter, and final supplier found no proof placeholders.
Thus the field's actual descendant chain is closed and `siegelEisensteinSimplePole` is promoted from
`M` to `A`; unresolved counts become 27/32.

This is a specification finding, not a proof of the separately declared proposition
`GlobalTheory.Published.SiegelEisensteinSimplePole`. The latter has genuine pole-order content in
the Siegel-Weil files but is not the type stored under this final-record field name. No local Lean
compilation is claimed, and Schanuel remains untouched.

### `schurOrthogonalitySquareIntegrable`: descendant closure (2026-11-24)

Five active implementation/bridge files contribute 455 clean nonempty lines. The 96-line
Hilbert--Schur proof first treats self-adjoint operators: continuous functional calculus separates
two hypothetical spectral points, and irreducibility rules out the resulting nontrivial invariant
kernel. Hence the spectrum is a singleton and the operator is scalar. Splitting a general commuting
operator into its self-adjoint and skew-adjoint parts then proves scalarity in full generality. A
nine-line Statement bridge exposes this implementation without adding an assumption.

The 136-line orthogonality layer realizes each matrix-coefficient family as a continuous linear map
from the representation Hilbert space into `L2`. Adjoint-composition of two such maps commutes with
the representation, so Hilbert--Schur makes it scalar. Right-translation and inversion invariance
give the coefficient symmetries; a unit vector identifies the scalar with a strictly positive
integral, whose inverse is the formal degree. This yields both integrability of coefficient products
and the exact four-vector Schur orthogonality formula.

The 200-line published implementation supplies two missing global steps. It derives inversion
invariance from left and right Haar invariance, and uses the closed graph of the coefficient map plus
orthogonal projection to propagate one nonzero square-integrable coefficient to every pair of
vectors. It then applies the generic orthogonality theorem. The 14-line final wrapper exports this
theorem unchanged. Focused scans of all five files found no proof placeholders. Two large formalism
imports support a separate indefinite-unitary specialization in the same source files but do not
occur in the active generic published theorem's constant dependency chain.

The field is promoted from `M` to `A`; unresolved counts become 26/31. No local Lean compilation is
claimed, and Schanuel remains untouched.

### `toHypothesesX`: bundle map and hidden height-count frontier (2026-11-24)

The field is the 12-component record `GeometricGaloisRepCompatibility`, not a single proposition.
Its constructor supplies Weil-representation unitarity, discrete-series existence, Harish--Chandra
analyticity and classification, cusp trace class, Dixmier--Malliavin and Flath factorisation,
Siegel--Weil, doubling and unramified doubling, partial Hecke-L continuation, and a height-cardinality
package. Existing field audits already close the `ds`, `trc`, `flath`, and `hl` components. The other
seven named analytic components remain separate active frontiers.

The previously unlisted `ht` component has now been followed through three clean files totaling 231
nonempty lines: the 63-line `ExistsCount` wrapper, 20-line `PhtCmp`, and 148-line `CardJumps` core.
The core compares the chosen complex absolute value with the valuation place, constructs an embedding
into a p-adic algebraic closure, packages it in a finite local bridge, and enlarges the coefficient
field until the compact Galois representation has a finite-extension model. De Rham comparison then
identifies the jump multiplicities; telescoping the filtration ranks proves that their multiset
cardinality equals the representation dimension.

Focused placeholder scans of these three files are clean. The `CardJumps` imports for local-field
bridges, finite coefficient models, de Rham-component dimensions, and filtration-jump lemmas still
require direct reconciliation, so neither `ht` nor the enclosing bundle is yet transitively closed.
`toHypothesesX` remains `M`; unresolved counts stay 26/31. No local Lean compilation is claimed, and
Schanuel remains untouched.

### `toHypothesesX.ht`: `CardJumps` direct-supplier layer (2026-11-24)

Eight direct files add 1,128 clean nonempty lines and raise the bundle subtotal from 231 to 1,359.
The norm/place pair constructs the prime ideal cut out by an embedding into the p-adic algebraic
closure, proves integrality gives norm at most one, and identifies its adic absolute value with the
embedded p-adic norm. Fractional-ideal factorization supplies both directions of the strict and
weak unit-ball comparison, including the ramification-index formula.

The local-bridge pair constructs a dense embedding of an algebraic closure into `PadicAlgCl`, proves
that the decomposition group is topologically equivalent to the appropriate local Galois group,
and packages this with a finite coefficient extension as `LocBridge`. A separate compactness proof
uses Krasner approximation and a Baire-category closed-subgroup cover to show that all matrix entries
of a continuous representation of a compact group lie in one finite p-adic extension. Valuation
subrings over the same prime are globally conjugate: finite Galois conjugacy is extended over all
finite subsets by compactness and a directed intersection.

The de Rham component file proves the period-module dimension bound using independent idempotent
components, transports dimensions across a splitting coefficient extension, and obtains equality in
the de Rham/crystalline cases. The filtration file proves antitonicity, exhaustiveness, separatedness,
eventual top/bottom stabilization, zero multiplicity off the jump set, and the telescoping sum of
jump multiplicities. Finally, the 122-line `WDSide` definition exposes the exact local comparison,
jump-membership, and jump-count contracts consumed by `CardJumps`.

Focused scans across all eight files are clean. Their active second-level suppliers include p-adic
density/automorphism uniqueness, finite-Galois valuation conjugacy, coefficient-base-change and
period-dimension statements, and the weakly-admissible filtration interfaces. Those descendants are
not yet reconciled, so `ht` and `toHypothesesX` remain `M`; unresolved counts stay 26/31. No local
Lean compilation is claimed, and Schanuel remains untouched.

### `toHypothesesX.ht`: second-level period and conjugacy layer (2026-11-24)

Fifteen fully read files add 2,071 clean nonempty lines and raise the bundle subtotal from 1,359 to
3,430. The p-adic side proves dense algebraic-closure embeddings and uniqueness of the induced
automorphism. The valuation-conjugacy proof normalizes integral relations, derives the required
valuation contradiction, and reduces the global conclusion to conjugacy of prime ideals under a
finite group action. Its call to `Algebra.IsInvariant.exists_smul_of_under_eq` is a Mathlib theorem.
Although the file explicitly imports `DiagMod`, that 31-line file only defines modular-form notions
and proves `lev_jK`; it supplies no symbol used by the conjugacy proof. It is therefore an import edge,
not a proof edge.

On the period side, finite coefficient extensions split all embeddings; explicit tensor-coordinate
maps transport kernels, ranges, intersections, and filtrations through coefficient base change.
Independent idempotent components and the direct-sum finrank calculation give the de Rham component
decomposition. Component upper bounds plus equality of total dimensions force equality letter by
letter in the de Rham and crystalline cases. The filtration-zero criterion is proved from tensor
calculus, a separability idempotent, and invariant-component decomposition rather than assumed.
Transparent Statement files merely expose these implementations.

Focused scans of all fifteen files found no `sorry`, `admit`, `axiom`, TODO, or placeholder. Active
slices of `FontaineFormalismOfRegular` were also inspected but are not included in the line subtotal
because that whole file has not yet been audited. The current descendant frontier is its Fontaine
tensor/formalism support; therefore `ht` and `toHypothesesX` remain `M`, and unresolved counts stay
26/31. No local Lean compilation is claimed, and Schanuel remains untouched.

### `toHypothesesX.ht`: Fontaine domain and tensor-equivalence core (2026-11-24)

Three further files add 816 clean nonempty lines and raise the bundle subtotal to 4,246. The 123-line
domain proof uses separated filtration, the Fontaine element, and localization to prove that
`BdR+` is a domain, its map into `BdR` is injective, and `BdR` is a field. The 78-line fixed-vector
lemma uses induction on the support size of a linear relation to lift linear independence from the
coefficient field to the period ring.

The 615-line tensor core constructs a retraction and a projection from the crystalline comparison
isomorphism. It computes the image and balanced kernel of crystalline tensor multiplication, uses
the separability idempotent of the coefficient extension to extract individual embedding letters,
and only then identifies the crystalline-subrepresentation and tensor-multiplication formulations
of Fontaine formalism. This is substantive proof content, not a bundle of aliases, although the final
interface equivalences become definitional after these image/kernel results.

All three files are placeholder-clean. The imported tensor-multiplication and crystalline-
subrepresentation implementations remain below the active path and require reconciliation, so no
promotion is made: `ht` and `toHypothesesX` remain `M`, unresolved counts stay 26/31. No local Lean
compilation is claimed, and Schanuel remains untouched.

### `toHypothesesX.ht`: regular-period active-path reconciliation (2026-11-24)

The whole 682-nonempty-line `FontaineFormalismOfRegular` file and its two 345-line definition
interfaces have now been read, adding 1,027 clean lines and raising the bundle subtotal to 5,273.
The interfaces define crystalline fixed points, comparison maps, tensor-product range and balanced
kernel, embedding-letter components, and the ten properties grouped as Fontaine formalism. Their
small lemmas prove the required action and tensor compatibilities; they do not introduce axioms.

The regular-period implementation proves finiteness and comparison bijectivity from `FracInv` and
`LineUnit`, then establishes stability under quotients, sums, tensors, duals, and exact sequences.
It also proves Frobenius transitivity on coefficient embeddings and equality of all crystalline
letter dimensions. For the active `components_finrank` chain, only `exists_pow_sigma`, `letter_le`,
`isDomain_of_tied`, and `isField_of_tied` are used. These close through period-data structure fields,
the audited tensor maps, and the audited `BdR+`/`BdR` localization theorem.

The same source file later constructs full Fontaine formalism from
`Published.FontaineBcris.tensorInj` and `.regular`; that theorem is not referenced by
`FinrankDcrisLetterDeRhamComponentEqDim` or `components_finrank`, and therefore the published input
does not enter this `ht` constant chain. Focused scans of all three newly counted files are clean.
Other `CardJumps` descendants still require final dependency reconciliation, so `ht` and
`toHypothesesX` remain `M`; unresolved counts stay 26/31. No local Lean compilation is claimed, and
Schanuel remains untouched.

### `toHypothesesX.ht`: period-data and local-situation interfaces (2026-11-24)

Three active interface files add 1,001 clean nonempty lines and raise the bundle subtotal to 6,274.
The weakly-admissible Statement file explicitly defines `PeriodData`, crystalline/de Rham fixed
periods, embedding components, filtrations, jumps and multiplicities. Its `PeriodData` fields expose
the exact Frobenius, Galois-action, filtration, fundamental-period and invariant contracts used by
the downstream proofs; the file also proves the elementary map and lattice compatibilities it states.

`LocalSituation` packages a local theory's existing `LocPrime.PD` into the larger Wach/Bloch--Kato
setting and proves the Ainf filtration stability and auxiliary action facts used there. The 21-line
`LocTied` structure makes the comparison with standard `Bcris` and `BdR`, including action,
Frobenius, inclusion and filtration compatibility, explicit data. Thus `components_finrank` consumes
an upstream `D.locT`; it does not silently prove existence of such a comparison from no hypotheses.

Exact symbol searches also show that the imported 53-line filtration `Window` theorem file is unused
by `RkMultVOfNotJump`, whose active results were proved internally, and that the two modular-form
foundation files imported by `ExistsConjOverPrime` supply no referenced declaration. Those are import
edges and are not included in the active subtotal. All inspected files are placeholder-clean. The
construction of `LocPrime.PD` and adjacent local-cohomology data remains below the active type path,
so `ht` and `toHypothesesX` remain `M`; unresolved counts stay 26/31. No local Lean compilation is
claimed, and Schanuel remains untouched.

### `toHypothesesX.ht`: local-data bottom and subcomponent closure (2026-11-24)

`LocCoh`, the `D7` local-data layer, and the full 972-line `DataNLoc` add 1,391 clean nonempty lines,
raising the bundle subtotal to 7,665. `LocCoh` defines the local representation, de Rham condition,
lattices, duality and cohomology interfaces. The `D7` layer explicitly stores `loc`, `locA`, `locT`,
the local bridges at every relevant prime, and their integrality conditions.

At the bottom, `DataNLoc` defines `LocPrime` as carrying its family of `PeriodData` values together
with action, Frobenius, inclusion, cyclotomic, filtration-independence and valuation compatibilities.
`LocBridge` explicitly carries the finite local field, dense embedding, decomposition-group
equivalence, splitting coefficient extension and integral-ring equivalence. `LocAinf`, `LocWach`,
and the comparison structures similarly expose their Ainf, Frobenius/Gamma, completeness, Wach-
lattice and comparison requirements as named fields. The file proves the elementary restriction,
base-change, Witt-vector action and root-of-unity lemmas used to assemble those interfaces.

This reaches the data boundary of `CardJumps`: the theorem is conditional on a `D7`, and all strong
local-period properties it consumes are visible fields of that input rather than undeclared axioms
or unfinished lemmas. Together with the previously audited norm/place, compact descent, conjugacy,
period-dimension and jump-count implementations, the `ht` subcomponent is now transitively audited
and marked `A`. The enclosing `toHypothesesX` field remains `M` because its remaining analytic
components are not closed; unresolved field counts therefore stay 26/31. All newly counted files are
placeholder-clean. No local Lean compilation is claimed, and Schanuel remains untouched.

### `toHypothesesX.dm` and `.dbl`: exact-root reuse closure (2026-11-24)

The `dm` assignment passes through the seven-nonempty-line
`DixmierMalliavinFactorisationFromLibrary` wrapper and is definitionally the already audited
`CompanionTheory.DM.dixmierMalliavinFactorisation_holds`. That 105-nonempty-line root is the same
constant used inside the completed 20,516-line `cuspTraceClass` chain: closed matrix-subgroup Lie
coordinates, smooth compact-support transport, local Dixmier--Malliavin decomposition, and the
transported convolution formula are all proved in its active descendants. The wrapper adds no
field projection or extra assumption. `dm` is therefore marked `A`, with no duplicate line count.

The `dbl` assignment is `ResidueKilled.dm_of_two cuspRapidDecay
siegelEisensteinContinuation trivial`. The two mathematical inputs were already closed in their own
field audits; the final input is the audited `UnusedSlot72 := True`. No further theorem frontier is
introduced, so `dbl` is marked `A` with no new subtotal. Focused scans of the DM root and wrapper are
placeholder-clean.

Seven of the twelve record components are now closed: `ds`, `trc`, `dm`, `flath`, `dbl`, `hl`, and
`ht`. The remaining five are `weil`, `ana`, `dsc`, `sw`, and `udbl`. The enclosing field stays `M`,
and unresolved field counts remain 26/31. No local Lean compilation is claimed, and Schanuel remains
untouched.

### `toHypothesesX.dsc`: exact classification reuse (2026-11-24)

The final assignment uses `CompanionTheory.RgExh.discreteSeriesClassification` itself. Its clean
17-nonempty-line root is precisely `Fin.discreteSeriesClassification_of dsExhaust`, the theorem
already audited and marked `A` for `published_results_eigen.discreteSeriesClassification`.
The earlier closure includes the five `dsExhaust` ingredients and the `classUsed` construction from
proved `DSExists`, `KTypesAbove`, and concrete `DSInfChar` results. No new projection, hypothesis, or
implementation enters at this use site.

Accordingly `dsc` is marked `A` without recounting source lines. Eight of twelve components are
closed; `weil`, `ana`, `sw`, and `udbl` remain. The bundle stays `M`, unresolved field counts stay
26/31, no local Lean compilation is claimed, and Schanuel remains untouched.

### `toHypothesesX.ana`: direct implementation layer (2026-11-24)

The 148-line `harishChandra_analyticity_density` implementation and its twenty direct suppliers add
2,713 clean nonempty lines, taking the bundle subtotal to 10,378. This supplier is distinct from the
earlier analytic-intertwiner result, so no reuse promotion is made. The occurrence of `admitted` is
only a legacy namespace segment; the batch has no proof placeholder or declared axiom.

For analytic coefficients, finite K-type/isotypic decomposition, Garding smoothing, a compact-
invariant Lie-algebra sum of squares, and an averaged Hermitian form yield factorial Lie-word bounds.
These bounds control a multilinear orbit series near the identity; a local logarithm and translation
produce analytic orbits globally. Polynomial operator growth and integrability of a negative
Hilbert--Schmidt weight explicitly construct the averaged form and its lower/growth bounds.

For Levi density, Hermitian and skew-Hermitian logarithms give a two-exponential decomposition.
Derivative stability inside the submodule and analytic uniqueness force its closure to be invariant
under each one-parameter subgroup and hence the entire Levi group; irreducibility then gives density.

The direct batch is source-clean, but its active descendants remain: Iwasawa admissibility and
Garding averaging, matrix logarithm/block-triangular geometry, Hermitian Lie-word/coordinate growth,
and unitary-group weight integrability. Thus `ana` stays `M`; the four bundle frontiers remain
`weil`, `ana`, `sw`, and `udbl`, with unresolved field counts unchanged at 26/31. No local Lean
compilation is claimed, and Schanuel remains untouched.

Symbol-level reuse checks close three items without new line counts. `AdmissibleOfIwasawa` and
`Garding` are in the previously fully read `AdmissibleSmoothVectors` subsystem and its later
664-file Harish--Chandra import closure; `CommutatorAdjointHolds` is the same theorem audited in the
analytic-intertwiner chain. The remaining `ana` frontier is now matrix logarithm/block geometry,
Hermitian Lie-word and coordinate growth, and unitary-group weight integrability. `ana` and the
bundle remain `M`, with counts 26/31; no compilation or Schanuel work is claimed.

### `toHypothesesX.ana`: transitive matrix/growth/compact-type layer (2026-11-24)

Fully read matrix-logarithm, determinant, block-frame, Nelson word-growth, coordinate-growth,
weight-integrability, and compact-type files add 4,986 clean nonempty lines, taking the bundle
subtotal to 15,364. The count is deliberately conservative: larger files for which only the exact
active declaration range was read are not counted as complete files. The counted batch has no
proof placeholder or declared axiom.

The positive/unitary logarithms use finite spectral calculus and interpolation; block geometry uses
Gram--Schmidt, self-adjoint projections, complementary frames, and explicit unitary assembly.
Nelson's energy recurrence yields factorial Lie-word growth, finite-dimensional coordinate bounds
transfer it to arbitrary words, and differentiation yields the Hermitian-form estimates. Polynomial
volume growth plus shell summation closes the integrable weight input.

The torus-weight, finite-weight, highest-weight-span, and graph/Goursat suppliers are constructive.
Their nontrivial compact complete-reducibility input has also been opened: differentiation gives the
Lie action and its adjoint/bracket laws; polynomial-over-determinant matrix coefficients follow from
coordinate Stone--Weierstrass density and Haar averaging; block splitting handles arbitrary
signature; orthogonal highest-weight pieces finish the decomposition. The compact lowering theorem
is exact reuse from the previously audited 664-file closure.

Active slices of the Hilbert--Schmidt and exponential-norm files reduce the used inequalities to
finite sums, Cauchy--Schwarz, operator norms, and the exponential series. They are not counted as
whole-file audits. The remaining `ana` boundary lies below the closed-matrix-group local exponential
construction and several smooth/exponential helpers in the active compact-type slice. Hence `ana`
and the enclosing bundle remain `M`; `weil`, `sw`, and `udbl` are also open, unresolved counts stay
26/31, no local Lean compilation is claimed, and Schanuel remains untouched.

### `toHypothesesX.ana`: transitive closure (2026-11-24)

Six clean bottom files add 611 nonempty lines and take the bundle subtotal to 15,975. Tangent-curve
Euler powers converge to the matrix exponential, closedness identifies the Lie subspace, a compact
normalized-kernel argument removes transverse directions, and an inverse-function chart produces
the required local Lie logarithm. The final compact-type declarations reduce to the already audited
compact exponential plus explicit scalar and subspace ODE uniqueness proofs and the lowering-root
dominance calculation.

Thus every active descendant of `harishChandra_analyticity_density` is source-accounted for and
`ana` is marked `A`. The still-open `toHypothesesX` components are `weil`, `sw`, and `udbl`; the
bundle remains `M`, unresolved counts stay 26/31, no local Lean compilation is claimed, and
Schanuel remains untouched.

### `toHypothesesX.weil`: root and first implementation layer (2026-11-24)

The literature wrapper ignores its `O` argument and returns the concrete theorem
`GlobalTheory.weilRepresentationUnitaryPair`. The latter combines a constructed eta-tilde character
with `exists_isWeilDatumO`; it is not an assumption projection and is not identical to a previously
closed supplier.

Eight fully read, placeholder-clean files add 582 nonempty lines, taking the bundle subtotal to
16,557. Their mathematical content is constructive: finite and infinite Weil representations are
combined on the theta-function subspace and extended; a scalar determinant-root twist changes the
two splitting characters without changing unitarity; and an everywhere-unramified half-infinity-type
Hecke character is obtained from CM-type character existence, adelic character transport, finite
Euler products, and a dense archimedean chart. The used `isSelfDualC_latFrame` declaration transports
standard-lattice self-duality through a frame; only its active range has been read, so its larger file
is not counted in full.

The remaining boundary is below the finite/real Weil existence and theta-distribution suppliers,
the determinant-root character constructor, and the CM/adelic character foundations. Consequently
`weil` stays `M`; `sw` and `udbl` also remain open, the bundle remains `M`, unresolved counts remain
26/31, no local Lean compilation is claimed, and Schanuel remains untouched.

### `toHypothesesX.weil`: finite/real gluing and rational normalization (2026-11-24)

Nine fully read, placeholder-clean files add 1,433 nonempty lines and take the bundle subtotal to
17,990. The finite action is built from normalized Heisenberg intertwiners on self-dual lattice
vacua; the real action comes from the oscillator representation and Fock annihilation equations.
Schur uniqueness proves their exact commutation, complementary projections extend them from theta
functions, and Haar/L2 identities prove unitarity of the product.

For rational automorphy, finite Gauss sums and relative lattice indices are matched with the real
Gaussian vacuum scalar and eta-tilde sign formulas. These identities force the initially unknown
unit scalar to be positive real; norm one then makes it exactly `1`. Quasi-reflection generation
handles every rational unitary element, while transpose duality converts the target-group result into
the source-group result without a new normalization assumption.

Open descendants remain below the normalized lattice-vacuum representation, oscillator existence,
weak-derivative smoothness, Gauss-sum/index formulas, eta-tilde sign formula, and determinant-root
continuity. Thus `weil`, `sw`, and `udbl` remain `M`; the bundle remains `M`, unresolved counts stay
26/31, no local Lean compilation is claimed, and Schanuel remains untouched.

### `toHypothesesX.weil`: finite Heisenberg core closure (2026-11-24)

Twenty-nine fully read, placeholder-clean files add 2,792 nonempty lines and take the bundle subtotal
to 20,782. The generic finite Heisenberg algebraic core is now transitively closed: perfect quotient-
lattice pairing and character orthogonality give vacuum-translate spanning; relation preservation
lets the Weil operator descend from translate generators; normalized intertwiner composition proves
multiplicativity and unitarity.

The normalization theorem uses strong induction on relative lattice index through adjacent self-dual
lattices. Its terminal equal-intersection computation is an explicit norm-form Gauss sum. Fixed-field
cardinality, norm-fibre counting, and additive-character orthogonality determine the exact negative
square-root sign, so no normalization constant is assumed. The specialized files additionally build
the mean-square invariant form, prove local vacuum fixing, and derive Schur uniqueness from separating
rational characters and polarization.

This closes the finite Heisenberg algebraic subsystem, not the whole `weil` field. Untraced descendants
remain in the adelic lattice/theta-integral specialization, oscillator smoothness, rational Gauss/index
and eta-sign identities, and determinant-root continuity. Hence `weil`, `sw`, and `udbl` remain `M`;
the bundle remains `M`, unresolved counts stay 26/31, no local Lean compilation is claimed, and
Schanuel remains untouched.

### `toHypothesesX.weil`: Schur reuse and adelic mean-square layer (2026-11-24)

The 660-line Schur direct analytic layer was already audited in the Siegel--Weil closure, so it is
reused without double counting. Its ingredients are character separation on a compact quotient,
rational symplectic self-annihilation, normalized fundamental-domain mean square, oriented half-form
laws, and polarization of diagonal norm preservation.

Six placeholder-clean adelic helpers contain 638 nonempty lines; their unique contribution is held
pending reconciliation with the earlier Siegel--Weil audit. Finite-basis coordinates produce open
completed lattices; continuous finite-adelic characters
are locally one; denominator clearing plus integral closedness forces tensor idempotents to be
integral. Hensel lifting and an integral CM generator construct complementary orthogonal idempotents
above two. Translation by a separating Heisenberg element then annihilates every mixed inner product,
so a finite sum of distinct translates has squared norm equal to its cardinality.

Four direct helpers and the exact file-by-file reconciliation of lower imports remain. Hence `weil`,
`sw`, and `udbl` remain `M`; the bundle remains `M`, unresolved counts stay 26/31, no local Lean
compilation is claimed, and Schanuel remains untouched.

### `toHypothesesX.weil`: adelic pairing duality and place model (2026-11-24)

Four clean direct helpers contain 857 nonempty lines. A central
adelic idempotent separates real and finite supports; finite integral generators plus strong
approximation give finite lattice representatives modulo every positive integer.

The completed lattice's character dual is identified constructively. Standard-character trace
integrality and rank-one Hermitian duality detect rational lattice membership, while strong
approximation removes the finite-adelic remainder. Hensel-lifted complementary idempotents handle
places above two. Transport through the frame equivalence proves the frame lattice self-dual, and
perfect local half-lattice duality feeds the abstract intertwiner theorem to produce the place model.

The direct mean-square adelic layer is now fully read, but several imported `Statement` adapters
still need source reconciliation. Hence `weil`, `sw`, and `udbl` remain `M`; the bundle remains `M`,
unresolved counts stay 26/31, no local Lean compilation is claimed, and Schanuel remains untouched.

### `toHypothesesX.weil`: deduplication correction (2026-11-24)

Seven transparent adapters and seven nearby implementations add 652 inspected, placeholder-clean
lines on this route, but their saturation/pairing, dual-family, rank-one, dyadic, standard-character,
and integral-character content was already audited in the Siegel--Weil chain. They are reused without
double counting.

The older vacuum batch lacks an explicit file manifest, so uniqueness of the other direct helpers is
not yet provable from the ledger. Conservatively, the unique bundle subtotal is restored to 20,782;
the 638- and 857-line figures are reread source volume only. The direct logical route remains fully
read, while file-level closure reconciliation continues. `weil`, `sw`, and `udbl` remain `M`; no
local Lean compilation is claimed, and Schanuel remains untouched.

### `toHypothesesX.weil`: file-hash reconciliation (2026-11-24)

A new file-level manifest records paths, hashes, line counts, and reuse status for the active adelic
boundary. Ten files (1,366 lines) are confirmed prior-audit reuse; eight (1,081 lines) remain pending
count uniqueness but have been read and placeholder-scanned.

Two bottom files are confirmed new: 31 lines prove product-ring tensor equality from the injective
product-left equivalence, and 39 lines prove that a CM type meets each conjugate embedding pair in
exactly one member. The latter's imports are already closed. The conservative unique bundle subtotal
therefore becomes 20,852. All three previously named Formalism inputs are now reconciled; eight
pending adelic helpers remain before this mean-square branch can be declared transitively closed.
`weil`, `sw`, and `udbl` remain `M`; no local Lean compilation is claimed, and Schanuel remains
untouched.

### `toHypothesesX.weil`: pending-helper dependencies (2026-11-24)

Nine lower dependencies contribute 1,625 reread, placeholder-clean lines. Four are matched to prior
audits: completed-Hom-lattice openness, local triviality of finite-adelic characters, fractional-
ideal completion, and adelic tensor cocompactness.

The confirmed-new 417-line Mathlib-bottom file proves wave linear independence and constructs the
abstract translation/modulation intertwiner by finite character interpolation. The remaining files
provide rational rank-one lattice closure, standard-lattice duality, explicit real adelic charts,
continuity from finite level plus real smoothness, and the symplectic/Heisenberg algebraic laws.

The file manifest now has 487 confirmed-new lines, 1,803 reused lines, and 1,852 pending-uniqueness
lines; the conservative unique subtotal is 21,269. Six lower files still require import-closure
matching. `weil`, `sw`, and `udbl` remain `M`; no local Lean compilation is claimed, and Schanuel
remains untouched.

### `toHypothesesX.weil`: Weil/Fock contract boundary (2026-11-24)

Fourteen additional files (1,622 nonempty lines) are fully read and placeholder-clean. They cover
the Weil and unramified definitions, Heisenberg/lattice resolution, shift lattices, chart topology,
Fock and character infrastructure, the `AllTied` aggregate, and the inner-product-formula interface.
Their uniqueness remains pending, so the conservative subtotal stays 21,269 while the manifest's
pending bucket becomes 26 files and 3,474 lines.

The audit explicitly separates assumptions from proofs. Large structures and named proposition
packages in `TiedWeil`, `TiedKfin`, `AllTied`, `FockOrthogonalDecomposition`, and
`InnerProductFormulaField` are contracts, not discharged theorems. The proved content here includes
Weil/symplectic invariance, determinant norm one, real-chart continuity, parity and CM-sign lemmas,
localization extension, and nonvanishing transfer. The next frontier is the newly exposed
local-density/Schur/zeta/prime-degree/cusp-norm import layer, already exceeding 4,374 nonempty lines
before one parameter module is resolved. `weil`, `sw`, and `udbl` remain `M`; unresolved counts stay
26/31, no local Lean compilation is claimed, and Schanuel remains untouched.

### `toHypothesesX.weil`: imported interface audit (2026-11-24)

Seven further files (1,928 nonempty lines) are fully read and placeholder-clean. The manifest now
has 33 pending-uniqueness files totaling 5,402 lines, while the conservative unique subtotal remains
21,269.

Their audit sharply separates repository interfaces from discharged mathematics. `D7`, `DataDIV`,
`CayleySignature`, and `SchurIrreducible` chiefly package local models, intersection theory,
discrete-series, PBW, Rallis, and doubling assertions as fields or propositions. They do not prove
those named assertions. Actual new proofs are limited to parameter transport and closure rules,
integer weight construction, determinant normalization in an orthogonal basis, good-coefficient
monotonicity, and elementary local-factor identities. Remaining closure runs through `DataTheta`,
`ZetaProductPairs`, `PrimeDegreeVariant`, and their imports. `weil`, `sw`, and `udbl` remain `M`;
unresolved counts stay 26/31, no local Lean compilation is claimed, and Schanuel remains untouched.

### `toHypothesesX.weil`: theta and Satake statement layer (2026-11-24)

Three more files (1,148 nonempty lines) are fully read and placeholder-clean. `DataTheta` genuinely
proves explicit Fock matrix-unit, monomial derivative, oscillator, and Cartan-weight formulas, while
its analytic representation and theta objects remain structure fields. The Bessel and Satake
`Statement` files prove only elementary algebraic closure constructions; their deep Bessel, Hecke,
Weyl, compactness, and signature conclusions are proposition interfaces. The manifest now records
36 pending-uniqueness files and 6,550 lines, with conservative unique subtotal unchanged at 21,269.
The active closure continues through `ZetaProductPairs` and `PrimeDegreeVariant`. `weil`, `sw`, and
`udbl` remain `M`; unresolved counts stay 26/31, no local Lean compilation is claimed, and Schanuel
remains untouched.

### `toHypothesesX.weil`: Unicode-safe reuse correction (2026-11-24)

A UTF-8 exact lookup finds that nine recently reread files (2,614 lines) were already covered by the
complete `DataParams₂` and `ParConsts` closures or by explicit older file audits. They are now marked
reused rather than pending. Corrected manifest totals are 487 confirmed-new lines, 4,417 reused
lines, and 3,936 pending-uniqueness lines across 27 files; the conservative unique subtotal remains
21,269. The logical frontier is unchanged at `ZetaProductPairs`, `PrimeDegreeVariant`, and the
unresolved imports of pending files. `weil`, `sw`, and `udbl` remain `M`; no local Lean compilation
is claimed, and Schanuel remains untouched.

### `toHypothesesX.weil`: local-to-global certificate layer (2026-11-24)

A structured direct-import check exposed twelve previously unrecorded small descendants. All twelve,
589 nonempty lines, are now fully read and placeholder-clean: `TiedMY`, `Joints`, `TiedType`,
`TiedLocW`, `TiedDef`, `MinfDensity`, `TiedBessel`, `IsAutFunDef`, `Lemmas`,
`NoncompactGapAtLeastRange`, `HermCols`, and `DefsReal`. The manifest now records 48 pending-
uniqueness files with 8,587 lines, 23 reused files with 4,417 lines, and 3 confirmed-new files with
487 lines. The conservative unique subtotal remains 21,269.

These files mainly define certificate structures: theta evaluation and Petersson normalization,
real-type and smoothness compatibility, Bessel periods, local Whittaker matching, Hermitian-column
and determinant-class data, and real-place parameter predicates. Their genuine proof layer is much
smaller but useful: constant automorphic functions are shown smooth and finite under the derived
operators; definite signatures discharge gap conditions; volume compatibility is projected from a
stronger contract; positive normalization factors are propagated; and equality of stored range/type
specifications is converted into iff lemmas. The existence and deep compatibility payloads remain
structure fields or proposition inputs.

The import-closure audit now leaves five substantial unread files on this branch:
`LocalNewformFunction`, `RealSubfieldLeCompositum`, `DefGroup`, `StandardLattice`, and
`KudlaSiegelWeil`; the already audited `TiedSmooth` branch is reused. Therefore `weil` is not closed.
`weil`, `sw`, and `udbl` remain `M`; unresolved counts stay 26/31, no local Lean compilation is
claimed, and Schanuel remains untouched.

### `toHypothesesX.weil`: local newform and real-subfield layer (2026-11-24)

Two further files, 568 nonempty lines, are fully read and placeholder-clean. The reconciliation
manifest now records 50 pending-uniqueness files with 9,155 lines, 23 reused files with 4,417 lines,
and 3 confirmed-new files with 487 lines. The conservative unique subtotal remains 21,269.

`LocalNewformFunction` supplies a broad vocabulary for oriented Weil data, Fock operators, lattice
vacua, place models, and extremal polynomials. Its decisive line, vacuum, place-model, and bridge
claims are proposition definitions (`LineAtExists`, `VacExistsO`, `PlaceModelExistsO`, and related
contracts), not proved theorems. By contrast, `RealSubfieldLeCompositum` contains a genuine proof
chain: it identifies unit classes modulo sign, transports the explicit Galois parametrization,
computes actions on quadratic and real-cyclotomic generators, constructs complex conjugation, proves
the CM-field instance, and characterizes the real fixed subfield and its compositum presentation.

This contrast reinforces the audit rule that a rich formal interface is not itself a proof. The
remaining direct frontier is `DefGroup`, `StandardLattice`, and `KudlaSiegelWeil`, followed by any
new imports they expose. `weil`, `sw`, and `udbl` remain `M`; unresolved counts stay 26/31, no local
Lean compilation is claimed, and Schanuel remains untouched.

### `toHypothesesX.weil`: level-group and adelic-lattice construction (2026-11-24)

`DefGroup` and five newly exposed direct dependencies add 1,707 fully read, placeholder-clean lines.
The manifest now records 56 pending-uniqueness files with 10,862 lines, 23 reused files with 4,417
lines, and 3 confirmed-new files with 487 lines. The conservative unique subtotal remains 21,269.

This batch contains a substantial constructive core. It builds block-triangular and unipotent
subgroups, edge characters, residue maps, parahoric and principal levels, finite-place tuples,
global level subgroups and their characters. Multiplication and inverse compatibility are proved at
each layer. It also proves the quotient-ring bijection from the integer ring to integral finite
adeles modulo the extended ideal, using a genuine local-to-global integral-adele approximation.
`CsGlob` proves lattice finiteness and span recovery and reconstructs `globLat 1`; `Spaces` proves
standard diagonal Hermitian forms, unimodular standard lattices, positive/Lorentz signatures,
diagonal isometries, and constructs a complete example of the ambient `Spaces` contract.

The useful paradigm is staged certification: construct a map on the subgroup where its law is true,
extend it only as a total function, and carry explicit membership evidence whenever multiplicativity
is invoked. This prevents an interface extension from silently acquiring a false global homomorphism
law. Deep class-set, weak-approximation, scaling, and discriminant claims in `DefsCS` and
`InLocalDiscriminantKernel` remain proposition or structure-field contracts. Several second-order
imports still need exact reconciliation, so `weil`, `sw`, and `udbl` remain `M`; unresolved counts
stay 26/31, no local Lean compilation is claimed, and Schanuel remains untouched.

### `toHypothesesX.weil`: standard-lattice specification layer (2026-11-24)

`GlobalSchurBounds/StandardLattice` adds 543 fully read, placeholder-clean lines. The manifest now
records 57 pending-uniqueness files with 11,405 lines; reused and confirmed-new counts remain 23
files/4,417 lines and 3 files/487 lines. The conservative unique subtotal remains 21,269.

Despite its name, most of this file is a typed specification of Siegel-Weil identities, volume and
mass formulas, discrete-series estimates, class-number bounds, lattice properties, and family-level
conclusions. The actual theorem layer is narrow: it specializes a general CM mass-ratio contract,
proves the Vandermonde gap product equals the factorial product, identifies `dimV` with the formal
degree under strict anti-monotonicity, derives a level-rank formula from trivial stabilizers and a
class-number formula, and composes itemized assumptions into pointwise and family statements.

The transferable lesson is to separate algebraic normalization lemmas from the analytic payload:
small exact identities can eliminate later normalization ambiguity, but they do not discharge the
surrounding mass, trace-formula, or representation-theoretic contracts. Five direct imports still
lack exact current-route reconciliation. `weil`, `sw`, and `udbl` remain `M`; unresolved counts stay
26/31, no local Lean compilation is claimed, and Schanuel remains untouched.

### `toHypothesesX.weil`: Kudla-Siegel-Weil boundary (2026-11-24)

`Divisibility/KudlaSiegelWeil` adds 822 fully read, placeholder-clean lines. The manifest now records
58 pending-uniqueness files with 12,227 lines; the conservative unique subtotal remains 21,269.

The first half contains a genuine algebraic-number-theory proof chain. It derives a square root of
two from the two-power cyclotomic tower, places it in the maximal real subfield and its integer ring,
rules out small residue norm at primes avoiding two, analyzes conjugation on primes above the real
subfield, handles conductor, ramified, and split-quadratic cases, and proves the host-level
`InertPlaceConditions`. These arguments combine fixed-field descent, primitive roots, ideal norms,
lying-over, decomposition behavior, and valuation normalization.

The second half is a large conditional interface. `LocW`, `LocP`, `Pin`, `Sett`, local small-theta
maps, orbit valuation factors, nonzero Kudla constants, standard normalization, and archimedean
matching are structure fields or proposition definitions. No top-level theorem there constructs
these witnesses. Thus the file proves a necessary arithmetic host condition but not the advertised
global Kudla-Siegel-Weil package. Several Frobenius/discriminant and generated-lemma imports still
need exact reconciliation. `weil`, `sw`, and `udbl` remain `M`; unresolved counts stay 26/31, no
local Lean compilation is claimed, and Schanuel remains untouched.

### `toHypothesesX.weil`: smallest residual imports (2026-11-24)

Ten residual imports, 436 nonempty lines, are fully read and placeholder-clean. Exact prior-ledger
evidence reclassifies five of them (229 lines) as reused: `DataLevelD`, `StatementB`,
`HermitianLattices.DefsCS`, `GapAtLeast`, and `ParConsts`. The other five remain pending uniqueness.
The manifest now records 28 reused files/4,646 lines and 63 pending files/12,434 lines; confirmed-new
and conservative unique totals remain 3 files/487 lines and 21,269 lines.

The mathematical content is sharply mixed. The generated `GeneralBFactRightVariant` proves by strong
induction that a prime ideal containing a nonzero natural number contains one of its prime divisors.
`ConjReal` constructs the complex-conjugation automorphism from the explicit Galois model and proves
the host field is CM. `SymGramPosSemidef` exposes already established Fock-Hermitian and dual-lattice
theorems. `ExampleRanksRankComplement` checks a concrete rank package. The remaining small modules
are definitions, large structures, or proposition interfaces rather than new analytic proofs.

The closure audit still has larger residual imports, so the completion gate remains closed. `weil`,
`sw`, and `udbl` remain `M`; unresolved counts stay 26/31, no local Lean compilation is claimed, and
Schanuel remains untouched.

### `toHypothesesX.weil`: adelic approximation and Frobenius suppliers (2026-11-24)

Six more residual imports, 748 nonempty lines, are fully read and placeholder-clean. Prior-ledger
evidence marks `DataLevel`, `DataSpaces`, and `AdelstabL` as reused. The manifest now records 31
reused files/5,031 lines and 66 pending files/12,797 lines; confirmed-new and conservative unique
totals remain 3 files/487 lines and 21,269 lines.

`DataLevel` and `DataSpaces` chiefly define the full column-level and Hermitian-space contracts.
`StatementC` constructs lattice spans, local/global level subgroups, and evaluation maps, but leaves
finiteness, splitting, and definiteness as proposition interfaces. In contrast, `AdelstabL` proves
uniform upper/lower denominator control and derives finiteness of adelic lattice stabilizers;
`CsGlobApprox` glues local approximations at finitely many bad places into a global integral-adele
approximation; and `FrobMulInertia` proves Frobenius stability under inertia and transports the
explicit Frobenius description down the field tower.

The transferable pattern is finite-obstruction localization: identify the finite bad-place set,
solve local valuation constraints there, glue once globally, and discharge all good places by an
integrality invariant. Larger residual imports remain, so `weil`, `sw`, and `udbl` stay `M`;
unresolved counts remain 26/31, no local Lean compilation is claimed, and Schanuel remains untouched.

### `toHypothesesX.weil`: standard form, self-dual measure, and discriminant layer (2026-11-24)

Three further imports, 835 nonempty lines, are fully read and placeholder-clean. Exact earlier
closure records classify `GenusMassVolumes` and `DiscrB` (537 lines) as reused; `Stdform` remains
pending uniqueness. The manifest now records 33 reused files/5,568 lines and 67 pending
files/13,095 lines. Confirmed-new and conservative unique totals remain 3 files/487 lines and
21,269 lines.

`Stdform` transfers positivity from real vectors through complex decomposition and then through a
dense embedding into a closed semidefinite cone; diagonalization converts this topological sign
control into an exact signature statement and proves definiteness of the standard signed Hermitian
forms. `GenusMassVolumes` proves uniqueness of a self-dual Haar measure by comparing two Haar
measures by a positive scalar and using one nonzero Fourier test to force its square, hence the
scalar itself, to one; most remaining mass and volume assertions are specification contracts.
`DiscrB` combines coprimality and linear disjointness with compositum discriminant formulas to
derive the host fields' discriminants and root-discriminants modularly.

The transferable pattern is a three-stage rigidity argument: extend an invariant across a dense
map using closedness, reduce it to finite signature data, and fix residual normalization by one
nonvanishing test. Four known residual imports and any dependencies they expose remain, so `weil`,
`sw`, and `udbl` stay `M`; unresolved counts remain 26/31, no local Lean compilation is claimed,
and Schanuel remains untouched.

### `toHypothesesX.weil`: real cyclotomic, adelic level, and Frobenius decomposition layer (2026-11-24)

The four remaining known residual imports, 1,654 nonempty lines, are fully read and
placeholder-clean; none has an exact earlier ledger match, so all remain pending uniqueness. The
manifest now records 33 reused files/5,568 lines and 71 pending files/14,749 lines. Confirmed-new
and conservative unique totals remain 3 files/487 lines and 21,269 lines.

`RealCyclotomicSubfield` proves that adjoining a primitive `2^(e+2)`-th root over its real trace is
quadratic, computes the real subfield degree, identifies it with the maximal real subfield, and
constructs the complementary CM type. `DiscriminantRealSubfield` computes the relative different
norm as four and combines the tower formula with total reality to obtain the exact positive
discriminant. `Levelaf` passes from local denominators to one finite-adelic denominator, proves a
finite residue representative theorem, lifts it through the tensor-integral order, and embeds a
principal congruence subgroup into the required conjugate level with nonzero relative index.
`Decomp` proves that a residue-field stabilizer is inertia times a Frobenius power, transports this
normal form through the host tower, treats the primes `2`, `q`, and `d` separately, and excludes
complex conjugation by explicit congruences.

Three reusable paradigms emerge: compute global discriminants recursively from a small relative
different; compress infinitely many local integrality constraints to finitely many bad places and
one common denominator; and replace a stabilizer-membership problem by an inertia/Frobenius normal
form plus a finite congruence calculation. The exact recursive import closure must now be rerun to
detect dependencies exposed by these files. Until that reconciliation is complete, `weil`, `sw`,
and `udbl` remain `M`; unresolved counts remain 26/31, no local Lean compilation is claimed, and
Schanuel remains untouched.

### `toHypothesesX.weil`: recursive source-boundary reconciliation (2026-11-24)

The rerun exposed three unrecorded direct suppliers: the 69-line proposition vocabulary
`DiscrMaximalRealCyclotomic`, the 74-line standard-lattice stabilizer proof `Stabstd`, and the
363-line Frobenius host-field `Galois` construction. All are fully read and placeholder-clean and
remain pending uniqueness. `GlintPrincRelIndexNeZero` and its Mathlib-only `ExistsNear` leaf have
exact earlier body-level audits and are recorded as reused. The manifest therefore contains 35
reused files/5,843 lines and 74 pending files/15,255 lines; confirmed-new and conservative unique
totals remain 3 files/487 lines and 21,269 lines.

The first file is purely a family of proposition contracts. `Stabstd` proves that stabilizing the
standard lattice is equivalent to having both a matrix and its inverse over the integral subring.
`Galois` proves the root-of-unity trace dichotomy, constructs the order-two inversion automorphism,
identifies the host field as its fixed field, obtains its degree and Galois property, and builds the
explicit host Galois map. Its only nontrivial project import below `Statement` is the already closed
`TowerFieldFoundations` branch.

Every project import exposed by the current `weil` manifest now lands either in the manifest or in
an explicitly closed earlier source branch. This closes source accounting for that frontier, not
the proposition interfaces it consumes and not a compiled verification. The RH audit therefore
continues with `sw` and `udbl`; `weil`, `sw`, and `udbl` remain `M`, unresolved counts remain 26/31,
no local Lean compilation is claimed, and Schanuel remains untouched.

## `toHypothesesX.sw` and `toHypothesesX.udbl`: exact assignment roots

`published_results_analytic` assigns the two remaining analytic fields as follows:

- `sw` is `UpperTheory.Lit.Sw47.weilUnitary`, obtained by applying
  `weilSiegelFormulaUnitary_of_two` to the proved theta-convergence theorem and the proved global
  Weil--Siegel formula;
- `udbl` is `GlobalTheory.UnramDoublingProof.unramifiedDoublingGL`, an explicit local proof using
  Cartan cells, Satake/zonal data, convergent Hecke series, double-coset regrouping, and normalized
  Haar integration.

The apparent `OpenLiteratureStatements` argument is unused in these two wrapper theorems, so this
layer does not inject either proposition as an assumption.  The first 24-file / 2,831-line batch and
its hashes are in `RH-LEAN-SW-UDBL-RECONCILIATION.md`; its source placeholder scan is clean.  Exact
supplier reconciliation is not finished, especially below the global Weil--Siegel and Hecke-series
coset formulas.  Consequently both fields and the enclosing package remain `M`, unresolved counts
stay 26/31, no local Lean compilation is claimed, and the Schanuel phase remains closed.

The direct supplier audit now reaches the Siegel-cone convergence proof, the global
Weil--Siegel assembly through `SiegelDeg`, and the Hermite-index evaluation of the local Hecke
series.  The tracked batch is 30 files / 3,415 nonempty lines with a clean source-risk scan.  The
represented/nonrepresented rank-coefficient suppliers beneath `SiegelDeg` and the remaining
global big-cell suppliers are still active, so neither field is promoted to `A` yet.

The represented/nonrepresented rank split beneath `SiegelDeg` is now read through its first
local-global layer.  In particular, the nonrepresented Fourier-vanishing branch and the represented
finite-rank induction, frame-measure formula, and Euler-product limit have concrete implementations.
The active manifest is now 66 files / 6,546 nonempty lines, with no source-risk hits.  Descendants of
the local orbital-integral identities and the other global big-cell chapters remain to reconcile;
statuses and unresolved counts are unchanged.

For `udbl`, the published proposition itself has now been unfolded: it assumes normalized Haar
measure, a `HasSatake` witness, and a normalized zonal function, and proves convergence plus the
two-`L`-factor integral formula on a right half-plane.  The implementation's direct named calls are
all reconciled to fully read files.  This closes the direct source chain, not recursive uniqueness
or local Lean verification.

The first `sw` big-cell supplier layer is now included: orbit reindexing, absolute sum/integral
exchange, pullback preservation, covolume-one Hermitian measure, and the determinant-zero split
between nondegenerate and degenerate coefficients.  Named Poisson, Eisenstein-cell, coefficient,
and height-growth suppliers remain to be reconciled.

The Eisenstein-cell assembly is now expanded through Bruhat representatives, rational points,
parabolic invariance, generator-based covariance and theta invariance, character orthogonality,
and second-term unfolding.  The exact manifest is 76 files / 7,395 nonempty lines, still with zero
scanned source-risk hits.  Their deeper statement suppliers remain active.

Bruhat representative existence/uniqueness is now also reconciled through explicit row-span
transfer matrices and a constructed Hermitian block solution.  The manifest is 79 files / 7,630
nonempty lines; deeper analytic suppliers remain active.

Theta invariance is now reconciled through Levi reindexing, rational-character triviality,
compact-quotient Poisson summation for Weyl, and generation of the rational unitary group.  The
manifest is 83 files / 7,987 nonempty lines; deeper self-duality and majorant suppliers remain.

`PoissonHermMain` is now expanded through dominated continuity, uniform height bounds, Hermitian
Poisson summation, and multidirectional Fourier decay of its coefficients.  The manifest is 87
files / 8,681 nonempty lines with zero scanned source-risk hits; recursive analytic suppliers and
local Lean verification remain open.

The Fourier-decay subchain is now explicit through dominated parameter differentiation,
one-parameter Fourier transport, temperate multipliers, finite frequency separation, uniform
finite-adelic periods, and lattice comparison.  The manifest is 96 files / 9,498 nonempty lines
with zero scanned source-risk hits; recursive self-duality and remaining global suppliers stay open.

The rational adelic matrix self-duality input is now explicit through trace-dual reconstruction,
strong approximation, local character nontriviality, and adelic-character classification.  The
manifest is 99 files / 9,852 nonempty lines with zero scanned source-risk hits; remaining global
suppliers and local Lean verification stay open.

The abstract Poisson engine is now reconciled through Stone--Weierstrass completeness of the
character algebra and coefficientwise identification of periodization with an absolutely convergent
Fourier series.  The manifest is 101 files / 10,261 nonempty lines with zero scanned source-risk
hits; remaining global suppliers and local compilation stay open.

The nondegenerate frame-to-theta interface is now reconciled through explicit Schwartz--Bruhat
publication, the full-rank Gram-fiber equivalence, Tonelli/dominated sum interchange, quotient Haar
normalization, and transport of the Hermitian integral to the controlled Poisson-periodization
function.  The manifest is 104 files / 10,635 nonempty lines with zero scanned source-risk hits;
the self-dual measure construction and pure identity beneath it remain active.

The self-dual measure construction and pure-identity assembly are now reconciled: explicit additive
homeomorphisms transport Fourier self-duality, a half-trace annihilator argument normalizes the
Hermitian measure, normalized local test families converge through dominated convergence, and
Euler-product tails plus finite Schwartz--Bruhat factorization yield the general coefficient
identity.  The manifest is 106 files / 11,256 nonempty lines with zero scanned source-risk hits.
Its named local-volume, Euler-product, and unfolding implementations remain active; `sw` is not
promoted and the Schanuel phase remains closed.

The first eight direct suppliers under that assembly are now read: rank induction for the
small-target Siegel--Weil measure, a quantitative Euler-tail bound, an explicit restricted-measure
Euler decomposition, and the associated continuity, local-finiteness, integrability, and
factorization adapters.  The manifest is 114 files / 11,562 nonempty lines with zero scanned
source-risk hits.  Their recursive suppliers remain active, so statuses and the phase gate are
unchanged.

The majorant identity and the complete current Mahler compactness implementation are now
reconciled.  Its closed-bounded continuous component and finite reduced-lattice-type component are
both explicit, but four imported normal-form/reduction suppliers remain open.  The manifest is
366 files / 43,169 nonempty lines with zero scanned source-risk hits; package status is unchanged.

The pullback, theta-generator, and nonzero-locus glue modules are now classified as definition and
structure layers.  They add no hidden proof of the geometric conditions they package.  The
manifest is 264 files / 34,535 nonempty lines with zero scanned source-risk hits.  Strict-Hensel,
abelian-scheme, and cubical foundations remain open; status is unchanged.

The strict-Hensel, abelian/semiabelian, and first cubical layers are now classified.  Low-level
cubical constructions and map identities are proved, while the named preservation/base-change
packages remain proposition interfaces.  The manifest is 268 files / 34,908 nonempty lines with
zero scanned source-risk hits.  A split-torus import remains; status is unchanged.

The split-torus descendant is now reconciled through its Mathlib boundary.  The manifest is 269
files / 34,949 nonempty lines with zero scanned source-risk hits.  This closes the recursive
project subtree beneath the five direct suppliers of the large local-lattice consumer; the wider
`sw` package and RH gate remain active.

The shared host/moduli and thickening-transition foundations are now classified.  Most content is
structured data or proposition interfaces; the nilpotent-thickening transition identity is proved
directly and used to define the next structural map.  The manifest is 261 files / 34,409 nonempty
lines with zero scanned source-risk hits.  Three deeper imports remain open, so no status changes.

The canonical residue-field identification `O_F / p = k_v` is now reconciled, including
surjectivity, kernel, finiteness, and norm cardinality.  The manifest is 193 files / 22,704
nonempty lines with zero scanned source-risk hits.  The older explicitly invoked finiteness proof's
approximation lemma remains active, so no package status changes.

The Schur-coordinate foundation of the pending block-fiber package is now reconciled.  The
coordinates reconstruct the full Gram matrix, preserve nondegeneracy on an open set, and reduce at
standard block targets to the normalized pushforward product of the rank-one and old fibers.  The
manifest is 197 files / 23,108 nonempty lines with zero scanned source-risk hits.  The remaining
measure and uniqueness layers keep `sw` and the RH phase gate unchanged.

The constructed block-fiber measure is now reconciled through support, its explicit product
integral, s-finite-kernel Tonelli, and compact-support integrability.  The manifest is 201 files /
23,565 nonempty lines with zero scanned source-risk hits.  Ambient pushforward and pointwise
uniqueness remain active, so `sw` and the RH gate are unchanged.

The ambient and candidate-fiber integral calculations now both close to the same `Mid` expression:
one via leading-vector/lower-rank unfolding, the other via Hermitian block coordinates and Schur
shear with exact normalization cancellation.  The manifest is 205 files / 24,312 nonempty lines
with zero scanned source-risk hits.  Only uniqueness and the final adapter remain in this package;
the phase gate stays closed.

The full `GramFiberConsProduct*` implementation is now reconciled.  Dominated convergence supplies
continuous target dependence, so the constructed family satisfies support, disintegration, and
continuous-test axioms and has the exact standard-block pushforward-product value.  The manifest is
208 files / 24,647 nonempty lines with zero scanned source-risk hits.  Newly exposed square-root,
rank-one extension, and joint-continuity suppliers remain active; the RH gate stays closed.

The immediate square-root, rank-one modulus, and joint-continuity suppliers are now reconciled.
They reduce respectively to the local unit-square open embedding, general `GL(1)` fiber
equivariance with Haar cancellation, and compact-uniform fiber bounds.  The manifest is 211 files /
24,930 nonempty lines with zero scanned source-risk hits.  Their general equivariance/modulus/bound
suppliers remain active, so package status and the RH phase gate are unchanged.

The modulus/boundedness/density boundary is now reconciled.  Haar uniqueness plus local regularity
constructs the continuous action modulus; the tuple/base Jacobian quotient gives fiber scaling;
bump exhaustion gives measurable fiber masses and compact-uniform bounds; and graph support with
local cutoffs upgrades the disintegration identity to a continuous complex density.  The manifest
is 215 files / 25,628 nonempty lines with zero scanned source-risk hits.  General Gram-fiber
equivariance and the right-action identities remain active, so `sw` is not promoted and the RH
completion gate remains closed.

The next three analytic suppliers are reconciled: Fubini is licensed by an explicit product-space
integrability proof, truncation removal uses almost-all-place lattice membership plus dominated
convergence, and local Gram-fiber masses arise as normalized shrinking-neighborhood limits from a
fiber-family disintegration.  The manifest is 117 files / 12,006 nonempty lines with zero scanned
source-risk hits; the remaining global Euler and archimedean fiber suppliers stay open.

All direct `PureIdentity` suppliers are now reconciled.  The adelic and Hermitian measures are
identified through coordinate self-duality and Euler products; the approximate identity has proved
support, positivity, inversion, bounds, and convergence; and the archimedean Gram-fiber formula is
derived from a local orbit section and uniform Schwartz domination, including the zero-measure
branch.  The manifest is 121 files / 13,438 nonempty lines with zero scanned source-risk hits.
Recursive suppliers newly exposed at these layers remain active; `sw` is unchanged and Schanuel
remains behind the RH completion gate.

The first recursive layer under the archimedean formula is also reconciled: local square roots,
uniform lower norm bounds, common Schwartz domination, nonzero compact bumps, and the scalar
pushforward law for Gram fibers all have concrete proofs.  The manifest is 126 files / 13,807
nonempty lines with zero scanned source-risk hits.  Coordinate and approximate-identity descendants
remain open; package status and the phase gate are unchanged.

The Hermitian coordinate descendants are now source-exact: topology, base change, pairing,
nondegeneracy, and measure preservation are all proved in coordinates, without an implicit
Jacobian.  The manifest is 131 files / 14,144 nonempty lines with zero scanned source-risk hits;
matrix-invariance and product-approximation descendants remain active.

The immediate matrix and product descendants are now reconciled through fundamental-domain measure
invariance, a finite bad-place construction, coordinatewise Fourier inversion, and finite-product
support shrinking.  The manifest is 137 files / 14,447 nonempty lines with zero scanned source-risk
hits.  A thin test-function adapter still exposes a deeper supplier, and broader recursive closure
remains active.

The test-function adapter is now reconciled through a direct clopen/compact proof for finite-adele
boxes in the restricted product.  The manifest is 138 files / 14,543 nonempty lines with zero
scanned source-risk hits.  Broader recursive closure and the RH phase gate remain active.

The algebraic and rank-zero base of the Siegel--Weil measure induction is now reconciled, including
explicit scalar representation, anisotropic line splitting, complementary nondegeneracy, and block
Gram formulas.  The manifest is 142 files / 14,911 nonempty lines with zero scanned source-risk
hits; congruence transport and block-extension measures remain active.

Both block-extension branches of the measure induction are now reconciled, including local density
products, cancellation of Haar normalization constants, the matching global theta decomposition,
and propagation of zero fibers in the nonrepresented case.  The manifest is 144 files / 15,234
nonempty lines with zero scanned source-risk hits; congruence transport and deeper descendants stay
active.

The recursive audit has now reached the nonzero local quadratic-density bound.  Primitive and
uniformizer-divisible vectors are separated, the latter reduce target valuation with exact factor
`q^(2-2*M)`, and strong induction closes the error at `2/q^(M-1)`.  The current manifest is 184
files / 21,223 nonempty lines with zero scanned source-risk hits.  The primitive near-one density
and finite-field point-count suppliers remain active, so the `sw` field and RH phase gate are not
yet promoted.

The primitive near-one layer is also reconciled: primitive lattice vectors split into nonzero
residue classes, compatible classes have a common exact volume, and the finite-field count plus the
single possible zero class gives the stated two-term error.  The current manifest is 185 files /
21,511 nonempty lines with zero scanned source-risk hits.  The class-volume and finite-field count
implementations remain active, so package status is unchanged.

The two quantitative suppliers below that layer are now reconciled.  The residue-class volume is
obtained by a unit-slope one-coordinate substitution and Fubini, while additive-character
orthogonality and even-dimensional Gauss sums prove the finite-field point-count error.  The
manifest is 187 files / 21,964 nonempty lines with zero scanned source-risk hits.  The local
quadratic-substitution invariance remains an active descendant, so `sw` is not yet promoted.

The unit-slope substitution and local-field/Haar foundations are now reconciled.  Exact valuation
isometry, Newton approximation, equality on valuative balls, and measure uniqueness establish the
quadratic substitution law; local inverse theory supplies the topology, while standard Haar
normalization supplies `q^-1` ball volume and uniformizer scaling.  The manifest is 190 files /
22,382 nonempty lines with zero scanned source-risk hits.  Residue-box volume and general Haar
transport remain active descendants, so the phase gate stays closed.

Haar transport uniqueness and residue-box volume are now reconciled.  One compact-open mass fixes
the Haar scalar, while finite disjoint residue-class translation proves the box-volume formula.
The manifest is 192 files / 22,596 nonempty lines with zero scanned source-risk hits.  Residue-field
finiteness and cardinality remain active arithmetic descendants; `sw` and the phase gate are
unchanged.

The general right-equivariance supplier is now reconciled.  Direct Gram/right-action algebra feeds
an explicit transport of the fiber family, and rescaled-fiber uniqueness gives the precise ambient
versus base Haar-modulus quotient.  The manifest is 217 files / 25,863 nonempty lines with zero
scanned source-risk hits.  This closes that named supplier but does not promote `sw`; broader
invariance/transitivity descendants and the RH completion gate remain active.

The Gram-fiber invariance/density adapters are now reconciled.  Closed-subgroup topology and a
norm-one determinant calculation establish Haar preservation of the unitary action; transporting
the disintegration and applying uniqueness gives pointwise fiber invariance.  The manifest is 221
files / 26,124 nonempty lines with zero scanned source-risk hits.  Three lower Haar/algebra
suppliers remain active, so neither `sw` nor the RH completion gate is promoted.

The tensor-involution and Haar-modulus foundations are now reconciled.  CM tensor coordinates give
the needed algebraic instances, conjugation plus norm one kills the one-dimensional Haar modulus,
and matrix action is reduced to transvections and a determinant-controlled diagonal.  The manifest
is 224 files / 26,444 nonempty lines with zero scanned source-risk hits.  The two elementary-matrix
suppliers remain active; package status and the RH gate are unchanged.

The elementary-matrix suppliers are now reconciled.  Artinian-product coordinates lift fieldwise
transvection/diagonal factorizations, and a skew-product translation argument proves Haar
invariance under each transvection.  The manifest is 226 files / 26,627 nonempty lines with zero
scanned source-risk hits.  This closes the unitary-invariance dependency branch, but `sw` and the
overall RH completion gate remain unchanged.

The local-positivity/orbit-section branch is now reconciled.  A zero fiber mass on a meeting open
set would propagate locally by congruence equivariance and contradict ambient Haar positivity.
The congruence section is constructed from triangular coordinates and a locally open square map,
then moved from a diagonal form by conjugation.  The manifest is 229 files / 27,142 nonempty lines
with zero scanned source-risk hits.  The diagonalization and open-chart suppliers remain active;
`sw` and the RH completion gate are unchanged.

The Hermitian `LDL*` open chart is now reconciled.  Recursive leading-block extraction plus an
explicit Schur shear proves the coordinate map is an open embedding, and fixed diagonal entries
are descended to base-ring units in the local adapter.  The manifest is 231 files / 27,494
nonempty lines with zero scanned source-risk hits.  The two general Hermitian algebra suppliers
remain active, so package status and the RH gate are unchanged.

The general Hermitian algebra layer is now reconciled.  Polarization rules out total isotropy over
each residue field, finite CRT patching produces a unit self-pairing, and Schur elimination plus
induction gives diagonalization.  The manifest is 233 files / 27,831 nonempty lines with zero
scanned source-risk hits.  Semilocal unimodular-column completion remains active; `sw` and the RH
completion gate are unchanged.

Semilocal column completion is now reconciled.  CRT produces a unit row combination of the given
unimodular column, and an explicit triangular factorization completes it to an invertible matrix.
The manifest is 234 files / 27,929 nonempty lines with zero scanned source-risk hits.  This closes
the orbit-section branch, but `sw` and the overall RH completion gate remain unchanged.

The alternative residue-field/idele approximation branch is now reconciled at file level.  Local
valuation bounds are converted to integral representatives, finite-place CRT gives simultaneous
approximation, and finite ideles uniquely encode quotient linear maps.  The manifest is 237 files /
29,588 nonempty lines with zero scanned source-risk hits.  The large consumer has five additional
project imports still awaiting exact audit; `sw` and the RH completion gate remain unchanged.

Three of those five direct suppliers are now reconciled at file level.  The norm local-to-global
statement is exposed honestly as the explicit hypothesis `HasseNormSt` (with only the
square-discriminant case constructed in that file), rather than entering as an axiom.  Local
Hermitian shear diagonalization, residue-field quadratic universality, and Hensel lifting give the
transpose--map factorization.  The trace-pairing branch computes the trace dual exactly from the
Hermitian dual and the different ideal, so perfectness can be transferred without a dimension or
cardinality shortcut.  The manifest is 240 files / 30,304 nonempty lines with zero scanned
source-risk hits.  Their newly exposed imports and the two remaining direct suppliers are still
active; neither `sw` nor the RH completion gate is promoted.

The last two direct suppliers of the 876-line consumer are now reconciled.  One builds a
nonarchimedean analytic realization of any discrete valuation ring with freely chosen
normalization, including completion/algebraic-closure and `p`-adic compatibility.  The other proves
that a global Dedekind lattice is the intersection of all height-one localizations, that almost
everywhere standard local families glue back uniquely, and that local lattices are order-isomorphic
to completed lattices.  The manifest is 242 files / 31,344 nonempty lines with zero scanned
source-risk hits.  Direct-import coverage of the large consumer is complete, while recursive
imports exposed by those five suppliers remain active; `sw` and the RH completion gate are not yet
promoted.

The first recursive layer below those suppliers is partly closed.  Finite-field binary forms are
shown universal by a characteristic split; adic completion maps are assembled from compatible
power-quotient maps; and rank-two formally unramified local algebras receive a unique nontrivial
involution whose different is a unit, fixed ring is the base, and trace is surjective.  These are
exactly the algebraic inputs used by the local Hensel norm factorization.  The manifest is 245
files / 31,791 nonempty lines with zero scanned source-risk hits.  Other newly exposed recursive
imports remain active, so package status and the RH gate are unchanged.

The CM norm-coordinate layer is now reconciled with an explicit conditional boundary.  Landherr
and Hasse norm principles are proposition parameters; all basis, determinant, quadratic norm,
tensor norm, and positive infinite-place constructions are proved directly, while only the final
local-to-global norm step consumes `HasseNorm`.  The manifest is 246 files / 32,114 nonempty lines
with zero scanned source-risk hits.  Its signature dependency and the remaining recursive branches
stay active, so `sw` and the RH completion gate are unchanged.

Four reciprocity-level files are now reconciled.  Two are definition/data interfaces for signature
and holomorphic-period geometry; one explicitly states several analytic conjectural packages as
`Prop` without proving them; and the trace-form file genuinely proves Hermitian and trace-pairing
separation lemmas.  The manifest is 250 files / 32,551 nonempty lines with zero scanned source-risk
hits.  Their deeper imports and the saturation foundation remain active, so neither `sw` nor the
RH completion gate is promoted.

The saturation denominator branch is now reconciled through its Mathlib boundary.  Quotient
torsion defines an idempotent saturation closure, localization is proved compatible with it, and
one common denominator exactly characterizes membership in a localized span.  Fraction-field
order isomorphisms then identify saturated lattices with linear subspaces.  The manifest is 251
files / 33,411 nonempty lines with zero scanned source-risk hits.  This branch is closed; geometric
reciprocity imports remain active, so package status and the RH gate are unchanged.

The next geometric layer is classified: the common-denominator lemma is proved directly, while
the Siegel, theta-uniformization, and fundamental-domain files primarily define structured
assumption packages rather than prove the named global statements.  The manifest is 255 files /
33,797 nonempty lines with zero scanned source-risk hits.  Their recursive imports remain active;
no package or phase-gate promotion follows from merely naming these proposition interfaces.

The model, Lie, moderate-coefficient, and covering-radius layers are now classified.  They provide
precise data structures and named proposition packages, but the main analytic/geometric statements
are not proved in those files.  The manifest is 259 files / 34,112 nonempty lines with zero scanned
source-risk hits.  Two deeper project imports remain exposed; package status and the RH gate are
unchanged.

The frequently shared Euler/fibre coordinate imports are now reconciled.  Eventual local
standardness, Euler multiplication, and the recursive Schur stage remain explicit hypotheses in
their defining packages, whereas tensor-coordinate local compactness and Hermitian base-change
lemmas are proved in source.  Two final-name statement files are transparent adapters to those
proofs.  The manifest is 275 files / 35,361 nonempty lines with zero scanned source-risk hits.
Neither the `sw` field nor the overall RH package is promoted by this local closure.

The coordinate-Haar descendant is now proved down to an explicit additive homeomorphism and Haar
pullback.  Its neighboring theta coefficient module only defines the relevant integrals, while the
unitary Siegel--Weil convergence module declares the full finite-volume/local-density proposition
without proving it there.  The manifest is 278 files / 35,669 nonempty lines with zero scanned
source-risk hits.  This sharpens the conditional boundary but does not promote `sw` or RH.

The base unitary/Hermitian/Adele definitions and the next big-cell layer are now classified.  Four
central big-cell conclusions remain explicit proposition interfaces, while pure-product
Schwartz--Bruhat membership and normalized Haar fundamental-domain existence are actual proofs.
The manifest is 281 files / 36,026 nonempty lines with zero scanned source-risk hits.  Their orbit
and finite-volume inputs remain to be reconciled, so package status and the RH gate are unchanged.

The first orbit/finite-volume descendants are now reconciled.  The orbit theorem names remain
proposition interfaces, while real-coordinate reduction, discreteness of the rational unitary
subgroup, fundamental-domain existence, and the finite-cover volume estimate are proved.  The
finite-cover construction still delegates its lattice stabilizer, finite class set, and real
covolume inputs.  The manifest is 285 files / 36,408 nonempty lines with zero scanned source-risk
hits; no final-field or RH status is promoted.

The adelic splitting, lattice-translation reconstruction, semisimple tensor, and restricted-product
topology inputs are now reconciled.  The three compact-stabilizer/class-set/real-covolume statement
files are transparent adapters rather than implementations, and one named unitary subgroup
topology theorem remains beneath the local compactness assembly.  The manifest is 292 files /
36,845 nonempty lines with zero scanned source-risk hits.  Package status and the RH gate remain
unchanged.

The implementations behind all three finite-volume adapters are now reconciled.  Openness and
compactness of the completed-lattice stabilizer, finiteness of adelic unitary classes, and the
definite/mixed-signature finite-covolume split are proved at this layer.  Their finite lattice-class
and drift/transport suppliers remain recursive obligations.  The manifest is 295 files / 37,469
nonempty lines with zero scanned source-risk hits; no final package field is promoted.

The first finite-unitary-class and denominator descendants are now reconciled.  Their constructive
content includes sesquilinear conversion, uniform scalar clearing, open completed lattices, compact
adelic representatives, and integral Hermitian denominators.  The finite lattice-representative,
scalar neighborhood, and Landherr suppliers remain below this layer.  The manifest is 300 files /
37,867 nonempty lines with zero scanned source-risk hits; package status is unchanged.

The mixed-signature frame-bound and transport implementations are now reconciled.  Uniform frame
bounds arise from finite integral basis types and lattice-preserving unitary transfers, while a
CM-type tensor equivalence transports finite-measure covers to the infinite adelic unitary group.
Reduced-Gram and weighted-drift inputs remain recursive obligations.  The manifest is 303 files /
38,657 nonempty lines with zero scanned source-risk hits; no package field is promoted.

The finite Hermitian representative theorem and weighted real-unitary drift construction are now
reconciled.  The former reduces to a finite torsion quotient plus finite orthogonal lengths; the
latter combines invariant subspace heights, endpoint lower bounds, and closed-form Gram generators
into a strict averaged drift inequality.  Their deeper height and orthogonal-length inputs remain
open.  The manifest is 305 files / 39,157 nonempty lines with zero scanned source-risk hits; package
status is unchanged.

The isotropic coefficient, orthogonal-chart control, and Schwarz-ball proposition packages now have
reconciled implementations.  The manifest is 442 files / 54,030 nonempty lines with zero scanned
source-risk hits.  Their remaining majorant and geometric suppliers stay open; package status is unchanged.

The local-chart majorant comparison is now reconciled at its main inequality layer through signed
orthonormal coordinates and block operator-norm control.  The manifest is 444 files / 54,221 nonempty
lines with zero scanned source-risk hits.  One coordinate supplier remains; package status is unchanged.

The orthogonal-chart norm-control dependency branch is now closed through explicit signed Hermitian
coordinates and the positive-projection Gram system.  The manifest is 445 files / 54,399 nonempty lines
with zero scanned source-risk hits.  Short-vector and unipotent packages remain open; no field is promoted.

The orthonormal short-vector package is now reconciled at its assembly layer through quotient Hermitian
reduction, a unitary eigenframe, and isotropic-plane-fixing local correction.  The manifest is 446 files /
54,554 nonempty lines with zero scanned source-risk hits.  Four suppliers remain open; package status is unchanged.

The signed eigenframe, isotropic-plane graph-chart, and field-dimension suppliers are now reconciled.
The manifest is 449 files / 54,869 nonempty lines with zero scanned source-risk hits.  Their matrix
suppliers and the reduced-lattice core remain open; package status is unchanged.

The reduced-lattice short-bound core is now reconciled at its assembly layer through quotient reduction
and controlled lattice lifting.  The manifest is 450 files / 55,149 nonempty lines with zero scanned
source-risk hits.  Its arithmetic and eigenframe matrix suppliers remain open; package status is unchanged.

The flow-coefficient norm-bound dependency branch is now closed through same-flag majorant invariance and
the finite weighted telescoping inequality.  The manifest is 426 files / 52,223 nonempty lines with zero
scanned source-risk hits.  Other package dependencies remain open; no field is promoted.

The orthogonal-frame and same-flag translation proofs are now reconciled, including Borel-domain
preservation and exact weight cancellation.  The manifest is 428 files / 52,580 nonempty lines with zero
scanned source-risk hits.  Three recursive suppliers remain open; package status is unchanged.

The local sign-cancellation, pivot-log, and triangular normalization proofs are now reconciled.  The
manifest is 431 files / 53,049 nonempty lines with zero scanned source-risk hits.  Three elementary
linear-algebra suppliers remain open; package status is unchanged.

The positive-remainder, pivot-sign, and triangular-elimination suppliers are now reconciled.  The
manifest is 434 files / 53,294 nonempty lines with zero scanned source-risk hits.  Three lower block-
coordinate suppliers remain open; package status is unchanged.

The explicit lower-block Gram formula, signed quadratic decomposition, and triangular minor-conjugation
law are now reconciled.  The manifest is 437 files / 53,669 nonempty lines with zero scanned source-risk
hits.  Two shared suppliers remain open; package status is unchanged.

The orthogonal-chart linear-algebra dependency branch is now reconciled through the operator-norm bound.
The terminal coefficient-splitting file only declares several proposition packages.  The manifest is
439 files / 53,840 nonempty lines with zero scanned source-risk hits.  Their implementations remain open;
package status is unchanged.

Finite orthogonal lengths and the two drift-function assembly layers are now reconciled.  Their
constructive content is an orthogonal-complement induction, a lower-semicontinuous weighted-height
drift on frames, and its measurable transport to the real unitary group.  The closed-form Gram
node merely joins deeper determinant and rotation results, which remain open together with the
short-vector and height primitives.  The manifest is 310 files / 39,656 nonempty lines with zero
scanned source-risk hits; no package field is promoted.

The uniform-log-to-negative-power contraction and finite irreducible rotation constructions are
now reconciled.  They supply actual compact-minimum and explicit-generator arguments rather than
adapters, but still consume pointwise log positivity, determinant inequalities, and height
primitives.  The manifest is 315 files / 40,140 nonempty lines with zero scanned source-risk hits;
package status is unchanged.

The determinant core beneath uniform drift is now reconciled: semidefinite determinant
monotonicity, Gram--Cauchy--Schwarz with equality rigidity, pointwise strict logarithmic growth,
and Koteljanskii submodularity all have explicit proofs at this layer.  Distortion and height
inputs remain.  The manifest is 319 files / 40,545 nonempty lines with zero scanned source-risk
hits; no package field is promoted.

The Gram distortion bound, height submodularity assembly, and height negative-power contraction
are now reconciled.  Their remaining dependencies are the actual lattice-height formula,
positivity/properness, adapted bases, and relative-index arithmetic.  The manifest is 322 files /
40,724 nonempty lines with zero scanned source-risk hits; package status is unchanged.

The lattice-height construction, positive lower bound, exact frame-component update, and endpoint
bound are now reconciled together with their transparent statement adapters.  The remaining
obligations lie in lattice bases, maximal minors, and relative-index arithmetic.  The manifest is
330 files / 41,022 nonempty lines with zero scanned source-risk hits; no package field is promoted.

The relative-index nonvanishing and supermultiplicativity branch is now reconciled down to general
additive-subgroup index identities and linear-independent span combinatorics.  The manifest is 335
files / 41,195 nonempty lines with zero scanned source-risk hits.  Basis, change-of-basis, and
minor-bound inputs remain; package status is unchanged.

Lattice-basis existence and exact basis-change invariance of subspace height are now reconciled.
The proof balances the archimedean Gram multiplier against the finite relative-index multiplier
via the CM norm product.  The manifest is 339 files / 41,474 nonempty lines with zero scanned
source-risk hits.  Norm-product, matrix-index, and minor-bound descendants remain; package status
is unchanged.

The CM norm product, integral image-index formula, maximal-minor existence and Gram bound, and
relative-index upper estimate are now reconciled.  The manifest is 345 files / 41,737 nonempty
lines with zero scanned source-risk hits.  Integer lattice denominators and the remaining
properness chain are still open; package status is unchanged.

The adapted two-subspace basis and common lattice-denominator constructions are now reconciled.
Their only remaining denominator descendant is the integer lattice-membership multiplier.  The
manifest is 348 files / 41,928 nonempty lines with zero scanned source-risk hits; first-minimum
properness and package status remain open.

The integer lattice-membership multiplier is now reconciled directly with finite-coordinate
denominator clearing.  The manifest is 349 files / 41,961 nonempty lines with zero scanned
source-risk hits.  Properness remains open; package status is unchanged.

The continuity/semicontinuity layer and the line-height control of the first minimum are now
reconciled.  The manifest is 354 files / 42,142 nonempty lines with zero scanned source-risk hits.
The majorant identity and global compactness/properness chain remain open; package status is
unchanged.

The Mahler implementation, Hermitian lattice-type map, integral basis reduction, and majorant
normal form are now reconciled at their present layers.  Several direct real-place,
quadratic-form, minor, and reduced-basis suppliers remain open.  The manifest is 370 files /
43,845 nonempty lines with zero scanned source-risk hits; package status is unchanged.

The real-place embedding, positive quadratic lattice form, and reduced-Gram bridge are now
reconciled.  Their construction makes explicit how an integral lattice basis becomes a real basis
and how positive-form reduction supplies simultaneous norm and coordinate bounds.  The manifest is
373 files / 44,261 nonempty lines with zero scanned source-risk hits.  Trace-integral-basis and
reduced-basis descendants remain open; no package field is promoted.

Reduced-basis existence, quantitative norm/coordinate estimates, and the CM trace-integral basis are
now reconciled at their present layers.  The proof exposes potential descent and positive integral
prefix determinants rather than assuming lattice reduction.  The manifest is 378 files / 44,821
nonempty lines with zero scanned source-risk hits.  Orthogonalization/reduction descendants and the
fundamental-domain point bound remain open; package status is unchanged.

The internal size-reduction, adjacent-swap, anti-Lipschitz, and coefficient-recovery proofs are now
reconciled.  Together they implement the quantitative lattice-reduction engine rather than merely
naming it.  The manifest is 382 files / 45,590 nonempty lines with zero scanned source-risk hits.
Three primitive reduced-basis descendants remain open; package status is unchanged.

The reduced-Gram branch is now closed down to direct Gram--Schmidt proofs and definition-only Mathlib
leaves.  The manifest is 385 files / 45,741 nonempty lines with zero scanned source-risk hits.  Other
properness branches remain open, so no package field is promoted.

Majorant positivity is now reconciled at its assembly layer through positive projection and strict
negativity of the Hermitian-orthogonal complement.  The manifest is 386 files / 45,991 nonempty lines
with zero scanned source-risk hits.  Its two direct dependencies remain open; package status is unchanged.

The ordered-minor positivity proof, projection involution, and unitary-complement transport are now
reconciled.  The manifest is 388 files / 46,577 nonempty lines with zero scanned source-risk hits.
`IsIntegralCc` and the flow-fixing supplier remain open; package status is unchanged.

The isotropic-flow fixing proof and the complete CM-integral rank-one base construction are now
reconciled.  The manifest is 390 files / 46,920 nonempty lines with zero scanned source-risk hits.
One flow-matrix descendant remains open; package status is unchanged.

The `MajPos` project-level dependency branch is now closed through the explicit rank-one flow and
projection-uniqueness proof.  The manifest is 391 files / 47,017 nonempty lines with zero scanned
source-risk hits.  Other properness and global consistency obligations remain; package status is unchanged.

The first-minimum continuity/positivity and arithmetic proper-discontinuity assembly is now reconciled.
Its proof reduces the infinite lattice infimum to a locally finite bounded candidate set.  The manifest is
393 files / 47,409 nonempty lines with zero scanned source-risk hits.  Five direct suppliers remain open;
package status is unchanged.

The majorant comparison, lattice/Borel invariance, and minimum-growth suppliers are now reconciled at
their current layers.  The manifest is 399 files / 48,231 nonempty lines with zero scanned source-risk
hits.  Six direct descendants remain open; package status is unchanged.

Majorant conjugate transfer, two-sided isotropic-flow comparison, domain openness, and the local Poincare
lift are now reconciled at their current layers.  The manifest is 405 files / 48,917 nonempty lines with
zero scanned source-risk hits.  Their deeper boost/Fourier/decomposition suppliers remain open; package
status is unchanged.

The complex-flow lower bound for the first minimum is now reconciled at its assembly layer.  The manifest
is 406 files / 49,074 nonempty lines with zero scanned source-risk hits.  Its flow-domain and imaginary-
majorant suppliers remain open; package status is unchanged.

The flow-domain scalar criterion and imaginary-flow/boost identification are now reconciled.  The
manifest is 408 files / 49,257 nonempty lines with zero scanned source-risk hits.  Two rank-one suppliers
remain open; package status is unchanged.

The normalized-minor flow formula and orthogonal boost-plane lower bound are now reconciled.  The
manifest is 410 files / 49,620 nonempty lines with zero scanned source-risk hits.  Two elementary
rank-one suppliers remain open; package status is unchanged.

The elementary rank-one Gram transform and boost-isometry identities are now reconciled.  The manifest is
412 files / 49,763 nonempty lines with zero scanned source-risk hits.  Two deeper suppliers remain open;
package status is unchanged.

The positive-minor unitization and real-flow majorant estimates are now reconciled.  The former packages
the critical leading-minor sign through projection monotonicity; the latter proves the real isotropic flow
is unitary and quadratically controlled in the positive majorant.  The manifest is 414 files / 50,202
nonempty lines with zero scanned source-risk hits.  One determinant-realification supplier remains open;
package status is unchanged.

The positive-minor dependency branch is now closed through the Hermitian Gram-determinant and orthogonal-
projection identities.  The manifest is 415 files / 50,426 nonempty lines with zero scanned source-risk
hits.  Other properness branches and the global consistency pass remain open; no package field is promoted.

The Fourier coefficient coordinate algebra and real-period lattice proofs are now reconciled.  Prescribed
frequency data determine a unique Hermitian coefficient family, and the real period lattice is discrete
of full rank.  `IsotropicOutsideLine` only declares the downstream proposition package in this file.
The manifest is 418 files / 51,054 nonempty lines with zero scanned source-risk hits.  Recursive
implementations remain open, so package status is unchanged.

The real-flow periodicity argument is now reconciled through arithmetic isotropic transvections and the
finite-order section character.  The manifest is 419 files / 51,214 nonempty lines with zero scanned
source-risk hits.  The admissible-column supplier remains open; package status is unchanged.

The admissible Hermitian-column argument is now reconciled: the nonlinear flow-domain condition reduces
to a finite open convex system of affine inequalities.  The manifest is 420 files / 51,369 nonempty lines
with zero scanned source-risk hits.  Its embedding-pair supplier remains open; package status is unchanged.

The real-period/admissible-flow dependency branch is now closed through the nilpotent rank-one flow
algebra.  The manifest is 421 files / 51,469 nonempty lines with zero scanned source-risk hits.  Other
interface implementations and the global consistency pass remain open; no package field is promoted.

The flow-coefficient norm estimates are now reconciled through exact real-flow Gram invariance and
normalized Fourier/Jacobi integration.  The manifest is 422 files / 51,642 nonempty lines with zero
scanned source-risk hits.  Two recursive suppliers remain open; package status is unchanged.

The normalized isotropic-pair and weighted flow norm-ratio proofs are now reconciled.  Single-peaked
minor variation and endpoint cancellation control the full weighted product.  The manifest is 424 files /
52,033 nonempty lines with zero scanned source-risk hits.  Two supplier layers remain open; package
status is unchanged.

The orthogonal-quotient data, same-flag unitary basis, and quadratic coefficient layers are now reconciled.
The manifest is 453 files / 55,326 nonempty lines with zero scanned source-risk hits.  Their constructive
suppliers remain open; package status is unchanged.

The eigenframe unitary, lower-block graph, and isotropic-combination suppliers are now reconciled.  The
manifest is 456 files / 55,732 nonempty lines with zero scanned source-risk hits.  Four geometric
suppliers and the covering-radius machinery remain open; package status is unchanged.

The Hermitian pairing-duality and isotropic-index suppliers are now reconciled.  The manifest is 458
files / 56,028 nonempty lines with zero scanned source-risk hits.  The covering-radius hierarchy and
remaining frame/block suppliers stay open; package status is unchanged.

The `LatAll` adapter is now reconciled at its forwarding layer; the used approximation theorem delegates
to two named implementations.  The manifest is 459 files / 56,063 nonempty lines with zero scanned
source-risk hits.  Those implementations remain open; package status is unchanged.

The approximation basis and graph assemblies are now reconciled.  The basis proof combines covering
approximants, signed orthogonal correction, and Gram-determinant bounds; the graph wrapper delegates three
quantitative claims to one supplier.  The manifest is 461 files / 56,247 nonempty lines with zero scanned
source-risk hits.  `ApproxBasisB` and `ApproxGraphC` remain open; package status is unchanged.

The graph-negativity and integral orthogonal-correction layers are now reconciled.  Their main mechanisms are
small-slope domination and adjugate-based denominator clearing with rank recovery.  The manifest is 463 files /
56,576 nonempty lines with zero scanned source-risk hits.  `ApproxGraphB` and `ApproxBasisA` remain open;
package status is unchanged.

The graph-map invertibility and positive-Gram determinant layers are now reconciled.  Their mechanisms are
finite-dimensional injective-surjective transfer and eigenvalue AM--GM.  The manifest is 465 files / 56,910
nonempty lines with zero scanned source-risk hits.  Only `ApproxGraphA` is a new predecessor here; package
status is unchanged.

The coordinate-splitting and aggregate-error foundation is now reconciled, closing the named `LatAll`
approximation branch on an already audited interface.  The manifest is 466 files / 57,056 nonempty lines with
zero scanned source-risk hits.  Other package frontiers remain open; package status is unchanged.

A full explicit-UTF-8 integrity pass verifies every manifest row with zero duplicate paths, missing files, or
line-count, hash, and risk-count mismatches.  This is ledger integrity evidence only; package status is unchanged.

The fundamental-set measure declaration and `OntoS` domain-invariance layer are now reconciled.  The former is
an interface only, while the latter supplies action-invariance lemmas rather than the onto theorem.  The manifest
is 468 files / 57,291 nonempty lines with zero scanned source-risk hits.  Implementations remain open; package
status is unchanged.

The unipotent coefficient-shift and measurable fundamental-set layers are now reconciled.  Their reusable
mechanisms are algebraic-norm rigidity, orthogonal majorant decomposition, and minimal-index measurable
transversals for locally free countable actions.  The manifest is 470 files / 57,672 nonempty lines with zero
scanned source-risk hits.  One exhaustion supplier and the finite-measure implementation remain open; package
status is unchanged.

The exhaustion smoothness and interpolation-potential layers are now reconciled.  Their mechanisms are finite
open-condition descriptions, determinant-barrier smoothness, discrete summation by parts, and Levi-form
linearity.  The manifest is 472 files / 58,163 nonempty lines with zero scanned source-risk hits.  Four direct
predecessors and finite measure remain open; package status is unchanged.

The bounded-matrix-domain reduction is now reconciled: signature splitting yields `I - Z Z*`, whose positive
definiteness and log determinant control the chart domain and barrier.  The manifest is 474 files / 58,335
nonempty lines with zero scanned source-risk hits.  Earlier exhaustion suppliers remain open; package status is
unchanged.

The indefinite Schur-complement and compact-sublevel-set layers are now reconciled.  Orthogonal-complement
negativity recovers signed minors, while matrix-ball and radial bounds yield compact exhaustion levels.  The
manifest is 476 files / 58,782 nonempty lines with zero scanned source-risk hits.  One abstract predecessor
remains; package status is unchanged.

The determinant-kernel curvature, concrete exhaustion, and puncture-penalty layers are now reconciled.  Their
combined mechanism produces plurisubharmonic compact exhaustions that exclude prescribed holomorphic zero sets.
The manifest is 479 files / 59,320 nonempty lines with zero scanned source-risk hits.  Imported analytic
suppliers still need coverage checks; package status is unchanged.

The finite fundamental-set measure implementation is now reconciled at assembly level.  Reference-set transfer,
invariance, Tonelli, and orbit multiplicity one yield the finite-measure bound.  The manifest is 480 files /
59,542 nonempty lines with zero scanned source-risk hits.  Three direct suppliers remain open; package status is
unchanged.

Four small wrapper/interface layers are now reconciled.  They separate proposition declarations and theorem
forwarding from the one direct holomorphic-smoothness proof.  The manifest is 484 files / 59,602 nonempty lines
with zero scanned source-risk hits.  Six exposed suppliers remain open; package status is unchanged.

The holomorphic regularity, determinant monotonicity, and invariant-measure cores are now reconciled.  Their
mechanisms are derivative-order induction, star-factor normalization plus eigenvalues, and Haar-coordinate
transport.  The manifest is 487 files / 59,803 nonempty lines with zero scanned source-risk hits.  Two direct
predecessors and one statement interface remain open; package status is unchanged.

The common Bergman/Jacobian statement interfaces and chart/Levi foundation are now reconciled.  They contain
definitions rather than hidden implementations, so unrelated analytic theorem families are not added to the
named proof closure.  The manifest is 490 files / 60,203 nonempty lines with zero scanned source-risk hits;
package status is unchanged.

Complex-linear derivative reconstruction, positive-definite openness, and the log-norm Levi formula are now
reconciled.  The latter exposes curvature as a projected Jacobian square.  The manifest is 493 files / 60,443
nonempty lines with zero scanned source-risk hits.  Three direct predecessors remain open; package status is
unchanged.

The real-composition Levi calculus and local-maximum Hessian sign layers are now reconciled.  They supply the
chain rule, log-sum positivity, and the real-Hessian-to-Levi transfer.  The manifest is 495 files / 60,860
nonempty lines with zero scanned source-risk hits.  One direct predecessor remains open; package status is
unchanged.

The Wirtinger calculus, holomorphic mollification, and Skoda projection-matrix layers are now reconciled.  The
Skoda constant `p - 1` is the projector's squared Hilbert--Schmidt norm.  The manifest is 498 files / 61,228
nonempty lines with zero scanned source-risk hits.  Two mollifier predecessors remain open; package status is
unchanged.

The main Skoda-weight Levi module is now reconciled.  Its duplicate log-norm curvature derivation agrees with
the later implementation.  The manifest is 499 files / 61,580 nonempty lines with zero scanned source-risk hits.
One statement predecessor remains open; package status is unchanged.

The Skoda/holomorphic statement interfaces and the normalized ball-mollifier identity are now reconciled.  The
identity rests on circle averaging, rotation invariance, Fubini, and normalization.  The manifest is 502 files /
61,890 nonempty lines with zero scanned source-risk hits.  Two integral foundations remain open; package status
is unchanged.

The mollifier field now includes its two measure-theoretic foundations.  Rotation about a centre is a
volume-preserving measurable equivalence, which turns the circle mean-value identity into radial integral
mean-value statements by Fubini.  The bump-profile field supplies strict positivity of the normalizing integral,
real-dimension scaling, nonnegativity, smooth compact support, unit mass, and the volume-scale estimate for the
normalized mollifier.  The manifest is 504 files / 62,152 nonempty lines with zero scanned risk hits.  `Circle`
and the statement/implementation status of `HoloWeakStatement` remain open; the RH-to-Schanuel gate stays closed.

The mollifier/circle field is now source-closed.  Its exact mean-value input is Cauchy's one-variable circle
formula along each complex line, and its `L^2` input is the integrated nonnegativity of the squared difference
from the centre value.  `HoloWeakStatement` is confirmed as a definition/interface field rather than an
implementation of its regularity, extension, or identity packages.  The manifest is 506 files / 62,332 nonempty
lines with zero scanned risk hits; the global RH package remains incomplete elsewhere.

The upper-bound field now includes exact implementations of kernel unfolding, the lower/upper-triangular
Iwasawa integration step, and the initial division remainder estimate.  These respectively rely on almost-
everywhere orbit coverage plus Tonelli, an explicit determinant-one/Jacobian density calculation, and a
same-weight leading polynomial whose denominator is absorbed before finite fundamental-set measure is invoked.
The manifest is 509 files / 62,920 nonempty lines with zero scanned risk hits.  Four newly exposed supplier files
remain open, so neither the RH package nor the Schanuel phase gate is closed.

The package fields now include measurable Borel-coordinate unfolding, the exact triangular-Jacobian exponent
identity, the elementary total-degree jet cutoff, and the Fourier coefficient convolution mechanism.  The last
uses a shared scaled period lattice and isotropic unipotent tube-domain restriction, with off-dual-lattice
frequencies forced to zero.  The manifest is 513 files / 63,572 nonempty lines with zero scanned risk hits.  Five
new direct suppliers remain open; package completion and the Schanuel phase transition are still unproved.

The package fields now include the discrete arithmetic-group embedding used by the kernel bound, the compact
measurable Gram window used by invariant integration, Haar-normalization independence, and a genuine torus
`L^2` proof of Fourier coefficient convolution.  Jet independence remains only a declared abstract package at
this layer.  The manifest is 518 files / 64,452 nonempty lines with zero scanned risk hits.  Six direct suppliers
are still open, so the RH package remains incomplete and Schanuel remains gated.

The package fields now include matrix-ball/Möbius equivariance of the kernel, transfer of weighted local `L^2`
integrability through Borel-invariant frame coordinates, uniqueness of lower/upper and indefinite-Gram triangular
factorizations, the orthogonal-coordinate definition layer, and compact-torus Fourier reconstruction.  The
manifest is 524 files / 65,190 nonempty lines with zero scanned risk hits.  Two direct suppliers remain open;
the global RH package and Schanuel transition remain incomplete.

The invariant-measure field now contains the exact simultaneous-matrix coordinate determinant and Haar scaling
factor.  The broad growth/interpolation/Fourier/lattice file is explicitly classified as an interface-only field,
so its declarations are not counted as proved packages.  The manifest is 526 files / 65,511 nonempty lines with
zero scanned risk hits.  Two direct suppliers remain open, and the RH-to-Schanuel gate remains closed.

The invariant-measure field now includes the full-measure LU Jacobian formula and its lower/upper triangular
product-integral decomposition.  The weighted-atlas file is classified as a definition-only field, closing the
associated Fourier interface branch without treating its package predicates as proofs.  The manifest is 528
files / 65,714 nonempty lines with zero scanned risk hits.  One new measure supplier remains open; the global
phase gate stays closed.

The invariant-measure field now includes the finite positive upper-coordinate box constant and its exact
triangular change-of-variables formula.  The manifest is 529 files / 65,887 nonempty lines with zero scanned risk
hits.  One deeper measure supplier remains open, so package completion and the Schanuel phase transition remain
unproved.

The invariant-measure field now contains the explicit triangular-coordinate determinant calculation underlying
the upper-variable change of measure.  The manifest is 530 files / 65,974 nonempty lines with zero scanned risk
hits.  One deeper predecessor remains open, and the RH-to-Schanuel gate remains closed.

The invariant-measure field now includes the conullness of the LU chart, proved by fibrewise elimination of
successive determinant-zero strata.  The manifest is 531 files / 66,096 nonempty lines with zero scanned risk
hits.  One deeper predecessor remains open; the global phase gate stays closed.

The invariant-measure field now contains the constructive LU existence/uniqueness theorem and the resulting
injective, conull coordinate chart.  The manifest is 532 files / 66,278 nonempty lines with zero scanned risk
hits.  Two direct predecessors remain open, and the RH-to-Schanuel gate stays closed.

The invariant-measure field is now source-closed through its LU differential and real Jacobian base.  The exact
Jacobian is obtained by triangularizing the derivative matrix, and full lower/upper-factor uniqueness closes the
coordinate argument at Mathlib.  The manifest is 534 files / 66,537 nonempty lines with zero scanned risk hits.
Other package fields remain open, so the RH-to-Schanuel gate remains closed.

The `Onto` package now includes exact open-chart transport of the Hormander estimate and the smooth/curvature
analysis of its frame-domain density and exhaustion weight.  The manifest is 536 files / 66,896 nonempty lines
with zero scanned risk hits.  Two direct analytic suppliers and the remaining `Onto` layers stay open; the phase
gate remains closed.

The `Onto` package now includes global gluing across a holomorphic zero set, exact group/Borel invariance of its
nonnegative metric weight, and the `q < 1` energy-vanishing mechanism.  The manifest is 539 files / 67,218
nonempty lines with zero scanned risk hits.  Two removability suppliers and the remaining assembly layers stay
open; the RH-to-Schanuel gate remains closed.

The `Onto` package now includes the exact curvature-budgeted Hormander estimate and its conversion to local
unweighted `L2` control needed for removability.  The manifest is 541 files / 67,596 nonempty lines with zero
scanned risk hits.  No new suppliers arise in this pair; later assembly layers remain open and the phase gate
stays closed.

The `Onto` package now includes its main vanishing engine from finite unfolded energy through global big-cell
propagation.  The manifest is 542 files / 67,850 nonempty lines with zero scanned risk hits.  Final Hilbert-space
and surjectivity assembly layers remain open; the RH-to-Schanuel gate stays closed.

The `Onto` package now contains its exact weighted `L2` realization and linear-closure interface.  The manifest
is 544 files / 68,099 nonempty lines with zero scanned risk hits.  The main surjectivity assembly and two deeper
analytic suppliers remain open; the RH-to-Schanuel gate stays closed.

The main `Onto` package assembly is now source-exact.  Its surjectivity conclusion follows from an actual
finite-dimensional `L2` orthogonal decomposition and the proved vanishing of the residual, not from a hidden
density assumption.  The manifest is 545 files / 68,304 nonempty lines with zero scanned risk hits.  Four deeper
analytic suppliers remain open, and the RH-to-Schanuel gate remains closed.

The four deeper `Onto` files are now source-exact at their own level: weighted Hormander/Riesz construction,
measurable multiplicity volume in local charts, L2 removability with holomorphic zero-set control, and
complex-line identity propagation.  The exact fourth file is the 39-line
`ReciprocityTheory/L2DbarEstimates/WeakHolomorphy/ImportsAlt.lean`, not the unrelated CompanionTheory import
aggregator.  The manifest is 549 files / 68,744 nonempty lines with zero scanned risk hits.  Recursive closure of
the newly exposed analytic implementation suppliers is still in progress; package status and the phase gate are
unchanged.

The recursive implementation suppliers of the `Onto` package are now closed at the named-call standard.  The
closure contains the concrete weighted test-form and Riesz construction, chart-independent Wirtinger calculus and
integration by parts, measurable chart volume, logarithmic-cutoff L2 removability, mollifier regularization and
gluing, and the exact radial mean/blow-up estimates.  Re-export-only branches not called by these proofs were not
misclassified as proof-term dependencies.  The manifest is 575 files / 72,842 nonempty lines with zero scanned
risk hits.  A call-site recheck prevents promotion: `OntoStatementPfA` calls the higher
`NormFibrations/Hormander.hormander` assembly, which still exposes `E.ap`, `E.tStarIbp`, `chain`, four mollifier
suppliers, and `F.hStatement_of` below the already audited `F.hormander` core.  The `Onto` branch therefore remains
open at that assembly frontier; all other `M` fields and the RH-to-Schanuel phase gate are unchanged, and no Lean
compilation is claimed.

The `Onto` assembly frontier is now recursively closed at the source/named-call standard.  The higher Hormander
theorem is backed by the explicit basic identity, adjoint integration by parts, Levi chain rule, mollifier graph
convergence, and the complete density/closure/test-inequality/weak-regularity pipeline.  In particular, chart
localization and transport, exponential unweighting, Hilbert-space orthogonal splitting, and local holomorphic
representative gluing are implemented proofs rather than package assumptions.  The manifest is 620 files /
79,812 nonempty lines with zero scanned risk hits.  `Onto` can now be marked source-closed; the other fields of
the final package and the later cross-chain review remain open, so the RH-to-Schanuel gate stays closed.  No Lean
compilation is claimed.

### `toHypothesesX.weil`: proof-term call-site closure (2026-11-24)

The final call site has now been rechecked against the theorem body rather than its raw import
environment.  `Published.WeilRepresentationUnitaryPair` says exactly that for every `D7`, standard
additive character, pair of Hermitian spaces, and two Hecke characters with the displayed
`ResEta` exponents, an oriented Weil datum exists.  The literature wrapper ignores `O` and returns
`GlobalTheory.weilRepresentationUnitaryPair`; no literature-record projection enters this proof.

That root calls `exists_isEtaTilde_unramified` and `WeilExist.exists_isWeilDatumO`.  The former is
the concrete half-infinity-type, everywhere-unramified Hecke-character construction.  The latter
first applies the finite/real Weil product construction to the frame lattices, then twists the two
splitting characters by explicitly constructed unit-modulus determinant characters.  Its active
named descendants are the already read finite Heisenberg/intertwiner construction,
`RealWeil.exists_isInfWeil`, finite--infinite Schur commutation, extension from the theta subspace,
the two rational theta-distribution identities, `Member.exists_muVal`, and
`PlaceModel.isSelfDualC_latFrame`.  The eta branch closes through the proved CM eta character,
adelic character transport, real-adele coordinate bijection, finite-place valuation product, and
uniqueness of the quadratic idele-norm character.  The strong local/period data used there are
visible fields of the quantified `D7`, the same explicit data boundary accepted in the audited
`ht` component.

The 74 `P` rows in `RH-LEAN-FILE-RECONCILIATION.md` record uniqueness of line counting inside a
large shared import environment; declaration-level call-site inspection shows that proposition
packages in unrelated Bessel, Satake, mass, and Kudla modules are not constants in this proof term.
They therefore cannot keep this particular theorem open.  The actual named-call chain terminates
in Mathlib, concrete proved suppliers, or the explicit fields of the theorem's quantified data.

Accordingly `toHypothesesX.weil` and the two standalone
`weilRepresentationUnitaryPair` fields are marked `A` at the source/named-call standard.  The
remaining open components of `toHypothesesX` are `sw` and `udbl`, so the enclosing bundle remains
`M`.  The conservative unresolved standalone-field counts fall from 26/31 to 25/30.  This is not a
Lean compilation claim; the final-package and whole-chain gates remain open, and Schanuel remains
untouched.

### `toHypothesesX.udbl`: proof-term recursive closure (2026-11-24)

The exact proposition and its root body have now been reconciled at call-site level.
`Published.UnramifiedDoublingGL` universally quantifies over a nonarchimedean local field, a Haar
measure normalized on `KO`, a representation with an explicit `HasSatake` witness, and an explicit
normalized zonal function.  Its conclusion is a right-half-plane integrability statement and the
two-local-`L`-factor formula.  It does not assert that Satake or zonal data exist for an arbitrary
representation.

`UnramDoublingProof.unramifiedDoublingGL` chooses a uniformizer, uses the proved Cartan-cell
partition and disjointness to define the length, converts the spherical section to a power of that
length, and calls exactly four substantive suppliers.  The Borel-spherical replacement is
constructed from smooth open-compact fixed-vector projection, surjectivity of the Iwahori model,
local block-triangular Iwasawa decomposition, and finite right-coset support.  The length-series
supplier reduces to three proved Hecke series: the spherical eigenfunction series, its inverse
integral series, and the fixed-cell series.  Hermite normal form, valuation back-substitution, and
finite geometric products implement these identities.  The remaining two suppliers regroup an
absolutely summable bi-invariant series by finite double-coset fibres and identify a normalized
right-invariant integral with the sum over the countable open-subgroup quotient.

All of those named implementations and their active project suppliers occur in the reconciliation
manifest and have been read with zero scanned source-risk hits.  `HasLenOfLatLen` supplies the
shared quotient-length and summability infrastructure; the compact/open and finite-coset leaves
are concrete proofs or Mathlib results.  No unrelated Siegel--Weil global import is part of this
local proof term.

Therefore `toHypothesesX.udbl` and the two standalone `unramifiedDoublingGL` fields are marked `A`
at the source/named-call standard.  Only `sw` remains open inside `toHypothesesX`, whose enclosing
field is still `M`.  Conservative unresolved standalone-field counts fall from 25/30 to 24/29.
No Lean compilation is claimed; the RH completion and Schanuel gates remain closed.

### `toHypothesesX.sw`: newly exposed unitary Siegel--Weil adapter (2026-11-24)

The final `sw` root is not a one-line reuse of the general Siegel--Weil formula.  The body of
`weilSiegelFormulaUnitary_of_two` constructs an infinite-place family and standard unitary chart,
transports the Weil datum to the standard Schwartz model, proves the Levi, unipotent, and Weyl
formulas, identifies the doubled flat section, obtains the Iwasawa height and left invariance,
transports coset sums through the group equivalence, invokes half-plane Eisenstein convergence,
and finally rewrites the theta kernel as the Schrodinger matrix sum before applying the general
formula.

Thirty-two direct bridge files (1,801 nonempty lines) and ten actual implementation/supplier files
(868 lines) were absent from the previous 620-file manifest.  They are now source-indexed and
risk-scanned, taking the manifest to 662 files / 82,481 nonempty lines with zero scanned risk hits.
The four analytic `*Statement` files and the two theta-convergence statement files are only thin
adapters; their concrete proof bodies have been read and connected to the call graph.

This component remains `M`: the active descendants of the Godement standard-section convergence
argument and the absolute-theta finiteness construction still require recursive source closure.
No unrelated member of their shared import environment is being counted merely because it was
imported.  The unresolved standalone-field count remains 24/29, no Lean compilation is claimed,
and the RH-to-Schanuel phase gate remains closed.

### `toHypothesesX.sw`: reduction/counting closure and theta frontier (2026-11-24)

The Godement standard-section convergence branch is now recursively closed.  The spherical
convergence theorem used there is proved by adelic reduction, a short independent-row selection
from successive minima and Gram determinants, compact skew-Hermitian coordinate covers, finite
rational intersections, and an explicit injection of quotient fibres into bounded finite data.
The polynomial fibre estimate is then summed by geometric-product bounds.  The required lattice,
strong-approximation, compact-fundamental-domain, CM-splitting, and finite/infinite base-change
suppliers have concrete implementations.

The Schwartz-coordinate construction is closed as well: the infinite chart comes from the CM
type and conjugation decomposition, while the finite section is transported through a proved
adele tensor-product equivalence.  A full manifest recount gives 735 files / 88,397 nonempty lines,
zero recorded source-risk hits, no duplicate paths, and no hash mismatches; it also corrects the
previous prose count, which was 109 lines ahead of its table.

The field remains `M`.  The theta-integrability argument invokes `schSchwartz`, whose statement
adapters resolve to a substantial Schwartz--Schrodinger family covering continuity,
integrability, derivative closure, rapid decay, theta-series reconstruction, periodisation and
mixed-model laws.  The immediate roots are now read, but the new implementation descendants have
not all been recursively reconciled.  The unresolved standalone count therefore remains 24/29,
no Lean compilation is claimed, and Schanuel remains untouched.

### `toHypothesesX.sw`: majorant and restriction-character progress (2026-11-24)

The majorant half of `schSchwartz` is now explicit at source level: compact finite support,
archimedean decay, rational-translate summability, and a coordinate-coset volume estimate yield
the required integrability.  The derivative half uses finite symplectic coordinate controls and
Heisenberg Sobolev seminorms to justify termwise differentiation.  Rank-zero Witt restriction then
recovers the theta function by Schrodinger periodisation.

The representation-theoretic descendants now reach concrete character arguments.  The source
Levi scalar factors through determinant because the adelic special linear group is generated by
transvections; split-place triviality is globalized by congruence and closure.  The Witt
restriction ambiguity is a proved continuous circle character, rationally trivial and compatible
with the transported Weil datum at split places.

The authoritative manifest is now fully validated at 799 files / 94,350 nonempty lines with zero
metadata failures or recorded source-risk hits.  The field remains `M`: isotropic-frame and
Witt-decomposition suppliers, rational Levi scaling, restriction continuity, coefficient
integrals, and half-invariant-form nonvanishing still have active descendants.  The unresolved
standalone count is therefore unchanged at 24/29; no Lean compilation is claimed, and Schanuel
remains untouched.

### `toHypothesesX.sw`: Witt restriction, Fourier unfolding, and nonvanishing batch (2026-11-24)

The next active Witt-restriction layer is now source-indexed.  It constructs dual isotropic
frames and explicit Witt decompositions, realizes rational Levi scalings, proves unipotent
stabilizer scalarity by a concrete commutator calculation, and establishes continuity,
smoothness, Heisenberg covariance, and nonvanishing of the restricted theta function.
Surjectivity down the Witt tower is obtained by adjoining a rank-zero theta factor with
nonzero restriction.

The coefficient branch unfolds restricted theta matrix coefficients through an explicit
isotropic/middle/complement decomposition.  Product fundamental domains and Haar transport
reduce the identity to rational translate periodisation and compact-quotient Fourier
inversion.  The analytic input is an implemented integrability estimate with repeated
real-direction integration by parts, polynomial decay, finite-adelic lattice constraints,
and a summable translate majorant.  The Levi intertwiner is then forced to be a circle scalar
by surjectivity, norm scaling, Heisenberg equivariance, and the theta-function Schur lemma.
The half-invariant-form branch obtains nonvanishing from local constancy, compact support,
separating characters, and Fourier uniqueness.

Eighty newly reconciled files contribute 5,331 nonempty lines.  A pre-existing 109-line
manifest row omitted from the preceding narrative count was also recovered, and its malformed
61-character SHA entry was corrected after a full reread and a clean Git comparison.  The
authoritative full-table validation is therefore 880 files / 99,790 nonempty lines, with no
duplicates, missing paths, line-count mismatches, SHA mismatches, or recorded source-risk hits.

This does not yet close `sw`.  Active descendants remain below the Levi norm-scaling,
theta-square-integrability, Schur, lattice-level, compact-quotient uniqueness, and
half-character separation inputs.  No Lean compilation is claimed, the whole-chain review
and Schanuel extraction remain gated, and Schanuel itself remains untouched.

### `toHypothesesX.sw`: Levi norm scaling and theta coefficient summability (2026-11-24)

The Levi norm-scaling branch is now explicit through its main analytic transform.  Mixed-model
Parseval is proved pointwise by commuting isotropic Heisenberg translations, reconstructing the
theta value from its restrictions, and applying dominated interchange of sums and integrals.
A parameterized unfolding theorem supplies the global integral identity, while the restricted
norm is identified with the Fourier transform of an isotropic matrix coefficient.  Weil
equivariance transports those coefficients, the unitary determinant has adelic absolute value
one, the left/right matrix action contributes the exact Haar modulus, and Fourier injectivity
turns equality of all phase integrals into equality of the underlying norm functions.

The matrix-coefficient integrability prerequisites are also source-exact at this level.
Theta functions are square-integrable on the compact quotient, real Heisenberg derivatives are
skew-adjoint, and finite-point coefficients become locally invariant through a finitely generated
completed lattice, an open congruence level, and self-dual frame lattices.  The theta coefficient
series obtains rapid frequency decay by repeatedly differentiating along finitely many real
Heisenberg directions.  An injective integer-frequency coordinate map and a product of
one-dimensional summable weights then give absolute summability; compact-quotient character
uniqueness reconstructs the value at zero.

Thirty-six newly reconciled files contribute 2,783 nonempty lines.  The authoritative manifest
now validates at 916 files / 102,573 nonempty lines, with no duplicate or missing paths, no
line-count or SHA mismatches, and zero recorded source-risk hits.

The `sw` branch remains open because the Haar-modulus proof exposes its local-completion and
restriction-of-scalars suppliers, while the lattice-level and compact-quotient Fourier arguments
still expose their self-duality, character-separation, and finite-adelic descendants.  No Lean
compilation is claimed; whole-chain review, Schanuel extraction, and Schanuel itself remain gated.

### `toHypothesesX.sw`: adelic matrix Haar modulus decomposition (2026-11-24)

The exact Haar modulus used by Levi norm scaling is now source-indexed through its global
assembly.  An open embedding preserves the additive Haar character by comparing comap measures;
product homeomorphisms multiply the characters; and over an Artinian reduced locally compact
ring the character of matrix multiplication is the modulus of the determinant.  Finite adeles
are split into a finite product of selected completions and a compact integral part through an
explicit open embedding, so the compact factor contributes modulus one and the selected local
factors contribute the product of their norms.

For the tensor-extension matrix space, restriction of scalars is implemented by a continuous
coordinate equivalence.  Conjugating left/right matrix multiplication through that equivalence
gives a finite matrix over the base adeles.  Its determinant is computed from the Kronecker
representation as `det(g)^n * det(a)^m`, and the normalized infinite/finite idele product is
identified with the adelic absolute value of the algebraic norm.

Twenty-two newly reconciled files contribute 590 nonempty lines.  The authoritative manifest
now validates at 938 files / 103,163 nonempty lines, with no duplicate or missing paths, no
line-count or SHA mismatches, and zero recorded source-risk hits.

The remaining active descendants include the local completion Haar-modulus formulas, the
totally-real product formula, and the deeper finite-adelic topology/restriction-of-scalars
inputs, together with the self-dual lattice and character-separation branches.  Thus `sw`,
the full-chain review, compilation, and Schanuel extraction remain open; no Schanuel argument
has been started.


### `toHypothesesX.sw`: local Haar modulus and invariant-functional vanishing (2026-11-24)

The local-completion modulus is now explicit down to its genuine suppliers.  A valuation ball
is scaled one residue-field step at a time, the residue-field cardinality is identified with the
absolute ideal norm, and the resulting integer recurrence gives the exact finite-place modulus.
At infinity an additive topological equivalence transports the Haar character to a finite product
of real lines.  Combining the finite and infinite formulas with the number-field product formula
gives the global normalized modulus used in Levi norm scaling.  The tensor-extension and matrix
layers are connected by a continuous restriction-of-scalars equivalence and the Kronecker
determinant formula.

The character-separation branch is also source-explicit through its main contradiction.  On a
compact additive quotient, the span of separating unitary characters is a self-adjoint algebra;
Stone--Weierstrass and continuity turn vanishing of every character coefficient into pointwise
vanishing.  For the theta stalk, an open finite-adelic level gives torsion on every orbit, a
maximal-ideal quotient extracts a character eigenfunctional, and local nontriviality plus a
relatively compact annihilator supplies coordinatewise dilations.  The Heisenberg commutator then
converts invariance on one half-space into a nonzero scalar multiple of the hypothesized zero on
the complementary half-space, forcing the theta function itself to vanish.  A separate vacuum
construction supplies nonzero theta functions, while equality of all diagonal matrix coefficients
forces two theta functions to differ by a unit scalar.

Seventeen newly reconciled files contribute 2,427 nonempty lines.  The authoritative manifest now
validates at 955 files / 105,590 nonempty lines, with no duplicates, missing paths, line-count
mismatches, SHA mismatches, or recorded source-risk hits.

This still does not close `sw`.  The active descendants are now concentrated in the compact
fundamental-domain measure lemma, the complex-power rigidity lemma, split-idempotent local models,
standard-character uniqueness and trace formulas, and the remaining theta coordinate-transport
suppliers.  No full Lean compilation is claimed; whole-chain review and Schanuel extraction remain
gated, and no Schanuel proof attempt has begun.


### `toHypothesesX.sw`: compact quotient and split-place suppliers (2026-11-24)

The compact-quotient analytic inputs are now source-closed at the named-call level.  A compact
cover of the additive quotient bounds the measure of every additive fundamental domain, and
normalizing Haar measure gives a unit-volume domain.  The auxiliary complex-power rigidity lemma
uses repeated squaring: if every power remains within radius `1/2` of one, a geometric lower bound
forces the original number to equal one.  These are exactly the two compactness inputs used by the
character-separation and eigenfunctional arguments above.

The split-place construction is now explicit through its global assembly.  A local split
idempotent reduces every element on its image to one scalar in the chosen completion.  At places
over two, the relation `a - a^2 = 2b` gives a valuation dichotomy, allowing the local idempotent to
be corrected modulo twice the integral lattice.  A finite set of such places is then assembled
into pairwise orthogonal split idempotents, with the residual terms still twice integral.  In the
standard-character branch, the different ideal identifies the finite conductor; density of
integral finite adeles extends the rational trace formula; and the sum over all real embeddings is
identified with the field trace, proving that every finite local component is nontrivial.

Nine newly reconciled files contribute 1,310 nonempty lines.  The authoritative manifest now
validates at 964 files / 106,900 nonempty lines, with no duplicates, missing paths, line-count
mismatches, SHA mismatches, or recorded source-risk hits.

The remaining open descendants include the integral split-idempotent and global two-adic lattice
suppliers, finite-adele character extension/density inputs, the infinite/finite theta-closure
lemmas, and the coordinate transport used by the nonzero vacuum construction.  Therefore `sw`,
the whole-chain review, full Lean compilation, Schanuel extraction, and Schanuel itself all remain
open.


### `toHypothesesX.sw`: theta closure and arithmetic-coordinate transport (2026-11-24)

The two-adic and standard-character descendants are now source-closed at their named-call level.
Hensel lifting constructs the local idempotents over places above two; their finite adelic assembly
decomposes one into orthogonal place idempotents plus twice an integral remainder.  Almost-integral
membership and fractional-ideal duality then place these tensors in the required adelic lattice.
Strong approximation extends the rational character identity from integral rational points to all
integral finite adeles, while the CM-type embedding sum identifies the infinite contribution with
the field trace.  Together these construct the global standard character and prove the required
finite local nontriviality.

The theta-analytic descendants are also explicit.  Infinite real translations preserve the theta
conditions, differentiation along real lines stays inside the theta space, and finite Heisenberg
translations are controlled by an open character kernel.  Continuity is reconstructed locally
from finite-level invariance and smoothness on the infinite slice; finite-dimensional coordinates
identify multivariable smoothness with smoothness along all real directions.  The resulting
projectors commute with the differential operators used by the Schwartz-Schrodinger datum.

Finally, the coordinate-change proof transports the symplectic form, rational lattice,
finite/infinite parts, split support, theta conditions, Weil datum, and normalized norm integral.
Its arithmetic inputs reduce to finite matrix trace identities, the nonvanishing of the chosen
purely imaginary coordinate, and explicit infinite-place charts.  The theta functions themselves
form a verified complex submodule; the separately imported `junkLift` construction changes a
model branch but is not being counted as a nonzero-vacuum proof.

Twenty-two newly reconciled files contribute 2,686 nonempty lines.  The authoritative manifest now
validates at 986 files / 109,586 nonempty lines, with no duplicates, missing paths, line-count
mismatches, SHA mismatches, or recorded source-risk hits.

This still does not close `sw`.  The remaining audit must isolate and source-close the actual
nonzero-vacuum supplier, the large adelic data/measure instance package, and any still-unregistered
formalism inputs reached by the theta and coordinate bridges.  Whole-chain assumption/interface
review and full Lean compilation have not begun; Schanuel extraction and Schanuel itself remain
gated behind those steps.


### `toHypothesesX.sw`: nonzero Gaussian vacuum and self-dual lattice branch (2026-11-24)

The actual nonzero-vacuum supplier is now source-closed at the named-call level.  It constructs a
Gaussian lattice series from a continuous bicharacter and a positive compatible complex structure.
Coercivity follows from compactness of the unit sphere; Gaussian summability is reduced to inverse-
power summability on a discrete lattice; and a finite character-elimination argument proves that a
parameter can be chosen where the series is nonzero.  Locally uniform derivative bounds justify
termwise differentiation and yield both smoothness and the Fock annihilation equation.

The finite-adelic semicharacter is explicit: it is supported on a completed-lattice neighbourhood,
is constant in infinite directions, and its twofold and split-half translation laws follow from
self-dual pairings.  The self-dual branch itself is reduced to strong approximation, trace duality,
a projective-module dual family, and the decomposition of one into split place idempotents plus a
twice-integral remainder.  Thus twofold invariance and the two complementary half-invariances
combine to full lattice invariance.

The resulting nonzero theta function satisfies quasi-periodicity, open finite level, continuity,
real-direction smoothness, lattice-vacuum conditions, and every local Fock-vacuum condition.
Cocompact mean-square integration then proves the norm constant is positive and rescales the
function to unit norm.  The statement-layer files were checked to be direct exports of these
implementations, without added hypotheses.

Thirty-seven newly reconciled files contribute 2,794 nonempty lines.  The authoritative manifest
now validates at 1,023 files / 112,380 nonempty lines, with no duplicates, missing paths,
line-count mismatches, SHA mismatches, or recorded source-risk hits.

This substantially narrows but does not yet close `sw`.  Remaining work includes the large adelic
data/measure instance package, the foundational host/rank files reached by the arithmetic branch,
and a recursive direct-import audit to ensure no implementation remains hidden behind statement
exports.  Whole-chain assumption/interface review and full Lean compilation remain pending;
Schanuel extraction and Schanuel itself have not begun.

### `sw` adelic data and host/rank integration audit (2026-11-24)

The remaining three large integration files have now been read in full.  The 648-line adelic
package constructs `AFs`, `CuspS`, `ThS`, `KfinS`, `WeilFun`, `RecFun`, the positive-density real
measure, tower/lower-Witt spaces, and the record bridges into `AllTied`.  Its trivial-tuple measure
scale is obtained by the explicit choice `mY := 1`; it is a construction, not an added analytic
assumption.  The 381-line norm-sum file supplies rational/integral adelic groups, double cosets,
stabilizer weights, and the rank-zero coordinate/norm identities used by the arithmetic host
branch.  The 1,215-line rank-bound file is a broad integration layer: its named monotonicity result
is elementary, while the body proves host/CM, signature, Fock/Weyl, local-place, and lattice-scale
bridges.  Its final principal-datum result remains explicitly conditional on `DiffKPrincipal` and
`CcNorm`; neither condition is silently promoted to a theorem.

These three files and eleven previously fully read direct imports of the rank-bound layer were
added to the authoritative manifest.  The manifest now validates at 1,037 unique files / 115,976
nonempty lines, with no missing paths, duplicate paths, line-count mismatches, SHA mismatches, or
recorded source-risk hits.  A UTF-8-aware validation was required because legacy PowerShell
decoding otherwise produces false missing-file reports for Unicode filenames.

This does not close `sw`: direct-import comparison exposes at least 169 unregistered immediate
dependencies below the newly registered aggregation modules, concentrated in Frobenius/host,
Harder--Narasimhan, graded-Weyl/Fock, Satake/Iwasawa, and adelic height branches.  Recursive closure,
whole-chain interface review, and a full Lean build remain pending.  Schanuel extraction and
Schanuel itself have not begun.

### `sw` statement suppliers and lower adelic dependencies (2026-11-24)

The forty-three statement wrappers immediately used by the adelic/Fock integration files were
checked against their exported implementations.  Their forty-three next-layer suppliers were then
read in full.  The constructive part includes the Weyl killed-order induction, the unimodularity of
the real indefinite unitary group, local-to-global quadratic-norm obstructions, hyperbolic
completion, sign-basis and signature normal forms, finite-adelic norm-minus-one, explicit standard
Hermitian spaces, two-step unipotent compact reduction, and the adelic unitary action/embedding
formalism.

Several boundaries remain essential.  `RootOfUnityEightQMemCoeffGaloisSubfield.lean` packages
capitulation, coefficient-field, and roots-of-unity inputs as fields of `Pre` and `Base`; it proves
consequences of those fields but not their unconditional existence.  Likewise
`FamilyMassVolumeIdentityOfClassDecomp.lean` proves mass equals volume from `DefClassDecomp`, while
the finite double-coset decomposition is still an explicit premise.  The final `ProductInfFin`,
`AtRealSpec`, `HypOpenCompact`, `ConstTermExists`, `DefiniteCuspidal`, `ToScalarMem`, and `EmbSpec`
items in `AdelicUnitaryGroups.lean` are proposition definitions, not established theorems.

These forty-three files add 5,146 nonempty lines.  The authoritative manifest validates at 1,133
unique files / 125,034 nonempty lines, with no missing paths, duplicate paths, line-count or SHA
mismatches, or recorded source-risk hits.  Their direct imports expose thirty-one unregistered
files, concentrated in the remaining local-norm suppliers, real-place polar decomposition,
Satake/Iwasawa standard-form modules, host/tower foundations, and shared `Imports` bridges.

This does not close `sw`.  Recursive supplier closure, whole-chain assumption/interface review,
and a full Lean build remain pending.  Schanuel extraction and Schanuel itself remain behind those
gates.

### adelic norm, theta-data, and Frobenius supplier audit (2026-11-24)

Thirty-one direct suppliers below the preceding adelic/Fock batch were read in full.  The genuine
constructive content includes enlarging finite sets of places for S-units, the ultrametric square
root contraction, admissible local-norm construction, odd-place norm forms, orthogonalization of
symmetric forms, local quadratic roots, real indefinite-unitary polar decomposition, standard
Hermitian forms and signatures, explicit place/valuation bridges, and a cyclic-power host-field
construction with Artin descriptions of Frobenius, inertia, and decomposition groups.

The interface boundary is substantial.  `DataHost`, `DataSpaces`, `DataTheta`, and
`RhoDetPrimeEqMuTildeMulChiPow` put many arithmetic, signature, theta, pairing, and local-theory
facts into structure fields.  `TiedWeil` likewise makes automorphy, unitarity, theta realization,
and the theta integral formula fields of `WeilTied`.  `StandardLattice` is mostly a catalogue of
proposition interfaces plus wiring theorems; it does not prove its mass-volume, discrete-series,
level-index, or family estimates.  `InvolutionInvariants` constructs the unitary subgroup and Haar
measure and proves that right invariance implies inversion invariance, but `Unimodular` itself is a
proposition definition.  These items are therefore not counted as unconditional analytic results.

These thirty-one files add 5,848 nonempty lines.  The authoritative manifest validates at 1,164
unique files / 130,882 nonempty lines, with no missing paths, duplicate paths, UTF-8 failures,
line-count or SHA mismatches, or recorded source-risk hits.  Their direct imports expose fifty-nine
unregistered files.  The next frontier includes the implementations behind the two statement-only
S-unit wrappers, Fock Gram proof suppliers, Frobenius host-field foundations, local-ring data,
standard-lattice dependencies, and tame-inertia group theory.

This still does not close `sw`.  Recursive supplier closure, whole-chain assumption/interface
review, and a full Lean build remain pending.  Schanuel extraction and Schanuel itself remain behind
those gates.

### S-unit and local-norm implementation descent (2026-11-24)

The S-unit/local-norm subbranch was followed through ten first-level implementations, thirteen
eight-line statement forwarders, and ten forwarded implementations.  The two principal bounds are
genuine proofs: `first_inequality_sUnits` combines a quadratic extension, S-unit Hilbert 90,
square-class index identities, and finite/infinite-place counts; `two_pow_le_index_locNorm` builds
independent local-norm cosets using local nonnorms and simultaneous finite/real approximation.

The lower implementations also genuinely prove simultaneous approximation modulo local squares,
existence of a local nonnorm from nonsquare normal forms, preservation of S-units under extension
and conjugation, and S-unit Hilbert 90 after correcting exterior valuations by a global unit.
The thirteen `Statement` files add no mathematical content: each only forwards a named theorem to
its implementation.  The short involution index formula remains a wiring result whose two lower
index identities still require recursive review.

This descent adds thirty-three files / 1,765 nonempty lines.  The authoritative manifest validates
at 1,197 unique files / 132,647 nonempty lines, with no missing paths, duplicate paths, UTF-8
failures, line-count or SHA mismatches, or recorded source-risk hits.  Fifteen new direct imports
remain below this subbranch: eleven statement forwarders and four substantive suppliers covering
weak approximation, local nonsquare normal forms, even-order units, and prescribed unit valuations.

This is progress inside the `sw` branch, not closure of it.  The remaining recursive frontier,
whole-chain assumption/interface review, and a full Lean build are still pending; Schanuel work
has not started.

### S-unit/local-norm recursive supplier closure (2026-11-24)

The remaining S-unit/local-norm suppliers were recursively audited through four more layers:
eleven statement bridges plus weak approximation and local defect normal forms; thirteen group,
S-unit, and local-square implementations; six defect/high-unit suppliers; and the final three
higher-unit index implementations.  The statement files are forwarding wrappers only.  Their
targets, however, contain genuine proofs.

The closed chain now includes simultaneous finite/real weak approximation, construction and rank
of S-units, quadratic Galois and embedding extension, local nonsquare normal forms, defect
descent, higher-unit square containment, residue-representative bounds, and the involution index
identities used by the first S-unit inequality.  No unregistered direct import remains below this
targeted S-unit/local-norm chain.

This closure adds thirty-seven files / 1,890 nonempty lines after the previous checkpoint.  The
authoritative manifest validates at 1,234 unique files / 134,537 nonempty lines, with no missing
paths, duplicate paths, UTF-8 failures, line-count or SHA mismatches, or recorded source-risk hits.
Across all already registered files in the broader `AdelicLatticeProofs` directory, eight shared
dependencies still remain; they belong to lattice, wave-independence, Hermitian-standard-lattice,
and global projective-lattice branches rather than the now-closed S-unit descent.

This closes one recursive subbranch, not `sw` or the RH chain.  Frobenius/host, Fock/graded-Weyl,
Satake/Iwasawa, the eight shared adelic-lattice dependencies, whole-chain review, and a full Lean
build remain pending.  Schanuel extraction has not started.

### Fock/Gram actual-use boundary and consumer descent (2026-11-24)

The Fock/Gram descent distinguishes imported interfaces from constants actually used by the RH
consumer path.  `CovolGram`, Fock conjugate symmetry and sesquilinearity, Hermitian tensor Gram
identities, `SubIndexNorm`, and the conditional construction `hermDual_of` contain genuine proofs.
In contrast, `DetSymPow.lean` only defines substitution helpers, `FockPerm.lean` stops at helper
lemmas, and the `Statement*` files only define propositions.  Despite its name,
`SymGramPosSemidef.lean` proves neither `SymGramPosSemidef` nor `SymGramPosDef`; it exports only
`fockHerm`, `subIndexNorm`, and `hermDual`.

The two inspected RH consumers use only `hermDual`.  They obtain unimodularity of frame and
standard lattices from the Gram determinant being a unit; the unused symmetric-power,
permanent, and positivity imports provide no hidden theorem.  The consumer descent also exposes
an assumption boundary: `DiscreteSeriesHermitianUnique.lean` packages roughly sixty published
automorphic, trace-formula, theta, and representation-theoretic inputs as fields of
`Hypotheses₂`, rather than proving them there.  `WeilTensorModels`, `ThetaIntegralsAgree`,
`DictAt`, and `NormSmall` are predominantly model or proposition interfaces, while the cusp-lift,
Heisenberg-combination, support-splitting, and frame-coordinate files contain substantive proofs.

This batch adds twenty-six unique files / 2,160 nonempty lines.  The authoritative manifest
validates at 1,260 unique files / 136,697 nonempty lines, with no missing paths, duplicate paths,
line-count or SHA mismatches, or recorded source-risk hits.  The broad direct-import frontier of
the consumer batch contains eighty-eight unregistered files / 18,778 physical lines, including
sixty-one `PublishedTheorems` wrappers.  Those imports are not all proof-term dependencies of the
Fock result and remain subject to call-sensitive review.

The effective Hermitian-dual slice of the Fock branch is source-closed, but the broader graded
Weyl/automorphic import surface is not.  Under the revised research policy, further RH descent is
prioritized by its ability to supply the explicit height, determinant, multiplicity, or
local-to-global interfaces listed in `SCHANUEL-TOOLCHAIN-READINESS.md`, rather than by raw import
closure alone.

### Targeted product-formula and Moriwaki transfer audit (2026-11-24)

Nine files were audited specifically against the depth-one EAJLB certificate-propagation gap.
The function-field and arithmetic-curve files contain genuine place construction and product-
formula proofs.  `PGridSeparation.lean` genuinely obtains lower evaluations on a finite root-of-
unity grid, and the Moriwaki files genuinely assemble several conditional height, packing, and
nefness interfaces.

None of these results is anchored to the prescribed complex Khovanskii solution.  The root-grid
argument selects favourable algebraic/geometric points; the arithmetic-curve formula applies to
finite algebraic data; and the Moriwaki conclusion retains unproved leaf assumptions.  They do
not turn small jets at `(log 2, log 3)` or a general fixed exponential-algebraic point into a
nonzero product-formula object.  `RH-HEIGHT-TO-EAJLB-AUDIT.md` records the exact boundary and the
minimal missing interface `AnchoredCertificatePropagation(K)`.

This targeted batch adds nine unique files / 741 nonempty lines.  The authoritative manifest
validates at 1,269 unique files / 137,438 nonempty lines, with 1,269 well-formed manifest rows and
no duplicate registered path.  The result sharpens rather than closes the Schanuel readiness
gate: RH height infrastructure can support the place-by-place budget after an anchored global
object is constructed, but it does not construct that object.


### Schanuel extraction target corrected after Roy source audit (2026-11-24)

A direct rereading of Roy's 2001 criterion invalidates the previously proposed universal
`D1-EAJLB` jet lower bound.  Waldschmidt's auxiliary-function theorem constructs nonzero Roy-box
polynomials with `exp(-N^u)` grid jets for every genuine exponential tuple, including
`(log 2, log 3; 2, 3)`.  Roy's conjectural direction is that the existence of this small
sequence implies the required transcendence-degree lower bound; it does not deny the sequence.
`EAJLB-INVALIDATION-AND-CORRECTED-TARGET.md` records the correction, and the old specification is
marked rejected.

The corrected target `D1-EAAC` treats the Roy-small family as input and must combine it with the
Khovanskii certificate and the algebraic locus forced by an assumed low transcendence degree to
produce a different nonzero arithmetic object.  For the two-logarithm pressure test,
`LOW-TRDEG-RESULTANT-OBJECT.md` gives the first valid candidate: under an irreducible relation
`G(log 2,log 3)=0`, it forms `Res_V(G(U,V), P(mU+V,3*2^m))`.  Hermite--Lindemann proves
nonvanishing, and one resultant factor retains the Roy-small upper bound.  The available
single-logarithm lower bound still costs approximately `N^3.6`, so no contradiction
has yet been obtained.

Three auxiliary boundaries/tools were also isolated: shrinking archimedean mass loses the Roy
scale; ordinary polynomial resultants cannot anchor the positive-dimensional certificate variety;
and the logarithmic-axis jet matrix is a positive doubly confluent exponential determinant with
an explicit factorial/Vandermonde lower bound.  The active gate is now a simultaneous lower bound
for the structured low-transcendence resultant family, with quotient-slope tools used only if they
preserve a genuine extra factor from the assumed algebraic locus.  No additional Lean source file
was registered in this correction, so the manifest remains 1,269 unique files / 137,438 nonempty
lines.

### Finite-rank selector and derivation-Hankel extraction (2026-11-24)

The corrected Schanuel interface has been pressure-tested beyond the individual resultant.  A
fixed-degree companion-matrix selector has selected-branch rank one: every monomial of
`det(H+sum_i T_iM_(q_i))` contains only one selector-small or Roy-small factor.  Direct sums,
tensor powers, and jet prolongations repeat the same Pade normalization cost.  Likewise, many
curve resultants remain small under only the single functional `A -> A(log 2)`; Taylor translation
shows that the uncontrolled complementary columns restore the forbidden degree-height product.

A focused 443-line RH source audit found analytic trace-class factorization, finite nuclear-norm
bounds, tensor trace products, and the previously audited finite HN slope library, but no Fredholm
determinant with integral exterior coefficients or compressed common denominators.  The positive
new tool is an exact Hankel factorization for `(D^kP)(z,w)`: its full determinant is independent of
`z` and is a nonzero integer at nonzero integer `w`.  It forces Roy-small polynomials to have
derivation rank above half the controlled jet length, while also proving that the raw rank cannot
drop merely from `G(log 2,log 3)=0`.  A closing construction must introduce a genuinely coupled
second operator or mapping cone.  No Lean source registration changed; the manifest remains 1,269
unique files / 137,438 nonempty lines.
