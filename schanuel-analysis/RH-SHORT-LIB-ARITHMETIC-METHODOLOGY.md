# RH short proof: arithmetic `Lib` supplier methodology

## 0. Scope and evidence discipline

This audit covers exactly the eight requested arithmetic supplier domains in the readable short proof:
`Analytic`, `ClassField`, `CM`, `Cyclotomic`, `GaloisRep`, `PadicComparison`, `PadicHodge`, and `Shimura`.
The authoritative inventory contains **189 modules and 117,104 physical lines**, not 219 modules.
Every module has one row in section 5. A direct consumer means a literal import by a `New` module.
A listed interface name means that a declaration exported by the supplier occurs lexically in the non-comment code of that direct consumer.
An import with no declaration-name hit may supply notation, instances, namespaces, or declarations used through another imported interface; it is not promoted to a theorem-consumption claim.
Transitive closure is proof-loading evidence, not evidence that every theorem in the module is used.
This is an interface and methodology audit; it does not reprove the cited class-field, comparison, CM, or Shimura theorems.

| domain | modules | lines | directly imported by `New` | role in the RH proof |
|---|---:|---:|---:|---|
| `Analytic` | 10 | 3,545 | 6 | zero symmetry, Landau/Tauberian conversion, primes in controlled windows |
| `ClassField` | 42 | 23,657 | 14 | characters, reciprocity, auxiliary primes, Selmer relations and counts |
| `CM` | 16 | 8,818 | 6 | CM theta periods, formal expansions, integral sections and finite lattice types |
| `Cyclotomic` | 5 | 3,760 | 1 | Stickelberger/Kolyvagin annihilation and uniform odd-torsion control |
| `GaloisRep` | 31 | 19,133 | 7 | attached representations, local-global compatibility, Selmer and Taylor-Wiles data |
| `PadicComparison` | 18 | 11,766 | 0 | transitive foundation transporting etale classes to Hodge/crystalline filtrations |
| `PadicHodge` | 24 | 17,003 | 2 | Bloch-Kato local conditions and Kisin-frame exponent lattices |
| `Shimura` | 43 | 29,422 | 2 | integral theta geometry, Hecke towers, congruence relations and uniformisation |

## 1. Actual supplier chain

The arithmetic library is not one monolithic black box. Its effective chain is:

```text
analytic bad-zero witness
  -> controlled primes / characters / auxiliary places
  -> CM theta and formal-parameter integral expansions
  -> local Galois conditions and Selmer relation spaces
  -> p-adic comparison / Kisin exponent lattices
  -> Shimura-Hecke geometric realisation and congruence transport
  -> New/{Reduction,Derivatives,Congruences,Spanning,UpperBound} consumers.
```

The main reusable paradigm is therefore **typed transport across realizations**. Each arrow has a distinct contract: nonvanishing or existence, integrality/divisibility, local-global compatibility, uniform dimension/height, and an endpoint consumer. None may be silently replaced by an analogy.

## 2. Domain methodology and exact role

### 2.1 `Analytic`: turn a bad zero into positive arithmetic data

`EntireLFunction`, `Landau`, `QuadraticTwist`, and the PNT modules convert zero information into a pole or sign obstruction and then into a prime-counting statement. `Primes` supplies primes in a specified congruence class and logarithmic window. The transferable pattern is: choose a nonnegative arithmetic weight, expose the hypothetical zero in a transform, and use a Tauberian/positivity theorem to manufacture many controlled finite places. The required hypotheses are an Euler/Dirichlet-series identity, analytic continuation and zero control, positivity, and estimates uniform in the conductor. Schanuel presently has no analogous Euler product attached to an arbitrary exponential relation, so this layer is a supplier pattern, not a direct Schanuel lemma.

### 2.2 `ClassField`: global witnesses with prescribed local behaviour

The class-field modules separate into Hecke-character avatars, local/global reciprocity, places and tame inertia, and Greenberg-Wiles/Selmer counting. The important tool is not merely Chebotarev: it is the package `prescribed local character -> global character/cocycle -> reciprocity relations -> controlled Selmer dimension`. Uniformity depends on conductor, ramification set, roots of unity, and the projectivity/finiteness assumptions in the cocycle modules. For Schanuel this suggests encoding relation primes by Kummer cocycles and using reciprocity to synchronize local jets, but only after the exponential inputs have been descended to a number field and a finite Galois module; arbitrary complex logarithms do not provide that datum.

### 2.3 `CM`: analytic theta objects with integral local expansions

This domain supplies the sharp bridge from complex theta functions to integral formal series: finite CM lattice types, good reduction, formal parameters, logarithmic theta expansions, isogeny/translation integrality, and period normalization. The transferable paradigm is `geometric section + formal coordinate + integral group law -> all-order jet divisibility`. Its nonvanishing inputs are finite-lattice/integral-vacuum statements and its height inputs come from CM periods and short representatives. A general Schanuel tuple is neither torsion nor CM, so one cannot substitute `exp(alpha_i)` into these theta statements. A valid migration would need an actual algebraic group and section whose formal logarithm is the Schanuel exponential relation and whose integral model is uniform in the auxiliary level.

### 2.4 `Cyclotomic`: uniform annihilators rather than pointwise bounds

Stickelberger, Voronoi, and Kolyvagin modules turn reciprocity data into small annihilators and uniform bounds for odd unramified cocycles. The useful new-tool pattern is to seek one bounded-complexity group-ring operator that controls an entire family of local obstructions, rather than bounding each obstruction independently. Transfer requires a genuine cyclotomic/Galois action, an integral module, and an annihilator that remains nonzero on the active relation class. No such action exists canonically for arbitrary complex exponentials.

### 2.5 `GaloisRep`: compatible transport of labels and local conditions

Base change, attached representations, local-global compatibility, pseudocharacters, Selmer modules, and Taylor-Wiles places organize congruences without losing the same eigenlabel. The transferable paradigm is an **identity-preserving lift ledger**: every base-change or congruence step records the representation, local type, Hecke label, lattice, and local condition that survive. This is directly relevant to any proposed multilevel theta amplifier: gain at successive levels counts only if the endpoint is the same active witness. For Schanuel there is currently no attached Galois representation for a hypothetical algebraic dependence among arbitrary exponentials; pseudocharacter compactness cannot create one.

### 2.6 `PadicComparison` and `PadicHodge`: filtered transport with quantitative lattices

The comparison domain is wholly transitive in this proof slice; it underwrites, rather than directly appears in, the `New` files. Crystalline/Hodge-Tate comparison moves etale classes to filtered modules, while the p-adic Hodge modules expose Bloch-Kato local conditions and Kisin frames. The transferable tool is a filtered comparison square in which integrality, Frobenius weights, and lattice index are tracked simultaneously. The sharp prerequisite is geometric/crystalline origin with bounded Hodge-Tate jumps. A formal exponential-polynomial jet does not automatically satisfy these conditions, and period-ring comparison does not prove transcendence or nonvanishing by itself.

### 2.7 `Shimura`: geometric realization and active Hecke consumers

The Shimura modules provide theta moduli, integral models, congruence relations, Hecke towers, trace transfer, and complex uniformisation. Only `HeckeData` and `HolomorphicFamilies` are directly imported by `New`, but their transitive prerequisites make the geometric objects meaningful. The transferable paradigm is to realize analytic sections in a finite-type integral family, use Hecke correspondences to generate controlled copies, and evaluate them through an active trace/period consumer. The method requires PEL-type moduli, good levels, algebraic correspondences, and a nonzero test vector. There is no established Shimura moduli interpretation of a general Schanuel relation.

## 3. Schanuel migration contracts

A faithful migration of this arithmetic supplier stack would have to construct all of the following on the same hypothetical Schanuel relation:

| contract | required object | failure if absent |
|---|---|---|
| algebraic descent | a number field, finite set of places, and integral relation lattice | class-field and p-adic tools are untyped |
| seed nonvanishing | a section/period/jet known nonzero on the active relation | amplification may multiply zero |
| formal integrality | a coordinate and group law giving integral all-order expansions | local valuations have no common denominator budget |
| identity preservation | comparison/base-change/theta maps preserving the endpoint label | multiplicities belong to different witnesses |
| uniform local-global control | conductor-, degree-, and level-uniform Selmer/cocycle bounds | exceptional-place losses can dominate gain |
| quantitative height | Archimedean norm and lattice covolume bounds for the same object | product-formula contradiction cannot close |
| active consumer | a determinant, period, or evaluation functional proved nonzero | divisibility has no terminal contradiction |

The strongest genuinely portable candidate is the composite pattern:

```text
relation lattice
  -> Kummer-like local classes
  -> reciprocity-compatible auxiliary places
  -> integral formal jets
  -> filtered comparison lattice
  -> repeated identity-preserving lifts
  -> one nonzero determinant with global height control.
```

This refines the multilevel-theta idea: the useful multiplicity is accumulated jet/divisibility order on one endpoint determinant, not automorphic representation multiplicity. The arithmetic domains explain how auxiliary primes, local conditions, and integral lattices can keep that accumulation coherent. They do not supply the missing Schanuel seed or endpoint nonvanishing theorem.

## 4. Non-applicability and anti-overclaim ledger

1. A module lying in the `Main` dependency closure does not mean all its declarations are used.
2. A direct import without a declaration-name hit is recorded only as an import edge; notation and typeclass use require a deeper elaborator trace.
3. The formal archive may package deep published inputs as theorem interfaces. This audit records those interfaces and does not claim independent reproval of the literature.
4. CM theta integrality applies to CM elliptic/theta data, not arbitrary values of the complex exponential.
5. Bloch-Kato, Kisin, and comparison tools require p-adic representations of geometric/crystalline type; they cannot be invoked from a bare transcendence relation.
6. Chebotarev produces primes only after a finite Galois extension and conjugacy/open condition have been built.
7. Selmer dimension bounds control typed cohomology classes, not the transcendence degree of arbitrary complex tuples.
8. Shimura and Hecke correspondences preserve algebraic moduli data; an endpoint identification with the original Schanuel determinant remains an independent theorem obligation.

## 5. Exhaustive module ledger

`status=direct` means at least one literal `New` import; `status=transitive` means no literal `New` import but inclusion in the proof dependency closure. Interface entries are exact lexical evidence as defined in section 0.

| module | class | mathematical supply | lines | status | exact direct consumer/interface evidence |
|---|---|---|---:|---|---|
| `Lib.Analytic.DirichletTheta` | DirichletTheta | Theta series of Dirichlet characters, Poisson summation, and `L(s, χ)` as a Mellin transform | 527 | transitive | transitive foundation; no direct `New` import |
| `Lib.Analytic.EntireLFunction` | EntireLFunction | Quadratic twists, polar functions and logarithmic derivatives of Dirichlet L-functions | 209 | direct | `New.Reduction.Zeros.PrimeError`: `IsPolar`, `LSeriesHasSum_mul_vonMangoldt`, `entireL_ne_zero`, `integrableOn_laplace_of_abs_le`, `laplace_pow`, `quadTwist_apply`, `quadTwist_ne_one`, `tendsto_sub_mul_logDeriv_entireL_analyticOrderNatAt` |
| `Lib.Analytic.Landau` | Landau | Landau's lemma | 261 | direct | `New.Reduction.Zeros.Criterion`: `IsPolar.landau` |
| `Lib.Analytic.PolyaVinogradov` | PolyaVinogradov | Gauss sums of primitive characters and the Pólya–Vinogradov bound | 205 | transitive | transitive foundation; no direct `New` import |
| `Lib.Analytic.PrimeNumberTheorem.LFunctionGrowth` | PNT / Tauberian | Growth of Dirichlet L-functions near the line `re s = 1` | 388 | transitive | transitive foundation; no direct `New` import |
| `Lib.Analytic.PrimeNumberTheorem.Tauberian` | PNT / Tauberian | A Tauberian theorem with a power of the logarithm | 378 | direct | `New.Reduction.Zeros.PrimeNumberTheorem`: `eventually_abs_le_inv_pow_of_transform` |
| `Lib.Analytic.PrimeNumberTheorem.ZeroFreeRegion` | PNT / Tauberian | A zero-free region for Dirichlet L-functions | 205 | direct | `New.Reduction.Zeros.PrimeNumberTheorem`: `eventually_norm_logDeriv_entireL_le` |
| `Lib.Analytic.Primes` | Primes | Primes congruent to `1` modulo `M ^ k` with logarithm in a prescribed window | 453 | direct | `New.Reduction.Data.Existence`: `New.exists_prime_modEq_one_log_mem`<br>`New.Spanning.MainTerm.BadTypes`: `New.le_totient_mul_log` |
| `Lib.Analytic.QuadraticTwist` | QuadraticTwist | A prime `d` in a class whose quadratic twists have no zero in a box | 837 | direct | `New.Reduction.Zeros.Criterion`: `exists_entireL_quadTwist_ne_zero` |
| `Lib.Analytic.ZeroSymmetry` | ZeroSymmetry | Zeros of L(s, χ) and of L(1 − s, χ⁻¹) | 82 | transitive | transitive foundation; no direct `New` import |
| `Lib.CM.ChowlaSelberg` | ChowlaSelberg | Odd class number, ζ_K = ζ·L(s, χ), theta functions with CM and Chowla–Selberg | 757 | direct | `New.Derivatives.Vacuum.TightFrames`: `CMLattice.chowla_selberg` |
| `Lib.CM.ConjugateCurve` | ConjugateCurve | Galois conjugates of CM curves: conjugate sections, isogenies and translates of θ | 764 | transitive | transitive foundation; no direct `New` import |
| `Lib.CM.FiniteLattices` | FiniteLattices | Finitely many CM lattices | 189 | direct | `New.Derivatives.Vacuum.IntegralVacuum`: `exists_norm_twistedTranslate_theta_le` |
| `Lib.CM.FormalGroup.FormalParameter` | formal groups | The formal parameter | 318 | direct | `New.Derivatives.FormalGroup.FrobeniusCongruence`: `norm_coeff_le_one_of_lt` |
| `Lib.CM.FormalGroup.InseparableDegree` | formal groups | The inseparable degree | 389 | transitive | transitive foundation; no direct `New` import |
| `Lib.CM.FormalGroup.IntegralParameter` | formal groups | Integral series rings 𝔬[[T]], congruence parts of power series, a functional equation | 659 | transitive | transitive foundation; no direct `New` import |
| `Lib.CM.FormalGroup.PrimeNotation` | formal groups | Notation at a prime, and elements of prime-power norm at split primes | 406 | direct | `New.UpperBound.Size.ShortColumns`: `piPrimeValuation`, `positivePartnerExponents` |
| `Lib.CM.GoodReduction` | GoodReduction | CM lattices as multiples of fractional ideals, and good reduction of CM curves | 820 | transitive | transitive foundation; no direct `New` import |
| `Lib.CM.Integrality.Doubling` | theta integrality | Doubling formulas for θ and σ and the quartic forms of doubling | 364 | transitive | transitive foundation; no direct `New` import |
| `Lib.CM.Integrality.IntegralSections` | theta integrality | The integrality principle in one variable | 537 | transitive | transitive foundation; no direct `New` import |
| `Lib.CM.Integrality.IsogenyIntegrality` | theta integrality | Isogenies and translates act integrally on expansions | 166 | transitive | transitive foundation; no direct `New` import |
| `Lib.CM.Integrality.LogTheta` | theta integrality | The logarithm of the theta function of a CM lattice and the integral group law | 705 | direct | `New.Derivatives.FormalGroup.Resolution`: `hasSubst_translatedY_subst`, `mem_multiSeriesRing_iff`, `multiSeriesRing`, `pderiv_subst_linearSeries`, `rescale_subst_linearSeries_eq_mul`, `smul_mem_multiSeriesRing`, `subst_mem_multiSeriesRing` |
| `Lib.CM.Integrality.TorsionValues` | theta integrality | Integrality of values of sections at torsion points | 439 | transitive | transitive foundation; no direct `New` import |
| `Lib.CM.KroneckerLimit` | KroneckerLimit | Kronecker's first limit formula | 396 | transitive | transitive foundation; no direct `New` import |
| `Lib.CM.Sigma.Basic` | sigma / theta | Sigma and Weierstrass functions, lattice invariants and lattices with complex multiplication | 971 | direct | `New.Spanning.Frames.RealPlaceGauge`: import edge; no declaration-name lexical hit |
| `Lib.CM.Sigma.ThetaSections` | sigma / theta | Theta functions of a CM elliptic curve: Weierstrass equation and spanning monomials | 938 | transitive | transitive foundation; no direct `New` import |
| `Lib.ClassField.Avatar.HeckeBaseChange` | Hecke avatars | Base change of U(1) and Hecke characters, their L-functions and parallel twists | 451 | direct | `New.UpperBound.Objects.Columns`: `AlgHeckeChar.baseChange`, `WeilData.charUnramifiedAt_upsilon` |
| `Lib.ClassField.Avatar.LocalGlobalCompatibility` | Hecke avatars | Local-global compatibility for the ℓ-adic avatar of an algebraic Hecke character | 226 | transitive | transitive foundation; no direct `New` import |
| `Lib.ClassField.GaloisCohomology.ContinuousCocycles` | Galois cohomology | Continuous cohomology of discrete modules: cocycles, H², cyclic classes, local Artin map | 725 | transitive | transitive foundation; no direct `New` import |
| `Lib.ClassField.GaloisCohomology.KummerCyclicClasses` | Galois cohomology | Cup products, Hilbert 90, Kummer cocycles and cyclic symbols in Galois cohomology | 746 | transitive | transitive foundation; no direct `New` import |
| `Lib.ClassField.GaloisCohomology.ShapiroCorestriction` | Galois cohomology | Shapiro's lemma, corestriction and reduction of H² statements to steps of prime index | 405 | transitive | transitive foundation; no direct `New` import |
| `Lib.ClassField.GaloisCohomology.TameSelmerCocycles` | Galois cohomology | Selmer groups unramified outside a set and cocycles of tamely ramified actions | 304 | direct | `New.Congruences.FirstOrder.EvenClasses`: `exists_conj_side_detects`, `mem_selmerModule_iff`, `mem_selmerModule_of_eq_zero_on_inertiaAbove`<br>`New.Congruences.Selmer.SelmerData`: `cocycle_apply_inv`, `localCocycles`, `mem_selmerModule_iff`, `mem_selmerModule_of_subset` |
| `Lib.ClassField.GaloisCohomology.TateIndexFormula` | Galois cohomology | Coker/ker indices and Tate's index formula for cyclic actions of prime order | 464 | transitive | transitive foundation; no direct `New` import |
| `Lib.ClassField.Global.AlbertBrauerHasseNoether` | global class field | Real place symbols, the second inequality and Albert–Brauer–Hasse–Noether | 745 | transitive | transitive foundation; no direct `New` import |
| `Lib.ClassField.Global.ArtinMap` | global class field | The global Artin map: product of local symbols, continuity, splitting and norms | 305 | transitive | transitive foundation; no direct `New` import |
| `Lib.ClassField.Global.ArtinReciprocity` | global class field | Artin's reciprocity law and the sign law | 563 | transitive | transitive foundation; no direct `New` import |
| `Lib.ClassField.Global.CMSplittingCharacters` | global class field | CM fields: complex conjugation, invariant ideles and splitting characters | 919 | direct | `New.Congruences.Selmer.AuxiliaryPrimes`: `IsFrob.conjPlace_conjGal`, `IsPlaceOver.conjPlace_star`, `conjPlace`, `idOrConjInv`<br>`New.Derivatives.Field.WeilData`: `New.nonempty_splittingChar`, `upsilon_atUniformizer_eq_neg_one` |
| `Lib.ClassField.Global.Chebotarev` | global class field | Chebotarev: Frobenii at primes of degree one in every nonempty open set | 109 | direct | `New.Congruences.Selmer.AuxiliaryPrimes`: `New.chebotarev` |
| `Lib.ClassField.Global.ExistenceTheorem` | global class field | Kummer characters, power indices and the existence theorem for totally complex fields | 1018 | direct | `New.Congruences.Selmer.AuxiliaryPrimes`: `exists_comp_artinMap` |
| `Lib.ClassField.Global.NormTheorems` | global class field | Surjectivity of the Artin map, Hasse's norm theorem and norm groups of cyclic extensions | 238 | transitive | transitive foundation; no direct `New` import |
| `Lib.ClassField.GreenbergWiles.CocycleCounts` | Selmer counting | Counts of trivialised Galois cocycles for projective modules and central scalars | 798 | transitive | transitive foundation; no direct `New` import |
| `Lib.ClassField.GreenbergWiles.Relations` | Selmer counting | Relations at split primes | 619 | direct | `New.Congruences.Selmer.Count`: `Avoids`, `RelationSetting`, `cocycles`, `exists_card_cocycles_le`, `localCocycles`, `relations` |
| `Lib.ClassField.GreenbergWiles.RelationsModL` | Selmer counting | Relations modulo ℓ | 471 | direct | `New.Congruences.FirstOrder.KummerMaps`: `exists_pow_le_card_reductions`, `reductions` |
| `Lib.ClassField.GreenbergWiles.SelmerLevels` | Selmer counting | Selmer cocycles, N-units, split places and the equivariant S-unit theorem | 658 | direct | `New.Congruences.Selmer.SelmerData`: `selmerZ1` |
| `Lib.ClassField.GreenbergWiles.SelmerRelations` | Selmer counting | Relations at split primes and their number (Greenberg–Wiles) | 488 | transitive | transitive foundation; no direct `New` import |
| `Lib.ClassField.GreenbergWiles.SplitPrimeReciprocity` | Selmer counting | Trivialised cocycles and power residue relations at split primes | 937 | transitive | transitive foundation; no direct `New` import |
| `Lib.ClassField.Grunwald` | Grunwald | Grunwald's theorem in prime degree and CM steps with prescribed local behaviour | 936 | transitive | transitive foundation; no direct `New` import |
| `Lib.ClassField.HeckeCharacter.AlgebraicValues` | Hecke characters | Values of algebraic Hecke characters | 476 | direct | `New.Derivatives.Field.WeilData`: `exists_chiFin_pow_eq_prod`<br>`New.UpperBound.Seesaw.AdmissibleCombinations`: `chiFinAlgebraic`, `chiFinAlgebraic_apply`, `norm_padic_eq_one`, `norm_padic_eq_prod` |
| `Lib.ClassField.HeckeCharacter.Basic` | Hecke characters | Characters of U(1) of a CM field: existence, weights and conjugates | 829 | transitive | transitive foundation; no direct `New` import |
| `Lib.ClassField.HeckeCharacter.SplitTameCharacters` | Hecke characters | Splitting character on U(1), characters tamely ramified at split places, theta integrals | 433 | direct | `New.Reduction.Data.LevelAndTwists`: `ReadsAt.star`, `hasWeight_upsilonU1_zpow`<br>`New.UpperBound.Kernels.JetConjugatesAndBounds`: `ReadsAt.star`, `upsilonU1_hasWeight`<br>`New.UpperBound.Objects.LiftLawsModuloN`: `ReadsAt.star`, `residueAt`, `residueAt_eq_zero` |
| `Lib.ClassField.HeckeCharacter.SplittingCharacters` | Hecke characters | Splitting characters | 191 | transitive | transitive foundation; no direct `New` import |
| `Lib.ClassField.HeckeCharacter.TameModulus` | Hecke characters | Characters on determinants, local values and characters tame for a modulus | 435 | direct | `New.UpperBound.Objects.AuxiliaryPair`: `Modulus.levelOfSubgroup`, `Modulus.stdLevelIndex_levelOfSubgroup`, `apply_det_eq_prod`<br>`New.UpperBound.Objects.Columns`: import edge; no declaration-name lexical hit |
| `Lib.ClassField.HeckeL.ContinuationAtOne` | Hecke L-functions | Analyticity at 1 of L-functions of nontrivial Hecke characters | 957 | transitive | transitive foundation; no direct `New` import |
| `Lib.ClassField.HeckeL.EulerProduct` | Hecke L-functions | Euler products over primes of a number field and densities at primes of degree one | 621 | direct | `New.Spanning.MainTerm.Frequencies`: `eulerProd`, `eulerProd_ne_zero_and_abs_log_norm_le`, `hasSum_eulerProd` |
| `Lib.ClassField.HeckeL.IdelicThetaSum` | Hecke L-functions | Idelic theta sums over principal ideles as Riemann sums | 447 | transitive | transitive foundation; no direct `New` import |
| `Lib.ClassField.Local.ArtinMap` | local class field | Local and global Artin maps, algebraic Hecke characters and tame inertia | 1115 | transitive | transitive foundation; no direct `New` import |
| `Lib.ClassField.Local.InvariantMap` | local class field | The local invariant Br(k) ≅ Q/Z and its behaviour under restriction and maps of local fields | 352 | transitive | transitive foundation; no direct `New` import |
| `Lib.ClassField.LocalDuality.CrystallineDuality` | LocalDuality | Classes of Galois lattices, pairings and local duality for crystalline cocycles | 856 | transitive | transitive foundation; no direct `New` import |
| `Lib.ClassField.LocalDuality.DualityInequality` | LocalDuality | The inequality of local Tate duality for orthogonal groups of cocycles | 373 | transitive | transitive foundation; no direct `New` import |
| `Lib.ClassField.LocalDuality.KummerFiniteness` | LocalDuality | Index of l-th powers in a local field and finiteness of Kummer 1-cocycles | 388 | transitive | transitive foundation; no direct `New` import |
| `Lib.ClassField.Places.DecompositionCompletion` | places / inertia | Decomposition groups of places above p as Galois groups of local fields in ℚ̄_p | 844 | transitive | transitive foundation; no direct `New` import |
| `Lib.ClassField.Places.DecompositionCyclotomic` | places / inertia | Decomposition and inertia groups, and cyclotomic characters at Frobenii and inertia | 394 | direct | `New.Reduction.Data.FieldsAndPlaces`: `cycloField` |
| `Lib.ClassField.Places.GaloisDefs` | places / inertia | Vocabulary of Galois theory: places, decomposition, Frobenius elements and inertia | 256 | transitive | transitive foundation; no direct `New` import |
| `Lib.ClassField.Places.Ideles` | places / inertia | Finite ideles, principal ideles and the class group; finite index of open subgroups | 434 | transitive | transitive foundation; no direct `New` import |
| `Lib.ClassField.Places.LocalFields` | places / inertia | Local fields: Frobenius, uniformisers, normalised valuation, extensions, unramified characters | 695 | transitive | transitive foundation; no direct `New` import |
| `Lib.ClassField.Places.ProfiniteGalois` | places / inertia | Profinite Galois groups: continuity, restriction maps and the Galois correspondence | 272 | transitive | transitive foundation; no direct `New` import |
| `Lib.ClassField.Places.TameInertia` | places / inertia | Tame inertia, Frobenius on roots of unity over ℚ_p, the cyclotomic character, Weil pairs | 534 | transitive | transitive foundation; no direct `New` import |
| `Lib.ClassField.Places.ValuationSubrings` | places / inertia | Valuation subrings over primes, primes from p-adic embeddings, and the efg formula | 630 | direct | `New.Derivatives.Field.PrimeDecomposition`: import edge; no declaration-name lexical hit |
| `Lib.Cyclotomic.Kolyvagin.DerivativeCocycles` | Kolyvagin systems | Kolyvagin's derivative cocycles from Gauss sums, for one set of primes | 1034 | transitive | transitive foundation; no direct `New` import |
| `Lib.Cyclotomic.Kolyvagin.ReciprocityComponentBounds` | Kolyvagin systems | Reciprocity laws and Stickelberger and Kolyvagin bounds for odd-part cocycles | 1168 | transitive | transitive foundation; no direct `New` import |
| `Lib.Cyclotomic.OddSha` | OddSha | Detecting unramified cocycles and a uniform bound for a model of the odd part of Ш | 681 | direct | `New.Congruences.FirstOrder.TraceRelations`: `New.exists_length_shaOdd_le`<br>`New.Congruences.FirstOrder.TrianglePrimes`: `New.OddPart.exists_detecting_points_mem_ker` |
| `Lib.Cyclotomic.Stickelberger` | Stickelberger | A weak form of Stickelberger's theorem for Gauss sums, and a family of Jacobi-type quotients | 416 | transitive | transitive foundation; no direct `New` import |
| `Lib.Cyclotomic.Voronoi` | Voronoi | A small nonzero integer in all Stickelberger ideals via Voronoi's congruence | 461 | transitive | transitive foundation; no direct `New` import |
| `Lib.GaloisRep.BaseChange.CommutingHeckeFamilies` | base change | Steps E'/E of base change and commuting families of Hecke operators | 642 | transitive | transitive foundation; no direct `New` import |
| `Lib.GaloisRep.BaseChange.CongruenceLevelMatching` | base change | Matching unit pairs at congruence levels and at unramified places of a step | 900 | transitive | transitive foundation; no direct `New` import |
| `Lib.GaloisRep.BaseChange.Defs` | base change | Twisted norms, matching pairs and base change maps for unitary groups | 233 | transitive | transitive foundation; no direct `New` import |
| `Lib.GaloisRep.BaseChange.GlobalRoot` | base change | Idele Hasse principle, unitary roots and rationality of adelic roots up to coboundary | 1015 | transitive | transitive foundation; no direct `New` import |
| `Lib.GaloisRep.BaseChange.IwahoriEigenforms` | base change | Hilbert 90 for the pro-p Iwahori group and base change of Iwahori eigenforms | 837 | transitive | transitive foundation; no direct `New` import |
| `Lib.GaloisRep.BaseChange.PrimeDegreeTransfer` | base change | Base change in prime degree for definite U(n): a weak base change eigenform | 922 | transitive | transitive foundation; no direct `New` import |
| `Lib.GaloisRep.BaseChange.ShintaniLift` | base change | Base change at an inert place carries a label to its Shintani lift | 400 | transitive | transitive foundation; no direct `New` import |
| `Lib.GaloisRep.BaseChange.StepMatchingPairs` | base change | Hecke-stable matching pairs for a step E'/E at split matched places | 590 | transitive | transitive foundation; no direct `New` import |
| `Lib.GaloisRep.BaseChange.TwistedTraceIdentity` | base change | Twisted trace identity for a step E'/E of CM fields of prime degree | 1026 | transitive | transitive foundation; no direct `New` import |
| `Lib.GaloisRep.Hilbert90.TameActions` | nonabelian descent | Hilbert 90 for GL_n and units under tame actions on Artinian, finite or profinite rings | 728 | transitive | transitive foundation; no direct `New` import |
| `Lib.GaloisRep.Hilbert90.UnitaryGroups` | nonabelian descent | Hilbert 90 for unitary groups over profinite rings and for finite ideles | 508 | transitive | transitive foundation; no direct `New` import |
| `Lib.GaloisRep.KillingPolynomials` | KillingPolynomials | Free cocharacter weights force rank n and identify killing polynomials | 492 | transitive | transitive foundation; no direct `New` import |
| `Lib.GaloisRep.LocalGlobal.IwahoriCompatibility` | local-global compatibility | Local-global compatibility at split places for Iwahori eigencharacters and parahoric types | 730 | direct | `New.Congruences.FirstOrder.TiedTraces`: `IsParahoricCompatible`, `hecke_eq_frob_on_parahoricEigenspace`, `isParahoricCompatible_galRep` |
| `Lib.GaloisRep.LocalGlobal.LabelCompatibility` | local-global compatibility | Tame exponents of inertia and local-global compatibility for labelled forms | 515 | direct | `New.Congruences.GaloisRepresentations.SelmerHypotheses`: `IsLabelledAt`, `IsTameExponent.pow_apply_charName` |
| `Lib.GaloisRep.LocalGlobal.LocalFormTypes` | local-global compatibility | Local GL_N(E_w)-action on forms, parahoric types and labels at a split place | 380 | transitive | transitive foundation; no direct `New` import |
| `Lib.GaloisRep.Main.AllRanks` | attached representations / Selmer | Isotypic spaces of eigenforms and attached Galois representations in every positive rank | 798 | transitive | transitive foundation; no direct `New` import |
| `Lib.GaloisRep.Main.AttachedRepresentations` | attached representations / Selmer | Attached Galois representations: traces, characteristic polynomials and rank one | 433 | direct | `New.Congruences.Selmer.StickelbergerSystems`: `norm_eq_one_of_continuous` |
| `Lib.GaloisRep.Main.CuspidalTypes` | attached representations / Selmer | Cuspidal types, multiplicity-free sums and the Hodge–Tate cocharacter | 560 | transitive | transitive foundation; no direct `New` import |
| `Lib.GaloisRep.Main.Defs` | attached representations / Selmer | Weights, Hecke polynomials, eigenforms and the filter of most Frobenii | 324 | direct | `New.Congruences.FirstOrder.KummerMaps`: `FrobeniusDatum` |
| `Lib.GaloisRep.Main.DivisibleSelmerModules` | attached representations / Selmer | Selmer modules with divisible coefficients | 171 | direct | `New.Congruences.GaloisRepresentations.SelmerHypotheses`: `divisibleSelmerLength`, `length_le_divisibleSelmerLength`<br>`New.Congruences.Selmer.Descent`: `length_torsionBy_selmerModule`, `range_selmerModuleMapOfInjective`, `selmerModuleMapOfInjective` |
| `Lib.GaloisRep.Main.LocalConditions` | attached representations / Selmer | Local conditions on ℓ-adic Galois representations and their passage to retracts | 529 | direct | `New.Congruences.LocalLoss.Basic`: `PadicPlaceEmbedding`, `cyclotomicGp_eq_cyclotomicChar` |
| `Lib.GaloisRep.Main.OddRank` | attached representations / Selmer | Attached Galois representations in odd rank and their descent along weak base change | 517 | transitive | transitive foundation; no direct `New` import |
| `Lib.GaloisRep.Main.QuadraticStep` | attached representations / Selmer | Split places over ℚ(√−d) and quadratic steps with prescribed splitting | 574 | transitive | transitive foundation; no direct `New` import |
| `Lib.GaloisRep.Main.SeedRepresentation` | attached representations / Selmer | Seed representations: odd rank, a cuspidal type and free jumps | 862 | transitive | transitive foundation; no direct `New` import |
| `Lib.GaloisRep.Main.SelmerModules` | attached representations / Selmer | Selmer modules, Tate twists, components of cocycles and places above a prime | 315 | transitive | transitive foundation; no direct `New` import |
| `Lib.GaloisRep.Main.SplitCase` | attached representations / Selmer | Attached Galois representations in odd rank: the split case | 669 | transitive | transitive foundation; no direct `New` import |
| `Lib.GaloisRep.Main.ThetaLift` | attached representations / Selmer | Theta lift of an algebraic form to a larger definite unitary group and its Hecke polynomials | 512 | transitive | transitive foundation; no direct `New` import |
| `Lib.GaloisRep.Pseudocharacter.Pseudorepresentations` | pseudocharacters | Spanning criteria, limits of traces and pseudorepresentations | 711 | transitive | transitive foundation; no direct `New` import |
| `Lib.GaloisRep.Pseudocharacter.SemisimpleRepresentations` | pseudocharacters | Semisimple representations: conjugacy, continuity, cancellation and stable lattices | 653 | transitive | transitive foundation; no direct `New` import |
| `Lib.GaloisRep.TaylorWiles` | TaylorWiles | Auxiliary places, base level, integral Hecke algebra and operators at the auxiliary places | 850 | direct | `New.Congruences.FirstOrder.TiedTraces`: `BaseLevel`, `Eigensystem`, `IsOffLevel`, `TaylorWilesPlaces`, `TaylorWilesPlaces.place`, `diagOp`, `diagOp_apply`, `ellIntegralForms`, `eventually_isOffLevel`, `exists_localOperators_aeval_hecke`, `formEnd_ext`, `formsOfLevel`, `formsOfLevel_base_le`, `formsOfLevel_le_of_eigensystem`, `heckeAction`, `heckeAlgebra`, `integralEnd`, `isClosed_heckeAlgebra`, `localGroupAlgebra_le_endPreserving`, `localOperators`, `localOperators.commute_heckeAction`, `mem_formsOfLevel_empty_iff_residueRep_fixed`, `residueRep`, `residueRep_mem_localOperators`, `residueRep_mulSingle`<br>`New.Congruences.FirstOrder.TrianglePrimes`: `TaylorWilesPlaces`, `TaylorWilesPlaces.place`<br>`New.Congruences.GaloisRepresentations.BaseLevelOfLabel`: `BaseLevel`, `Eigensystem`, `ellIntegralForms`, `formsOfLevel`, `formsOfLevel_le_levelSpace`, `repOff` |
| `Lib.GaloisRep.WeightCongruence` | WeightCongruence | ℓ-adic models of algebraic forms and congruences that change the weight | 737 | transitive | transitive foundation; no direct `New` import |
| `Lib.PadicComparison.Completion` | Completion | Derived completeness, adic approximation of comparisons and completed base change | 518 | transitive | transitive foundation; no direct `New` import |
| `Lib.PadicComparison.Crystalline.ComparisonMap` | crystalline comparison | Crystalline comparison: bijectivity on étale charts and spanning of period cohomology | 1278 | transitive | transitive foundation; no direct `New` import |
| `Lib.PadicComparison.Crystalline.DividedPowerEnvelope` | crystalline comparison | Divided power envelopes, lifts modulo divided powers, and one divided power variable | 584 | transitive | transitive foundation; no direct `New` import |
| `Lib.PadicComparison.CrystallineFrobenius` | CrystallineFrobenius | Crystallinity of p-adic cohomology of charted proper schemes and Frobenius congruences | 827 | transitive | transitive foundation; no direct `New` import |
| `Lib.PadicComparison.Descent.AlmostDescent` | p-adic descent | Almost coefficients, v-descent for perfect algebras and acyclicity of tilt points | 940 | transitive | transitive foundation; no direct `New` import |
| `Lib.PadicComparison.Descent.TestCategory` | p-adic descent | Divided power ideal, p-adic test rings, tilt, Witt vectors and reduction modulo p | 657 | transitive | transitive foundation; no direct `New` import |
| `Lib.PadicComparison.Descent.TestCovers` | p-adic descent | p-adic tests: tilts, Fontaine's map, covers by tests and flat base change | 619 | transitive | transitive foundation; no direct `New` import |
| `Lib.PadicComparison.Duality.GoodPairs` | comparison duality | Good pairs: excision, Thom retraction and Alexander duality for principal opens | 727 | transitive | transitive foundation; no direct `New` import |
| `Lib.PadicComparison.Duality.LineIntegration` | comparison duality | Integration over ℙ¹, compared cohomology theories, and moving kernel classes in (ℙ¹)^d | 978 | transitive | transitive foundation; no direct `New` import |
| `Lib.PadicComparison.HodgeTate.ExtCocycles` | Hodge-Tate comparison | Ext¹ classes of cocycles of functors, and contraction on exterior algebras | 355 | transitive | transitive foundation; no direct `New` import |
| `Lib.PadicComparison.HodgeTate.GaloisWeight` | Hodge-Tate comparison | Galois twists and the weight of the Hodge–Tate map | 272 | transitive | transitive foundation; no direct `New` import |
| `Lib.PadicComparison.HodgeTate.GenericFibre` | Hodge-Tate comparison | The ring R[1/p] of a p-adic test and the square-zero extension W(R♭)[1/p]/(ker θ)² | 497 | transitive | transitive foundation; no direct `New` import |
| `Lib.PadicComparison.HodgeTate.Map` | Hodge-Tate comparison | The Hodge–Tate maps λ_h on pairs (S, M): construction, properties and restriction | 855 | transitive | transitive foundation; no direct `New` import |
| `Lib.PadicComparison.HodgeTate.PeriodMap` | Hodge-Tate comparison | The period map for ℓ-adic cohomology on p-adic tests, and Hodge–Tate weights | 375 | transitive | transitive foundation; no direct `New` import |
| `Lib.PadicComparison.Primitive.ComparisonTheorem` | primitive comparison | The primitive comparison theorem and finiteness of p-adic cohomology | 430 | transitive | transitive foundation; no direct `New` import |
| `Lib.PadicComparison.Primitive.PeriodCoefficients` | primitive comparison | Tilts and period coefficients of p-adic tests: products, comparisons, theories | 696 | transitive | transitive foundation; no direct `New` import |
| `Lib.PadicComparison.Primitive.Periods` | primitive comparison | The primitive comparison with period coefficients | 321 | transitive | transitive foundation; no direct `New` import |
| `Lib.PadicComparison.ToricTower` | ToricTower | Wang sequence on C × Bℕ, lines, and root systems of units via periodic sequences | 837 | transitive | transitive foundation; no direct `New` import |
| `Lib.PadicHodge.ArtinSchreierSequence` | ArtinSchreierSequence | W(𝔪^♭), the diagonal tensor module W(C^♭) ⊗ T and the Artin–Schreier sequence | 518 | transitive | transitive foundation; no direct `New` import |
| `Lib.PadicHodge.BlochKato` | BlochKato | Bloch–Kato crystalline cocycles: reduction modulo p^m, rank and vanishing | 898 | direct | `New.Congruences.FirstOrder.TateTwistCocycles`: `crysCocycles.apply_eq_zero_of_cyclotomicGp` |
| `Lib.PadicHodge.Characters` | Characters | p-adic avatars of Hecke characters and local conditions for twists and characters | 1104 | transitive | transitive foundation; no direct `New` import |
| `Lib.PadicHodge.Crystalline.Basic` | crystalline representations | Crystalline and potentially crystalline representations and admissibility | 695 | transitive | transitive foundation; no direct `New` import |
| `Lib.PadicHodge.Crystalline.FixedRatios` | crystalline representations | Bounded poles, φ-fixed elements of B_max, and ratios of periods fixed near 1 | 401 | transitive | transitive foundation; no direct `New` import |
| `Lib.PadicHodge.Crystalline.HodgeTateForms` | crystalline representations | Semilinear forms of given weight: independence, finiteness, and jumps read off a basis | 180 | transitive | transitive foundation; no direct `New` import |
| `Lib.PadicHodge.Crystalline.HodgeTateJumps` | crystalline representations | Hodge frames and Hodge–Tate jumps under operations on representations | 886 | transitive | transitive foundation; no direct `New` import |
| `Lib.PadicHodge.Crystalline.Regularity` | crystalline representations | Regularity of B_max, closure of admissibility, and crystalline descent from inertia | 787 | transitive | transitive foundation; no direct `New` import |
| `Lib.PadicHodge.Kisin.Bicommutant` | Kisin modules | The ring S_B of a chart and extension of S-linear maps of A_inf to B^+ | 579 | transitive | transitive foundation; no direct `New` import |
| `Lib.PadicHodge.Kisin.Charts` | Kisin modules | Power series charts Λ⟦z⟧ in A_inf: Weierstrass division and fixed elements | 829 | transitive | transitive foundation; no direct `New` import |
| `Lib.PadicHodge.Kisin.FrameTheorem` | Kisin modules | The frame theorem for Kisin modules and stability under normalising Galois elements | 1062 | direct | `New.Congruences.Lifting.ExponentLattices`: `frame_theorem`, `frobEUnit_pow_smul_phi_smul_mem_kisinModule`, `kisinAinf_eq_span_kisinModule`, `kisinAinf_le_fracSpan`, `mem_kisinModule_iff_crysForms`, `mem_smul_kisinAinf_of_crysForms`, `pow_smul_gal_sub_mem_span_of_dvd`, `smul_mem_kisinAinf` |
| `Lib.PadicHodge.Kisin.KummerChartDeRham` | Kisin modules | Kummer charts: the different, the primes φ^a E of A_inf and their images in B_dR | 484 | transitive | transitive foundation; no direct `New` import |
| `Lib.PadicHodge.Kisin.KummerChartExistence` | Kisin modules | Witt coefficients, the Frobenius group action and existence of Kummer charts | 458 | transitive | transitive foundation; no direct `New` import |
| `Lib.PadicHodge.Kisin.Modules` | Kisin modules | Kisin modules of Kummer charts: lattices with jump sets, letter projectors, invariant forms | 737 | transitive | transitive foundation; no direct `New` import |
| `Lib.PadicHodge.Kisin.PeriodMatrixBasis` | Kisin modules | Period matrices over a chart: lattice bases and existence for crystalline lattices | 1033 | transitive | transitive foundation; no direct `New` import |
| `Lib.PadicHodge.Kisin.PeriodMatrixFrame` | Kisin modules | The frame theorem for a period matrix, with Frobenius and Galois action on the frame | 508 | transitive | transitive foundation; no direct `New` import |
| `Lib.PadicHodge.Limit.CrystallineLimit` | limit stability | Uniform period bounds and limits of crystalline lattices with bounded jumps | 725 | transitive | transitive foundation; no direct `New` import |
| `Lib.PadicHodge.Limit.TraceLimit` | limit stability | Hodge–Tate jumps with bounded denominators and local conditions at limits of traces | 919 | transitive | transitive foundation; no direct `New` import |
| `Lib.PadicHodge.PeriodRings.Ainf` | period rings | The ring A_inf, the elements ε, μ, τ, ξ, the kernel of θ and adic completeness | 1037 | transitive | transitive foundation; no direct `New` import |
| `Lib.PadicHodge.PeriodRings.AxTheorem` | period rings | Tilting, Fontaine's θ, the ring O_C and Ax's theorem on Galois invariants in ℂ_p | 534 | transitive | transitive foundation; no direct `New` import |
| `Lib.PadicHodge.PeriodRings.CrystallineRings` | period rings | The period rings A, B⁺, B and B_dR⁺: θ, Frobenius, domains and contraction | 1090 | transitive | transitive foundation; no direct `New` import |
| `Lib.PadicHodge.PeriodRings.DeRhamPeriods` | period rings | The cyclotomic action on μ, the period t, and the de Rham field B_dR | 447 | transitive | transitive foundation; no direct `New` import |
| `Lib.PadicHodge.RadiusLemma` | RadiusLemma | The radius lemma: after Frobenius a frame is a constant basis times a unit over A | 542 | transitive | transitive foundation; no direct `New` import |
| `Lib.PadicHodge.TateSen` | TateSen | Tate's vanishing theorem, Hodge–Tate elimination and the filtration of B_dR | 550 | transitive | transitive foundation; no direct `New` import |
| `Lib.Shimura.AbelianScheme.Basic` | abelian schemes | Abelian schemes: base change, finite kernels and constant functions | 511 | transitive | transitive foundation; no direct `New` import |
| `Lib.Shimura.AbelianScheme.IsogenyFlatness` | abelian schemes | Isogenies: factorisation of homomorphisms, finiteness and flatness | 290 | transitive | transitive foundation; no direct `New` import |
| `Lib.Shimura.AbelianScheme.Pairings` | abelian schemes | Pairings of line bundle classes on abelian schemes and their fpqc descent | 389 | transitive | transitive foundation; no direct `New` import |
| `Lib.Shimura.AbelianScheme.TangentCoordinates` | abelian schemes | Étale coordinates at zero, infinitesimal points and unramified torsion | 578 | transitive | transitive foundation; no direct `New` import |
| `Lib.Shimura.ArcExtension` | ArcExtension | Uniformisations over an arc: theta coordinates, Weil pairing and extension of maps | 619 | transitive | transitive foundation; no direct `New` import |
| `Lib.Shimura.ComplexTheta.AppellHumbertData` | complex theta | Theta functions on complex tori: Appell–Humbert data and factors of automorphy | 736 | transitive | transitive foundation; no direct `New` import |
| `Lib.Shimura.ComplexTheta.DimensionFormula` | complex theta | Theta functions on complex tori: dimension formula, base points, multipliers | 790 | transitive | transitive foundation; no direct `New` import |
| `Lib.Shimura.CongruenceRelation.EichlerShimura` | congruence relation | The congruence relation and the trivial action of inertia on ℓ-adic cohomology | 219 | transitive | transitive foundation; no direct `New` import |
| `Lib.Shimura.CongruenceRelation.HeckeNeighbours` | congruence relation | Hecke elements on adelic torsion and reductions of Frobenius twists of Hecke neighbours | 1053 | transitive | transitive foundation; no direct `New` import |
| `Lib.Shimura.CongruenceRelation.KernelReduction` | congruence relation | Reduction of isogeny kernels: Cartier density, the tangent line and torsion sections | 887 | transitive | transitive foundation; no direct `New` import |
| `Lib.Shimura.Deformation.TangentBound` | deformation bounds | Drinfeld lifting over k[ε] and a bound on the tangent space of the moduli scheme | 860 | transitive | transitive foundation; no direct `New` import |
| `Lib.Shimura.Deformation.TangentCount` | deformation bounds | Counting w-torsion points bounds a space of natural semilinear functions by n − 1 | 501 | transitive | transitive foundation; no direct `New` import |
| `Lib.Shimura.Eigenspace` | Eigenspace | Eigenquotients for Hecke eigensystems and the Galois representations they cut out | 769 | transitive | transitive foundation; no direct `New` import |
| `Lib.Shimura.GoodReduction.GaussSums` | theta good reduction | Hermitian tori with multiplications, Gauss sums and unfolding of the Poincaré kernel | 478 | transitive | transitive foundation; no direct `New` import |
| `Lib.Shimura.GoodReduction.MultiplicativeNorm` | theta good reduction | Good reduction of theta tori from shift bounds on kernels of multiplications | 999 | transitive | transitive foundation; no direct `New` import |
| `Lib.Shimura.GoodReduction.TorsionSizes` | theta good reduction | Sizes of theta functions at torsion points: products, bounds and shift bounds | 480 | transitive | transitive foundation; no direct `New` import |
| `Lib.Shimura.HeckeTower.HeckeData` | Hecke towers | Hecke elements in group rings, marked triples, local terms and neat levels | 1000 | direct | `New.Spanning.Unfolding.BesselLevelStructure`: `IsNeat.ne_zero`, `classAut_eq_bot`, `eq_one_of_reduceAt_eq_one`<br>`New.UpperBound.Objects.LiftChains`: `classAut_eq_bot` |
| `Lib.Shimura.HeckeTower.Model` | Hecke towers | Properties of a Kuga–Sato tower, Hecke operators at split places, torsion counts and levels | 929 | transitive | transitive foundation; no direct `New` import |
| `Lib.Shimura.IntegralModel.BallImmersion` | integral models | Balls immerse; holomorphy, arcs and complex points of the covers | 492 | transitive | transitive foundation; no direct `New` import |
| `Lib.Shimura.IntegralModel.PELDataExistence` | integral models | Existence of PEL data at levels good at all safe places, with the form ξ and a Lagrangian | 471 | transitive | transitive foundation; no direct `New` import |
| `Lib.Shimura.IntegralModel.TowerExistence` | integral models | Existence of the model: the tower of Kuga–Sato covers with its congruence relation | 476 | transitive | transitive foundation; no direct `New` import |
| `Lib.Shimura.IntegralModel.UniversalFamily` | integral models | The universal family: models along arcs, rigid fibres and points of linear data | 1056 | transitive | transitive foundation; no direct `New` import |
| `Lib.Shimura.ThetaGroup` | ThetaGroup | Lifts of morphisms to sections of line bundles, and theta structures on abelian schemes | 538 | transitive | transitive foundation; no direct `New` import |
| `Lib.Shimura.ThetaModuli.FamilyFromPoints` | theta moduli | Linear systems and theta families from dense complex points carrying theta tori | 1110 | transitive | transitive foundation; no direct `New` import |
| `Lib.Shimura.ThetaModuli.FlatClosure` | theta moduli | Flat families of ideals cut out by points and the flat closure of theta points | 948 | transitive | transitive foundation; no direct `New` import |
| `Lib.Shimura.ThetaModuli.PELThetaTori` | theta moduli | PEL data, the adelic Riemann form and theta coordinates of polarised period maps | 1144 | transitive | transitive foundation; no direct `New` import |
| `Lib.Shimura.ThetaModuli.ThetaFamilyRigidity` | theta moduli | Theta objects of PEL moduli problems, their pull-backs, and rigidity over local rings | 622 | transitive | transitive foundation; no direct `New` import |
| `Lib.Shimura.ThetaModuli.UniversalFamily` | theta moduli | Existence of the universal theta family over a smooth projective base | 535 | transitive | transitive foundation; no direct `New` import |
| `Lib.Shimura.ThetaNormality.NormalGeneration` | theta normality | Orthogonality of theta translates and balls of integral theta functions | 713 | transitive | transitive foundation; no direct `New` import |
| `Lib.Shimura.ThetaNormality.RiemannRelation` | theta normality | Riemann's theta relation and the reduction of theta functions at a valuation | 721 | transitive | transitive foundation; no direct `New` import |
| `Lib.Shimura.TraceFormula.DefiniteTrace` | trace formula | Trace formula for algebraic forms, finiteness of signed frame classes, the definite side | 607 | transitive | transitive foundation; no direct `New` import |
| `Lib.Shimura.TraceFormula.MarkedDefiniteSums` | trace formula | For a function with a cuspidal type at one place, marked and definite orbit sums agree | 850 | transitive | transitive foundation; no direct `New` import |
| `Lib.Shimura.TraceFormula.TestFunction` | trace formula | Test vectors, and the regular Hecke element that does not kill them | 388 | transitive | transitive foundation; no direct `New` import |
| `Lib.Shimura.Transfer.Lefschetz` | cohomological transfer | h-null Hecke elements and the Lefschetz formula as a sum over marked pairs | 546 | transitive | transitive foundation; no direct `New` import |
| `Lib.Shimura.Transfer.MarkedPairs` | cohomological transfer | Eigenline reflections of a separable matrix, and the term of the count at a marked triple | 231 | transitive | transitive foundation; no direct `New` import |
| `Lib.Shimura.Transfer.WeightOccurs` | cohomological transfer | Coefficient systems from weights and the degrees where Hecke eigensystems occur | 710 | transitive | transitive foundation; no direct `New` import |
| `Lib.Shimura.Uniformisation.AdelicFrames` | uniformisation | Adelic frames over a CM field, torsion classes, period lattices and period maps | 677 | transitive | transitive foundation; no direct `New` import |
| `Lib.Shimura.Uniformisation.AppellHumbert` | uniformisation | Existence in Appell–Humbert: projective embeddings are given by theta functions | 471 | transitive | transitive foundation; no direct `New` import |
| `Lib.Shimura.Uniformisation.BallModel` | uniformisation | Period signatures, analytic families of theta tori and the ball chart of moduli points | 996 | transitive | transitive foundation; no direct `New` import |
| `Lib.Shimura.Uniformisation.HolomorphicFamilies` | uniformisation | Holomorphic families of complex points, jets, uniformisations and theta coordinates | 978 | direct | `New.Appendix.DiscreteSeries.StationaryPosition`: `HolomorphicAt.comp`, `Uniformisation`<br>`New.Derivatives.Vacuum.TightFrames`: `HolomorphicAt.comp`, `Uniformisation`, `lift`<br>`New.Spanning.SecondMoment.FewTranslates`: `Uniformisation` |
| `Lib.Shimura.Uniformisation.LieExponential` | uniformisation | Exponential of compact commutative Lie groups and uniformisation of abelian varieties | 790 | transitive | transitive foundation; no direct `New` import |
| `Lib.Shimura.Uniformisation.ModelExists` | uniformisation | Every full complex object is modelled on a point (g, ℓ) | 462 | transitive | transitive foundation; no direct `New` import |
| `Lib.Shimura.Uniformisation.TorusModel` | uniformisation | Objects modelled on complex tori and their homomorphisms as rational matrices | 802 | transitive | transitive foundation; no direct `New` import |

## 6. Completion status

Inventory coverage: **189/189 modules**.
Direct-import classification: **38 direct, 151 transitive**.
The supplier methodology extraction is complete at source/interface level. It does not establish the missing Schanuel algebraic-descent, seed-nonvanishing, or endpoint-height contracts, and therefore is not a proof of Schanuel's conjecture.
