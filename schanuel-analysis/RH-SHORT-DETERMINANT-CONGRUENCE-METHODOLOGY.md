# RH short proof: determinant, one-lift, and congruence methodology

## 0. Scope and status

This audit covers every Lean file under the following three roots of the short GRH corpus:

- `src/New/Determinant`: 33 files, 21,707 physical lines;
- `src/New/OneLift`: 24 files, 17,323 physical lines;
- `src/New/Congruences`: 53 files, 34,811 physical lines.

The total audited surface is 110 files and 73,841 physical lines.  The authoritative source is
`E:/schanuel/sources/grh-lean-short/grh-lean-main/grh`.  Section 9 is a complete path manifest and
`computations/check_rh_short_determinant_congruence_methodology.py` checks it against the tree.

The result of this audit is not a proof of Schanuel's conjecture.  It identifies a precise,
transferable determinant amplifier and also identifies the suppliers that are special to the GRH
argument and presently missing on the Schanuel side.

## 1. What “multilevel theta raises multiplicity” means here

It does **not** mean that an automorphic representation appears with successively larger
representation-theoretic multiplicity.  Four notions must remain separate:

1. zero multiplicity of an analytic function;
2. vanishing/divisibility order of an auxiliary section or jet;
3. multiplicity of an automorphic representation;
4. first occurrence and nonvanishing of a theta lift.

The mechanism in these directories is a fifth, derived notion: **effective determinant
multiplicity**.  There are `m` injective lifts.  Each lift contributes one copy of a favorable
logarithmic term to a Gram-determinant ratio.  Exact factorization lets those contributions add,
while exchange identities and congruence bounds keep the transition and denominator losses below
the accumulated gain.  Thus “raising multiplicity” means repeating a certified gain in `m`
determinant factors, not manufacturing `m` copies of one representation.

The exact gain is visible in `heightLe_liftDeterminant_ratio`:

```text
height(Z_j(1) / Z_j(theta^j))
  <= d * k * (logB * denominatorBudget - directionAmount).
```

After multiplication over `1 <= j <= m`, the favorable term is

```text
mainAmount = m * k * directionAmount.
```

The chain therefore acts as an amplifier only if `directionAmount` is already supplied and the
denominator budget is strictly smaller than the accumulated gain.  A theta ladder cannot create a
nonzero seed, a positive direction term, or arithmetic integrality from nothing.

## 2. Exact determinant and Rallis chain

### 2.1 One lift: nonvanishing and Gram operator

`Norms/VectorKernel` packages the vector-valued theta kernel and identifies normalized descent as
pairing against it.  `Norms/AdjointThetaLift` then establishes the following chain.

1. `inner_singleLift` identifies the pairing with the normalized descent; consequently
   `normalizedDescent_eq_zero_iff` identifies the orthogonal complement of all lifts.
2. `singleLift_injective` applies the sharp-data Rallis formula in the range
   `2 * rank(W_j) < rank(V_j)`.  The block datum is sharp, so vanishing of the lift forces the source
   form to vanish.
3. `exists_hasSum_rallisTerm_inner_singleLift` expresses the Gram pairing as an explicit coset sum,
   uniformly in the tame twist.
4. `exists_hasSum_inner_singleLift` separates the twist dependence into the nonzero scalar
   `twistFactor` and a Rallis series.
5. `exists_adjoint_singleLift_comp_eq` upgrades the pairing formula to the operator identity

   ```text
   L_j(theta)^* L_j(theta)
     = c_j * twistFactor(theta) * RallisOperator_j(theta),   c_j != 0.
   ```

This is the first nonvanishing supplier.  It is not a formal consequence of having a theta
correspondence: it uses the rank inequality, sharp local data, convergence, and the Rallis inner
product formula.

### 2.2 Exchange: commuting squares outside the direct Rallis range

The twelve `Exchange` files prove substantially more than a decorative seesaw identity.

- `NegativeIndices` kills Fourier coefficients not represented by the negative subspace.
- `MatchingPartners` turns matched row/column functions into equal local sections.
- `EquivariantDifference` realizes the difference of the two theta integrals as an equivariant
  lift on a stable space.
- `StableSpacesStandardData` forces that difference to vanish on standard matched data.
- `ConeImage`, `LargeTriple`, `RealVectors`, `RemovingPlanes`, and `VanishingDescends` establish the
  identity first in a large stable configuration and then descend through hyperbolic planes.
- `TheoremForPartners.exchange_identity` gives the resulting row/column exchange with a nonzero
  normalization measured by products of Hecke values.
- `ExplicitMatching` supplies the determinant-polynomial data actually used by the proof.
- `OneSquare.one_square_identity_of_isEdgeFamily` converts the exchange theorem into a commutative
  square comparing “up then down” with “down then up”.

The important proof pattern is **prove in a stable range, descend vanishing, and recover a nonzero
bottom value**.  `TheoremForPartners.exists_equalRankThetaRatio_ne_zero` makes the last point
explicit: if all equal-rank ratios vanished, repeated descent would make the theta integral on the
zero space vanish, contradicting its nonzero volume.  This is a robust nonvanishing paradigm, but
it needs a terminal object whose value is independently known to be nonzero.

### 2.3 Triangle and chain injectivity

`Chain/SquareLaw` is the finite local square law.  `TriangleLifts` constructs the triangular array
of lifts and descents.  `TriangleNorms` abstracts four required properties: commuting squares,
adjointness, return to the base, and injectivity of the first edge.  `ChainNorms.exists_isTriangle`
discharges them from exchange plus Rallis.

The weighted composite is then injective.  In particular,
`lowerChainAtLevel_injective` follows by comparing its norm with that of the weighted triangular
chain.  This is the second nonvanishing supplier: every stage is protected by a commutative-square
certificate and a base nonvanishing certificate.

### 2.4 Exact chain determinant factorization

Let `Theta_theta` be the composite restricted to target forms,
`Z(theta) = det(Theta_theta^* Theta_theta)`, and
`Z_j(theta^j) = det(L_j(theta^j)^* L_j(theta^j))`.  `NormOfChain` proves positivity and the exact
factorization

```text
Z(theta) / Z(1)
  = [ N(Q)^(e/2) * product_{1 <= i < j <= m} quotientRatio(i,j,theta) ]^d
    * product_{j=1}^m Z_j(theta^j) / Z_j(1),
```

for one integer `e` independent of `theta`.  The proof first obtains

```text
Theta_theta^* Theta_theta
  = c(theta) * twistFactor(theta)^m * product_j RallisOperator_j(theta),
```

then takes determinants.  The Rallis determinants and powers of `twistFactor` cancel against the
corresponding one-lift formulas.  This cancellation is why the chain is usable: an iterated lift
without an exact determinant identity would accumulate uncontrolled intermediate norms.

The transition scalar has height at most `m^2 * t * x1`, and the numerical hierarchy proves
`m^2 * t * x1 <= b`.  This is a quadratic-in-chain-length exchange cost, not a free operation.

## 3. One-lift denominator and height chain

### 3.1 Comparison operator

`TestedForms` defines test forms, false lifts, and `DenominatorLe`.  The comparison-operator files
construct

```text
U_theta = chosenGroupOrder * hookNumberMinus^2 * glue_theta * glue_theta^*.
```

Their roles are sharply separated:

- `OneExchange`, `ExchangeData`, and `ThreeExchanges` build the three exchanges;
- `GluedLattices` and `GluedForms` preserve the integral structures and record denominators;
- `DeterminantProducts`, `LineCoordinates`, `FirstFactors`, and `ThetaKernelEstimates` bound degree,
  coordinate denominators, sparse theta sums, and Archimedean decay;
- `ProductsSpan` supplies spanning;
- `GluingMaps` identifies the glued maps and their twist factors.

`isComparisonOperator_comparisonOp` certifies four properties simultaneously:

1. the Hecke-value ratio is nonzero;
2. the twisted pairing through `U_theta` equals that ratio times one fixed positive definite form;
3. `U_theta` maps actual lifts to the orthogonal complement of false lifts;
4. it preserves integrality away from the twist modulus and has a uniform Archimedean norm bound.

The false-lift files prove the orthogonality condition by descending to the bottom of the theta
tower.  This is essential: a denominator-clearing operator for the full ambient form space would
not yield a bound on the projection to the true lift space.

### 3.2 Determinant compression

For `pr_theta` the projection to the lift range, `liftCompression` is the compression of
`U_theta`.  If `ClearsProjection` holds with exponent `beta`, then

```text
|det(pr_theta U_theta)|_ell
  <= exp(dim(goodForms) * r * beta).
```

At the trivial twist every complex conjugate satisfies

```text
|sigma det(pr_1 U_1)|
  <= exp(dim(goodForms) * 3 f m b log^2 b).
```

The exact Gram identity cancels the common positive operator and gives

```text
Z_j(1) / Z_j(theta^j)
 = det(pr_theta U_theta) / det(pr_1 U_1)
   * (heckeValueProd(theta^j) / heckeValueProd(1))^(-d).
```

Thus the one-lift cost has three components:

```text
Archimedean comparison cost: 3 f m b log^2 b
projection denominator cost: r * denominatorBudget
Hecke-value cost: 10 m x1 + k(6 denominatorBudget - directionAmount).
```

The scale inequalities absorb the first two and yield the clean theorem

```text
height(Z_j(1) / Z_j(theta^j))
  <= targetDim * k * (logB * denominatorBudget - directionAmount).
```

The negative `directionAmount` is the useful term.  It comes from explicit lower bounds for
pairings with test forms, whose local divisibility is the prime-sum contribution to theta jets.
It is not supplied by Rallis or by the congruence argument.

### 3.3 Hecke values and uniformity

The Hecke-value files identify squared norms of rank-one theta lifts with partial Hecke L-values,
prove algebraicity/integrality after a uniform group-ring multiplier, and bound all conjugates.
`TwistedValueHeights` splits `heckeValueProd` into exactly `k/2` main-pair factors and `5m`
ramified-pair factors.  A main pair costs

```text
6 * denominatorBudget - directionAmount,
```

whereas a ramified pair costs `x1`.  This explains the coefficient
`10m*x1 + k(6*denominatorBudget-directionAmount)` after squaring.

Uniformity is not merely “for each level choose a twist”.  A **single** `m`-fold twist is chosen
whose first `m` powers are nontrivial at every auxiliary place and satisfy all Selmer and L-value
bounds.  Without this simultaneous choice the determinant product would not define one global
height family.

## 4. Congruence and Selmer chain

### 4.1 From labels to main summands

The five `GaloisRepresentations` files pass from good type polynomials and Hecke eigensystems to
conjugate-self-dual Galois representations with controlled level and Hodge--Tate jumps.  The exact
output needed later is `IsMainSummandLike`/`IsMainSummand`, not a general automorphy theorem.
`RowsFromEigensystems` ensures that the finite collection of eigensystems spanning the lift spaces
has such main summands independently of the eventual twist.

This is a major uniformity premise.  It cannot be replaced by pointwise existence of unrelated
representations.

### 4.2 First-order Ribet method and denominator operator

The fifteen `FirstOrder` files implement the following chain.

1. `RibetMethod`, `FittingBlock`, `RibetMatrices`, and `RibetLemma` convert trace congruences into a
   common Ribet element, using Fitting ideals and tied rows.
2. `EvenClasses`, `KummerMaps`, `TateTwistCocycles`, and `TrianglePrimes` choose auxiliary
   Taylor--Wiles primes that detect the even cocycles.  The odd class contribution is bounded;
   no Vandiver assumption is inserted.
3. `OnePrime`, `TiedTraces`, `AuxiliaryPrimeTie`, and `TraceRelations` turn local norm deformations
   into integral Hecke operators and account for local crystalline defects.
4. `HeckeStrings` separates weak lifts from false lifts by chains of Hecke roots.
5. `RibetElement` packages the representation-theoretic loss.
6. `DenominatorBound` constructs one operator on the actual lift space, preserving all Hecke
   eigenspaces, with bounded eigenvalue valuations and integral action on projections of test
   forms.

The local formula is explicit:

```text
liftValuationBound = sel + 2*rankDiff*ram
                     + sourceRank*localDefectBound + denominatorError.
```

Here

```text
localDefectBound = 4*f*defectBound,
defectBound(ell) = 10^6*(m/k)*(natB*v_ell(M) + crystallineLoss),
twistError(ell) = (4f+3)*r*v_ell(chosenGroupOrder) + 2^(-ell),
clearingBound(ell) = localDefectBound
                   + (1+2t)*twistError
                   + denominatorError + v_ell(chosenGroupOrder).
```

`exists_operator_det_clearingBound` produces an operator `Lambda` on `Z` satisfying

```text
exp(-dim(Z)*sourceRank*clearingBound(ell)*log ell)
  <= |det Lambda|_ell,
```

and clearing the projection of every integral form orthogonal to false lifts.  This proves
`denominatorLe_clearingBound`.  Notice the exact strength: it controls a projection denominator;
it does not assert that every lift or every period is an ell-adic unit.

### 4.3 Local crystalline loss

`LocalLoss` reduces noncrystalline cocycles modulo powers of `ell` to Tate-dual crystalline
lattices.  The `Lifting` files then control the crystalline defect through Kisin lattices:
prescribed exponent lattices, Hodge expansions, cup-product annihilators, jump windows, tame
charts, long gaps, safe walks, and cut bounds with sparse thick letters.  Their output is the
explicit `defectBound`; these modules do not themselves produce the favorable determinant gain.

### 4.4 One twist for all powers and all systems

The sixteen `Selmer` files give a simultaneous twisting theorem:

- tied auxiliary primes shorten Selmer groups by descent;
- one polynomial system represents all twists;
- Stickelberger systems encode integral L-value measures;
- roots of unity are selected so polynomial evaluation loses only a controlled valuation;
- class-field theory turns that point into one anticyclotomic character.

`exists_mFoldTwist_hasDivisibleSelmerLengthLe` gives one `m`-fold twist such that, for every
`1 <= j <= m`, all selected main summands have divisible Selmer length at most `twistError`, the
modulus has controlled ramification, and all ramified L-value ratios have valuation at most the
same error.

`FitTwistsExist` combines this with the denominator theorem.  Summed over all primes,

```text
sum_ell [clearingBound(ell) + class-number valuation] * log ell
  <= denominatorBudget,
```

and the ramified ratio cost is at most `x1`.  The final `exists_isRegularFamily` is precisely the
uniform input used by every one-lift bound.

## 5. Auxiliary completion and the final lower bound

The eleven `AuxiliaryForms` files build two grids of periods.  The first path has directly
controlled deep-level Poincare periods.  Local exchange turns move from one monotone path to the
next; off-diagonal and diagonal turns are treated separately.  On the last path, branching
pairings read values against delta forms.  The turn induction transports integrality and norm
bounds back to the original chain.

`exists_span_short_lifts_eq_top` says that the source is spanned by forms whose scaled twisted
chains are integral away from the twist modulus and whose untwisted conjugates are small.  After
projection this gives `exists_span_isAuxiliaryForm_eq_top` on target forms.  These forms complete a
family of at least `(1-4/b^2)d` vectors to a basis.  There are at most `4d/b^2` completion vectors,
so their individual cost `2*x1^2*b^2+b` has total at most `d*b`.

Combining auxiliary completion, the chain determinant height, and the twisted-lattice product
formula gives Theorem C, `integral_forms_long`:

```text
targetDim * (mainAmount - 3*f*a*logB^4) <= covolume + 2*index.
```

This is the actual output of the multilevel amplifier.  It is a covolume/index lower bound, not a
standalone zero-multiplicity theorem.

## 6. Abstract transferable tool: certified determinant ladder

The reusable mathematical object extracted from the proof is the following contract.

### Inputs

For a chain length `m`, a target dimension `d`, and parameters `tau`:

1. finite-dimensional Hermitian spaces and injective maps `L_j(tau)`;
2. a composite `Theta_tau` linked to the `L_j` by certified commuting squares;
3. positive Gram determinants `Z(tau)` and `Z_j(tau)`;
4. an exact factorization

   ```text
   Z(tau)/Z(1) = S(tau)^d * product_j Z_j(tau^j)/Z_j(1);
   ```

5. a family `tau_ell` simultaneous for every level and prime;
6. height bounds `h(S(tau_ell)^(-1)) <= C_exchange` and

   ```text
   h(Z_j(1)/Z_j(tau_ell^j)) <= d*(E/m - G);
   ```

7. a spanning family of auxiliary vectors with integral twisted images and bounded conjugates;
8. an active final consumer, such as a twisted-lattice product formula.

### Output

Heights add under the exact factorization:

```text
h(Z(1)/Z(tau_ell)) <= C_exchange + d*(E - m*G).
```

After completing a near-basis, the product formula gives a lower bound of the form

```text
covolume + 2*index >= d*(m*G - E - completionCost - exchangeCost/d).
```

### Why this is a new useful abstraction

The contract separates four independently replaceable suppliers:

- **nonvanishing supplier**: Rallis plus bottom-of-tower descent in GRH;
- **factorization supplier**: exchange squares and determinant cancellation;
- **integrality supplier**: Galois/Selmer/Ribet denominator clearing;
- **gain supplier**: theta-jet divisibility and the prime sum.

For Schanuel, one can search for substitutes one supplier at a time.  Calling an arbitrary
iteration a “theta lift” is insufficient unless it fills all four interfaces and reaches an
active height/covolume consumer.

## 7. Candidate Schanuel migrations

### T1. Jet-to-determinant amplification

Replace automorphic forms by a finite-dimensional space of exponential-polynomial jets attached
to a hypothetical algebraic dependence among `z_i` and `exp(z_i)`.  A level map should add a block
of derivatives or evaluations while preserving a fixed relation lattice.  If its Gram determinant
admits an exact product factorization, an order gain at each level could become `m*G` exactly as in
the theta ladder.

**Strict missing theorem:** no construction currently gives injective level maps with an exact
twist-uniform determinant factorization for the actual Schanuel relation lattice.

### T2. Fitting-ideal control of projection denominators

The first-order Ribet mechanism is algebraic enough to suggest a nonautomorphic analogue.  Model
relations among jets over an integral coefficient ring, use a deformation parameter for translated
evaluation points, and control the denominator of projection onto the “true relation” submodule by
a Fitting ideal/common minor rather than by choosing a basis.

**Strict missing theorem:** there is no Schanuel analogue of attached Galois representations whose
Selmer length bounds that Fitting ideal.  A replacement must be proved directly for exponential
jet modules; merely renaming the relation module “Selmer” provides no bound.

### T3. Stable-range proof followed by descent

The exchange proof suggests enlarging an exponential system by hyperbolic/dual variables until a
Fourier or Gaussian transform gives a transparent nonvanishing identity, then descending through
commuting squares to the original variables.

**Strict missing theorem:** the descent must preserve the actual evaluation labels and end at a
known nonzero scalar.  Existing Common--Roy exterior determinants do not yet supply these
commuting squares or the bottom nonvanishing certificate.

### T4. One parameter working at all levels

The `m`-fold twist construction warns against choosing a different generic specialization at each
derivative order.  A Schanuel amplifier needs one algebraic/adelic parameter whose first `m`
translates simultaneously avoid all bad minors and keep the total denominator height bounded.

**Strict missing theorem:** neither Hilbert irreducibility nor generic Zariski openness alone gives
the required all-prime height sum.  A quantitative simultaneous avoidance theorem is required.

### T5. Grid-path transport of periods

The auxiliary-form grid shows how to move a period/evaluation functional between two convenient
charts by elementary turns, recording a scalar ratio at each turn.  A Schanuel version could move
between a chart with good arithmetic integrality and a chart where the actual exponential
evaluation determinant is visible.

**Strict missing theorem:** each turn ratio must be algebraic, nonzero, and have summable height;
no such turn system is presently constructed for the actual exponential graph.

## 8. Gate ledger for Schanuel

| Gate | GRH supplier in these files | Schanuel status |
|---|---|---|
| Nonzero seed | sharp-data Rallis; zero-space volume | OPEN |
| Injective multilevel maps | exchange triangle plus first-edge Rallis | OPEN |
| Exact determinant product | `exists_chainDeterminant_*` | OPEN |
| Per-level favorable gain | theta-jet prime sum, `directionAmount` | OPEN |
| Projection denominators | Ribet/Fitting + Selmer + local crystalline loss | OPEN |
| One parameter for all levels | anticyclotomic `m`-fold twist | OPEN |
| Auxiliary completion | grid paths, turns, branching pairing | PARTIAL ANALOGUES ONLY |
| Active endpoint consumer | twisted-lattice covolume/index formula | Common--Roy endpoint exists, interface OPEN |

Consequently, multilevel theta is a credible **architecture** for Schanuel but not yet an available
operator on a Schanuel counterexample.  The nearest rigorous research target is not “apply theta
lifting”; it is to construct a certified determinant ladder on the actual exponential relation
space and prove the nonzero seed plus exact product identity.

## 9. Complete file coverage manifest

Every path below was included in the structural and theorem-chain audit.

### Determinant (33)

- `src/New/Determinant/AuxiliaryForms/DeepLevelPoincarePeriod.lean`
- `src/New/Determinant/AuxiliaryForms/DeepLevelVanishing.lean`
- `src/New/Determinant/AuxiliaryForms/DiagonalTurns.lean`
- `src/New/Determinant/AuxiliaryForms/FirstPath.lean`
- `src/New/Determinant/AuxiliaryForms/GridFirstColumns.lean`
- `src/New/Determinant/AuxiliaryForms/GridPaths.lean`
- `src/New/Determinant/AuxiliaryForms/LastPath.lean`
- `src/New/Determinant/AuxiliaryForms/PathData.lean`
- `src/New/Determinant/AuxiliaryForms/RegularParameters.lean`
- `src/New/Determinant/AuxiliaryForms/SpanningForms.lean`
- `src/New/Determinant/AuxiliaryForms/Turns.lean`
- `src/New/Determinant/Chain/ChainNorms.lean`
- `src/New/Determinant/Chain/Moduli.lean`
- `src/New/Determinant/Chain/NormOfChain.lean`
- `src/New/Determinant/Chain/SquareLaw.lean`
- `src/New/Determinant/Chain/TriangleLifts.lean`
- `src/New/Determinant/Chain/TriangleNorms.lean`
- `src/New/Determinant/Exchange/ConeImage.lean`
- `src/New/Determinant/Exchange/EquivariantDifference.lean`
- `src/New/Determinant/Exchange/ExplicitMatching.lean`
- `src/New/Determinant/Exchange/LargeTriple.lean`
- `src/New/Determinant/Exchange/MatchingPartners.lean`
- `src/New/Determinant/Exchange/NegativeIndices.lean`
- `src/New/Determinant/Exchange/OneSquare.lean`
- `src/New/Determinant/Exchange/RealVectors.lean`
- `src/New/Determinant/Exchange/RemovingPlanes.lean`
- `src/New/Determinant/Exchange/StableSpacesStandardData.lean`
- `src/New/Determinant/Exchange/TheoremForPartners.lean`
- `src/New/Determinant/Exchange/VanishingDescends.lean`
- `src/New/Determinant/Norms/AdjointThetaLift.lean`
- `src/New/Determinant/Norms/VectorKernel.lean`
- `src/New/Determinant/Twist/FitTwists.lean`
- `src/New/Determinant/Twist/LongForms.lean`

### OneLift (24)

- `src/New/OneLift/LiftVolumeHeight.lean`
- `src/New/OneLift/TestedForms.lean`
- `src/New/OneLift/ComparisonOperator/DeterminantProducts.lean`
- `src/New/OneLift/ComparisonOperator/ExchangeData.lean`
- `src/New/OneLift/ComparisonOperator/FirstFactors.lean`
- `src/New/OneLift/ComparisonOperator/GluedForms.lean`
- `src/New/OneLift/ComparisonOperator/GluedLattices.lean`
- `src/New/OneLift/ComparisonOperator/GluingMaps.lean`
- `src/New/OneLift/ComparisonOperator/LineCoordinates.lean`
- `src/New/OneLift/ComparisonOperator/OneExchange.lean`
- `src/New/OneLift/ComparisonOperator/ProductsSpan.lean`
- `src/New/OneLift/ComparisonOperator/ThetaKernelEstimates.lean`
- `src/New/OneLift/ComparisonOperator/ThreeExchanges.lean`
- `src/New/OneLift/FalseLifts/BottomOfTower.lean`
- `src/New/OneLift/FalseLifts/HyperbolicPlaneStep.lean`
- `src/New/OneLift/FalseLifts/PeriodsOfFalseLifts.lean`
- `src/New/OneLift/HeckeValues/AlgebraicPartIntegrality.lean`
- `src/New/OneLift/HeckeValues/AlgebraicPartSize.lean`
- `src/New/OneLift/HeckeValues/CentralAction.lean`
- `src/New/OneLift/HeckeValues/CharacterLift.lean`
- `src/New/OneLift/HeckeValues/CharacterLiftNorm.lean`
- `src/New/OneLift/HeckeValues/PeriodAtOne.lean`
- `src/New/OneLift/HeckeValues/TwistedRatio.lean`
- `src/New/OneLift/HeckeValues/TwistedValueHeights.lean`

### Congruences (53)

- `src/New/Congruences/FitTwistsExist.lean`
- `src/New/Congruences/FirstOrder/AuxiliaryPrimeTie.lean`
- `src/New/Congruences/FirstOrder/DenominatorBound.lean`
- `src/New/Congruences/FirstOrder/EvenClasses.lean`
- `src/New/Congruences/FirstOrder/FittingBlock.lean`
- `src/New/Congruences/FirstOrder/HeckeStrings.lean`
- `src/New/Congruences/FirstOrder/KummerMaps.lean`
- `src/New/Congruences/FirstOrder/OnePrime.lean`
- `src/New/Congruences/FirstOrder/RibetElement.lean`
- `src/New/Congruences/FirstOrder/RibetLemma.lean`
- `src/New/Congruences/FirstOrder/RibetMatrices.lean`
- `src/New/Congruences/FirstOrder/RibetMethod.lean`
- `src/New/Congruences/FirstOrder/TateTwistCocycles.lean`
- `src/New/Congruences/FirstOrder/TiedTraces.lean`
- `src/New/Congruences/FirstOrder/TraceRelations.lean`
- `src/New/Congruences/FirstOrder/TrianglePrimes.lean`
- `src/New/Congruences/GaloisRepresentations/AttachedRepresentations.lean`
- `src/New/Congruences/GaloisRepresentations/BaseLevelOfLabel.lean`
- `src/New/Congruences/GaloisRepresentations/RowsAndColumnsFromLabels.lean`
- `src/New/Congruences/GaloisRepresentations/RowsFromEigensystems.lean`
- `src/New/Congruences/GaloisRepresentations/SelmerHypotheses.lean`
- `src/New/Congruences/Lifting/CupOrthogonalityBounds.lean`
- `src/New/Congruences/Lifting/CupProductBound.lean`
- `src/New/Congruences/Lifting/CutExponentBounds.lean`
- `src/New/Congruences/Lifting/DeepPoints.lean`
- `src/New/Congruences/Lifting/ExponentLattices.lean`
- `src/New/Congruences/Lifting/FewLowJumps.lean`
- `src/New/Congruences/Lifting/HodgeExpansion.lean`
- `src/New/Congruences/Lifting/LongGap.lean`
- `src/New/Congruences/Lifting/SafeMoves.lean`
- `src/New/Congruences/Lifting/SidePoints.lean`
- `src/New/Congruences/Lifting/TameCharts.lean`
- `src/New/Congruences/LocalLoss/Basic.lean`
- `src/New/Congruences/LocalLoss/CrystallineCocycles.lean`
- `src/New/Congruences/LocalLoss/CrystallineDefect.lean`
- `src/New/Congruences/LocalLoss/LocalLattices.lean`
- `src/New/Congruences/LocalLoss/TateDualBound.lean`
- `src/New/Congruences/Selmer/AuxiliaryPrimes.lean`
- `src/New/Congruences/Selmer/ClassSums.lean`
- `src/New/Congruences/Selmer/Count.lean`
- `src/New/Congruences/Selmer/Descent.lean`
- `src/New/Congruences/Selmer/GeneralTheorem.lean`
- `src/New/Congruences/Selmer/Line.lean`
- `src/New/Congruences/Selmer/LValueSystems.lean`
- `src/New/Congruences/Selmer/MainSummands.lean`
- `src/New/Congruences/Selmer/Mirror.lean`
- `src/New/Congruences/Selmer/OneSystem.lean`
- `src/New/Congruences/Selmer/RootsOfUnity.lean`
- `src/New/Congruences/Selmer/SelmerData.lean`
- `src/New/Congruences/Selmer/StickelbergerLine.lean`
- `src/New/Congruences/Selmer/StickelbergerSystems.lean`
- `src/New/Congruences/Selmer/TwistingTheorem.lean`
- `src/New/Congruences/Selmer/Untied.lean`

## 10. Audit conclusion

The strongest transferable result is a modular theorem schema: an injective, exactly factorized
determinant ladder turns a per-level jet/divisibility gain into a linear-in-`m` covolume gain, while
comparison operators and a simultaneous arithmetic specialization bound the total denominator.

For Schanuel, the architecture is useful but the proof-critical suppliers remain open.  In
particular, no reviewed file constructs a theta lift of an arbitrary exponential algebraic
relation, and no theorem here implies that iterating theta lifts alone raises the vanishing order
of such a relation.  The next legitimate proof step is to build the Schanuel-side determinant
ladder with actual endpoint labels, then prove its seed nonvanishing, exact factorization, and
gain-cost inequality.
