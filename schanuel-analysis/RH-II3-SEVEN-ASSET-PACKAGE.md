# RH II3 Archimedean height budget: seven-asset package

Date: 2026-11-26

## 1. Scope and ownership boundary

This package audits the active Archimedean consumer route, not every theorem with
`frame`, `height`, or `descent` in its name.  Its unit of accounting is one coupled
object: the metric frames and placewise chain that create `HtNums`, followed by the
same averaged height data through `height_bound_at_set`, exact mean correction and
the final word consumer.

The fixed source anchors establish the route and its normalization interfaces.  The
21 internal/terminal/covolume hypotheses, theta-period suppliers and transitive
compiled proof-term/axiom closure remain open until each supplier is reconciled.

## 2. Asset 1: active causal and consumer graph

```text
KerChain plus row/column ties
 -> KerSide and LastSide
 -> exists_htNums_of_kerSide_lastSide       (one common threshold)
 -> rowsBody_colFace
 -> rowsBody_of_framed                      (FactorBounds plus terminal pairing)
 -> height_chain_atR
 -> HtNums.le_hu
 -> height_bound_at_set
 -> exists_cu                              (one common exact-mean correction)
 -> divClausesR_of
 -> wordFacts_of_face / wordFacts_of_clauses

divisor_inequality_assembly
 -> exact cancellation of the pq*w*logOm main term
 -> error_absorption
 -> divIneqRecord_of and RecNums.divIneq
 -> final rescaling
```

`exists_htNums_of_kerSide_lastSide` is the merge gate: `KerSide` and `LastSide`
must hold under one threshold before a single `HtNums` is constructed.  Separate
existential thresholds cannot be silently combined.  `rowsBody_colFace` then passes
that record to the concrete row/column consumer; `rowsBody_of_framed` is the metric
bridge, not a replaceable theorem with a similar frame-related name.

`third_descent_inequality` belongs to a separate branch-sandwich development.  It
is not on this consumer graph and therefore contributes no improvement to II3's
final exponent unless an explicit call edge is added.

## 3. Asset 2: metric, place and exact-mean object graph

```text
positive-definite metric frame at every infinite place
 -> first-column isometry and inverse-frame control
 -> placewise internal chain plus terminal pairing
 -> HtNums.hPn and HtNums.sz
 -> mean over embeddings / mean over infinite places
 -> exact logarithmic mean of kappa
 -> one scalar correction shared by all places
 -> corrected pointwise majorants with unchanged target mean
```

The embedding/place conversion is an equality with a factor of two at complex
places, certified by `meanEmb_eq_meanLog` under `IsTotallyComplex`.  It is neither
a cardinality-free identification nor a disposable inequality.  Dropping the two
changes the mean and invalidates the downstream slope normalization.

`exists_cu` chooses one common correction, rather than independent placewise
rescalings.  In the active use it enforces the exact identity

```text
mean(log cu) = hu - meanLog(kappa),
```

while retaining every pointwise majorant.  This is a mean-preserving majorant:
first dominate locally, then translate the whole family by one scalar so the global
mean is exact.  The correction must remain attached to the same `HtNums` and kappa
family consumed by `wordFacts`; an equal-looking average on another frame is not a
same-object bridge.

## 4. Asset 3: unique charging points and cancellation budget

| Charge | Unique II3 charging point | Forbidden duplicate |
|---|---|---|
| internal chain | placewise intermediate transitions in `height_chain_atR` | one worst loss per place after averaging |
| terminal pairing | final column/row pairing in `rowsBody_of_framed` | recharging it as another internal edge |
| covolume block | determinant/covolume suppliers among the 21 conditions | adding determinant loss again after `HtNums` |
| distinguished place | exceptional-place decomposition before the tail average | bounding the exceptional place once more by the tail maximum |
| metric frame | scalar frame and minimum-eigenvalue loss before place averaging | importing a same-named frame estimate from another route |
| exact mean | one common correction in `exists_cu` | independent corrections at each place |
| main term | exact exponent-sum cancellation in `divisor_inequality_assembly` | taking absolute values before cancellation |
| residual errors | constants `5,3,9,15,6` and `La <= 3L` in `error_absorption` | hiding a main term inside an error envelope |
| final scale | `(50*C0+10)*(ce/C0) <= 60*ce` at `divIneqRecord_of` | a second global safety factor |

The 21 hypotheses are a supplier ledger, not the number 21 as a black-box fee.
They split into local/internal, terminal, covolume/determinant, distinguished-place,
frame/eigenvalue and global-mean obligations.  Every entry needs a supplier, its
quantifier scope, the exact object it bounds and its sole consumer.  Until that
ledger is source-reconciled, this budget is structurally closed but deeply partial.

The governing order is cancellation first, absolute-value estimates second.  The
main finite/infinite contribution is removed algebraically; only passage, kernel,
level-six, terminal, exponent and character defects enter error absorption.

## 5. Asset 4: consumer interfaces

```text
CommonThresholdHtNums
  kerSide; lastSide; sharedThreshold; htNums; rowConsumer

MetricFrameTransport
  placeMetric; firstColumnIsometry; inverseFrame
  internalChain; terminalPairing; factorBounds

EmbeddingPlaceMean
  totallyComplex; conjugateEmbeddingFactorTwo
  embeddingMean; infinitePlaceMean; exactEquality

MeanPreservingMajorant
  pointwiseMajorant; commonScalarCorrection
  exactLogMean; correctedFamily

DistinguishedPlaceTail
  distinguishedPlace; exceptionalCharge; tailAverage

CancellationFirstErrorLedger
  mainExponentIdentity; exactCancellation; residualDefects
  errorConstants; finalRescaling

II3SameObjectBridge
  ii1ShiftedLattice; ii2QuotientMetric
  ii3HtNumsAndKappa; ii4FrameEnergy
  equalityOrIsometry; chargeOwnership
```

The first six interfaces describe the source route.  `II3SameObjectBridge` is the
open integration interface: names and matching dimensions are insufficient.  It
must identify the metric, place indexing, determinant line, kappa family and height
record by equality or a proved isometry before II1, II2, II3 and II4 budgets can be
combined and declared once-paid.

## 6. Asset 5: failure certificates

Reject an II3 transfer or completion claim if it:

1. combines `KerSide` and `LastSide` proved under unrelated thresholds;
2. replaces `rowsBody_of_framed` by a theorem merely containing `frame`;
3. drops the complex embedding/infinite-place factor of two;
4. makes an independent correction at each place and then claims the same mean;
5. multiplies a per-place maximum by the number of places after mean aggregation;
6. charges the terminal pairing as both a chain edge and an endpoint;
7. charges a covolume or determinant loss again after its 21-condition supplier;
8. estimates the distinguished place inside both the exceptional and tail terms;
9. takes absolute values before the main exponent cancellation;
10. counts `third_descent_inequality` although the active consumer does not call it;
11. conflates `FrameNumberBoundFamily`, `Compl3`, and `LinkS`: the first is a
    finite-place/fullness slope-average route, the second an explicit cancellation
    with `20+6/eps`, and the third the relative-trace near-orthogonality input;
12. identifies II1/II2/II4 objects with II3 by notation rather than equality/isometry;
13. exports theta-period or totally-complex normalization as a generic lemma;
14. reports fixed source anchors as transitive compiled proof-term/axiom closure.

These certificates are constructive audit stops: each failure names the missing
call edge, normalization equality, common quantifier or charge owner required to
resume the proof.

## 7. Asset 6: applicability boundary

Portable methodology consists of coupled-chain aggregation, merge-before-optimize,
distinguished-place decomposition, mean-preserving majorants, exact-log-mean
normalization, active-route linting and cancellation-first error accounting.  These
patterns can be useful in transcendence arguments when a family of local bounds must
retain an exact global mean.

RH-specific providers are the theta-period pairings, the concrete kernel/row chain,
the totally-complex embedding/place normalization, relative-trace `LinkS` input and
the particular exponent-sum identity.  A Schanuel application must supply analogues;
it may not import their conclusions by renaming variables.

Exit from partial status requires: (1) the active closure below `FactorBounds`,
`height_bound_at_set` and theta pairing to be compiled/axiom-audited; (2) all 21
conditions to have supplier, quantifier, object and consumer entries; (3) the common
correction to be tracked into the final slope/word consumer; and (4) the II1/II2/II4
same-object bridge to be proved.

## 8. Asset 7: low-memory audit

`computations/rh_ii3_seven_asset_audit.py` checks a fixed set of direct source
anchors for the merge gate, row/frame consumer, `HtNums`, height bound, exact common
correction, embedding/place mean equality, word consumers and the inactive third
descent branch.  It also checks that the registry and whole-gap preserve the 21-item,
same-object, external-normalization and compiled-closure boundaries.

It performs no recursive corpus scan and invokes no Lean build.  Passing certifies
the route map and methodological ledger, not the remaining deep closure.
