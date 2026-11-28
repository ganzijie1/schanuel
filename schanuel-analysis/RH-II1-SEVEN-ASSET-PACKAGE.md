# RH II1 iterated-theta forced divisibility: seven-asset package

Date: 2026-11-26

## 1. Status and ownership boundary

The active source route is reconciled at S3:

```text
adm2 -> val2AllAtRF -> divClausesR_of -> wordFacts -> linkDIVt.
```

This package owns the forced-divisibility compiler from a theta-supplied generator
valuation to a shifted global lattice, dual containment and final word facts.  It
does not recount the construction of `adm2`, theta/base-change functoriality,
self-twist alternatives or tower descent; those belong to the horizontal
theta/base-change package.  Deep supplier, compiled and outer-tower normalization
closure remain open.

## 2. Asset 1: active causal graph

```text
theta-specific input `adm2` on period generators
  + `ColBrF.Tied`: algebraic `Pt` = embedded period column
  + `CutUp`: finite integral generator expansion
  -> `perToVal2F` by span induction
  -> `val2AllAtRF`: every phi in Nu has Pt=0 or valuation >= sg(w)

floor-valued divisor + finite support
  -> global fractional `shiftIdeal`
  -> unique lattice `shiftLat Nu sg`
  -> local pairing valuations are nonnegative
  -> global containment in `dualLat RR`

dual containment + archimedean height + slope/shift identities
  -> four `DivClausesR`
  -> coordinate/metric/pairing ties
  -> `WordFacts`
  -> one common family threshold
  -> `linkDIVt`
```

The generator step is load-bearing: `adm2` is not already a statement about every
lattice vector.  `CutUp`, the `Pt` tie and `Submodule.span_induction` compile it to
the full coordinate lattice.

## 3. Asset 2: object and normalization graph

```text
analytic period `perCol`
 -> algebraic coordinate `Pt(phi,F)` in LL
 -> coordinate lattice `Nu`
 -> `shiftZ sg w = floor(sg w)`
 -> `shiftIdeal = product_w p_w^(-shiftZ w)`
 -> `shiftLat Nu sg`
 -> pairing `col.B`
 -> `dualLat RR`
 -> abstract pairing `Bk` and word lattice `cc`
```

The arrows require explicit ties: `ColBrF.Tied.dcPt`, `nu_into`, `shiftEx`, the
pairing matrix identity, the local specification of `RR`, and finally `eNu/eRR`,
`HLatTie` and `hBk`.  Local scalars chosen independently at each prime are not the
global shifted lattice.  A numerical norm bound is not dual containment.

The parallel metric path transports coordinate frames and operator norms through
the same ties before producing `htMap(Bk)`.  Thus finite valuation, metric height
and slope all refer to the same lattice and pairing, not merely isomorphic objects
with matching ranks.

## 4. Asset 3: floor, slope and numerical budget

There are four noninterchangeable budget providers.

| Provider | Charge |
|---|---|
| valuation | `adm2`, then `val2AllAtRF` on all of `Nu` |
| exact local-global | `shiftZ=floor(sg)`, `shiftEx`, dual containment, `shiftMu` |
| archimedean norm | terminal `nP`, internal `nKcb`, `HtNums.le_hu`, exact-mean `cu` |
| numerical absorption | `Q`, `C0`, `ce`, `Cabs`, common eventual maximum |

`shiftMu` charges the integral divisor actually used:

```text
local index(w) = -rank * shiftZ(w)
lcv change     = -2*rank*sum_w lw(w)*shiftZ(w)
muDef change   =  2*sum_w lw(w)*shiftZ(w).
```

The rounding defect stays outside the lattice object; dual containment uses the
explicit floor/ceil comparison.  The principal numerical ledger contains

```text
3*de*(mu0 + hh + 28*la) + 28*la <= 1 + C0*(m*lam0),
3*de*Q <= 1,
boundBR + hh + 28*la <= Q,
la <= lam0,
28 <= C0.
```

The two appearances of `28` are distinct: one lies inside the passage term scaled
by `3*de`, the other is the terminal additive charge.  Final bridge enlargements
`50*C0+10`, `60*ce` and `Cabs` are recorded separately.  `linkDIVt` takes a maximum
of finitely many eventual thresholds; it supplies no small-parameter theorem.

## 5. Asset 4: reusable interfaces

```text
GeneratorValuationCompiler
  generatorTie; integralExpansion; generatorValuation; spanValuation

FiniteDivisorShift
  finiteSupport; integerShift; fractionalIdeal; uniqueGlobalLattice
  localIndex; exactSlopeChange

ValuationToDualContainment
  pairingIdentity; localTargetDescription; allPrimeNonnegativity
  globalIntegralPairing

ExactMeanMajorant
  pointwisePositiveMajorant; averageLogBound; prescribedMeanEquality

CoordinateFactsToWordFacts
  latticeTies; metricTies; pairingTie; containment; height; slope

ProviderTypedDivisibilityBudget
  valuation; exactLocalGlobal; archNorm; numericAbsorption; uniqueChargeSite
```

The portable core begins after a zero-or-high generator valuation has been
supplied.  It is a Dedekind-lattice compiler, not a generic theta theorem.

## 6. Asset 5: failure certificates

Reject a purported II1 transfer if it:

1. cites `adm2` on generators as a theorem for every vector of `Nu`;
2. drops `CutUp`, the `Pt` tie or span induction;
3. replaces `floor(sg)` by the real function `sg` in the lattice divisor;
4. omits finite support of `shiftZ`;
5. infers global integrality from local valuations without the pairing identity,
   local `RR` description and height-one factorization;
6. replaces dual containment by an archimedean norm estimate;
7. charges valuation gain again in the slope or height provider;
8. treats `annColength` as active merely from its name;
9. treats `DivisionInputsWithoutNorm.ofRows` or `DivisionPackageFace.ofOpen` as
   substantive proofs rather than constructors;
10. credits the unused `third_descent_inequality` branch to the active height route;
11. drops the `Bk=0` branch and takes `log 0`;
12. promotes wordwise/family uniformity to normalization along an outer
    `O(sqrt(x))` theta tower;
13. reports source S3 as compiled S4 or complete geometric realization.

The zero-pairing branch is genuine: containment remains meaningful at zero, while
the height estimate is conditional on `Bk != 0`; the positive-majorant constructor
handles zero separately.

## 7. Asset 6: applicability and tower boundary

The generic compiler needs a number field with Dedekind ring of integers, finite
shift support, positive-rank full lattices, integral generator expansions, exact
pairing/local-target data and tied metric frames.  The active mean normalization is
totally-complex and asymptotic.

Theta/CM-specific inputs include normalized theta lines, selected level/type
primes, integral jet moments, self-dual lattices, Weyl simplicity and eta/Weber
normalizations.  They are registered here only as the source of `adm2`, not proved
or counted again.  Likewise `wordFacts` plus a finite maximum does not prove that
losses are amortized over the full iterated-lift tower.  The outer chain must supply
a common normalization, explicit length and no-repeat charge certificate.

## 8. Asset 7: low-memory audit

`computations/rh_ii1_seven_asset_audit.py` reads a fixed source set and checks the
generator/span step, shifted lattice definitions, exact slope/dual bridges, four
clauses and final word/family consumers.  It also verifies the registry and global
gap retain compiled/deep-supplier/tower boundaries.

The checker does not invoke Lean, rebuild imports or audit the construction of
`adm2`.  Passing certifies the active forced-divisibility source mechanism only.
