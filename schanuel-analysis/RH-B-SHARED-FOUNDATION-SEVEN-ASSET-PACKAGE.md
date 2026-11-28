# RH B standard background and shared foundations: seven-asset package

Date: 2026-11-26

## 1. Status and evidence boundary

This package does not inventory every imported library.  It records representative
shared contracts only when a declaration or normalization is visible at an active
supplier/consumer site in more than one audited trunk.  A wide import proves
reachability, not use.  The representative source ledger is reconciled; the full
load-bearing-leaf census, version-locked compiled graph and axiom ledger remain open.

Five evidence layers are never collapsed:

```text
MATHLIB         external definition/theorem ownership
PROJECT         declaration owned by this repository
SOURCE          body or literal call site inspected
COMPILED        `.olean` proof-term edge recovered
AXIOM           exact assumptions printed from the compiled environment
```

## 2. Asset 1: active reuse graph

```text
Dedekind prime / `HeightOneSpectrum` / completion
  -> III3 local-global object key
  -> II4 local density, mass and adelic products

DVR maximal ideal / residue field / adic completeness
  -> III1 deformation coefficient category
  -> valuation and integral-structure suppliers

finite rank / module length
  -> III1 relation and cotangent budgets
  -> II2 determinant/slope and II4 rank/frame charges

Haar measure / product measure / self-dual measure
  -> II4 qualitative Fubini and local-density normalization
  -> trace/Poisson and local-counting suppliers

matrix trace / characteristic polynomial
  -> III3 Frobenius power-trace transport
  -> II4 Hilbert--Schmidt/Gram energy
```

These arrows are role reuse, not automatic object identity.  The checker fixes
literal source witnesses for each family.  It deliberately does not count an import
line without a downstream occurrence as an active dependency.

## 3. Asset 2: normalization and object-key graph

```text
number field E
 -> ring of integers `\uD835\uDCDE E`
 -> `w : HeightOneSpectrum (\uD835\uDCDE E)`
 -> `w.adicCompletion E`
 -> valuation subring A + `IsPlaceOver A w`
 -> normalized local representation `algNorm sigma`

coefficient DVR O
 -> `maximalIdeal O`
 -> `ResidueField O`
 -> adic completeness and finite residue hypotheses

additive group V
 -> selected Haar measure mu
 -> self-dual scaling relative to one additive character
 -> finite product measure
 -> global product-one comparison
```

The key discipline is *path equality*: two consumers sharing `HeightOneSpectrum`
still need the same field, prime and completion; two consumers sharing Haar theory
still need the same character, scaling and product order.  III3's `algNorm sigma`
cannot be replaced by raw `sigma`, and II4's product-one equality cannot be replaced
by uniqueness of Haar measure up to an unspecified scalar.

## 4. Asset 3: constants and hypothesis-use ledger

Shared foundations introduce three kinds of quantities:

| Quantity | Legitimate role | Forbidden inference |
|---|---|---|
| `Module.finrank` | dimension/rank object carried into a named consumer | same numeral means same vector space |
| `Module.length` | finite torsion/cotangent budget over a fixed DVR | changing coefficient ring preserves length |
| `Ideal.absNorm` | local prime size and Euler/local-volume factor | norm conventions or ideals may be exchanged silently |
| Haar scaling | fixes local integral normalization | existence of a Haar measure fixes its scalar |
| trace/charpoly | transports spectral/Frobenius data | finitely many traces identify arbitrary representations |

Hypotheses must be charged where used: finite-dimensionality enables rank/trace;
finite residue field and adic completeness define the deformation category; local
compactness gives Haar existence; self-duality selects a scalar; Dedekind hypotheses
make height-one primes and ideal norms available.  None of these hypotheses is free
merely because Mathlib supplies the vocabulary.

## 5. Asset 4: reusable interfaces

```text
FoundationUseCertificate
  symbol; ownerLayer; exactObjectKey
  activeCallSites; hypothesesUsed
  sourceEvidence; compiledEvidence; axiomEvidence

NormalizationTransportCertificate
  sourceObject; targetObject; bridge
  scalarOrConvention; downstreamConsumer

ImportReachabilityCertificate
  importedModule; reachableSymbol
  activeUse : optional exact call site

SharedChargeCertificate
  quantity; owner; firstChargeSite
  downstreamReuseSites; noDoubleCharge
```

`ImportReachabilityCertificate.activeUse = none` is useful negative evidence but is
not a proof dependency.  `FoundationUseCertificate` requires an exact object key,
so a common theorem name alone cannot merge two branches.

## 6. Asset 5: failure certificates

Reject a background-library transfer if it:

1. promotes a broad import to an active proof edge;
2. cites a theorem name but not the instantiated field, prime, ring or measure;
3. conflates Mathlib ownership with a project proof;
4. reports source occurrence as compiled or axiom closure;
5. replaces normalized `algNorm sigma` by the raw representation;
6. changes DVR or residue field while retaining a module-length numeral;
7. treats Haar uniqueness as equality without recording the scalar;
8. uses the same `finrank` numeral to identify different spaces;
9. charges ideal norm, rank or measure scaling again in every consumer;
10. assumes a background theorem's current statement matches the version used by
    an unavailable `.olean` file.

## 7. Asset 6: applicability boundary

Reusable are the evidence-layer separation, exact object keys, active-use test,
normalization transport and unique-charge ownership.  The particular number fields,
DVRs, additive characters, self-dual measures, local correspondences and Frobenius
rigidity hypotheses remain branch-specific.  This package does not prove Mathlib's
theorems, certify every transitive leaf, or infer that two semantic roles have one
Lean object merely because they use the same shared API.

## 8. Asset 7: low-memory audit

`computations/rh_b_shared_foundation_seven_asset_audit.py` reads a fixed set of
small source witnesses and checks the five contract families, the source/compiled/
axiom wording, and registry/gap status.  It launches no Lean process, scans no
transitive import closure and builds no `.olean` file.  Passing therefore certifies
the representative source ledger only; the complete load-bearing background census
and version-locked kernel ledger remain open.
