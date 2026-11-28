# RH II3: archimedean budget methodology audit

Date: 2026-11-25

## 1. Scope and status

II3 is not the assertion that some height is bounded.  It is the mechanism
that converts a coupled chain of local metric maps, a terminal period pairing
and finitely many determinant conditions into one averaged archimedean budget
with the correct mean.  The active source chain through `DivClausesR ->
wordFacts` has been reconstructed.  Exact all-declaration and compiled closure
below theta, `FactorBounds` and elementary real inequalities remains open.

## 2. Active proof graph

```text
KerChain + row/column ties
  -> KerSide                         internal maps
  -> LastSide                        terminal map
  -> exists_htNums_of_kerSide_lastSide
       common thresholds and HtNums/FactorBounds
  -> rowsBody_colFace
       inverse metric frames + first-column isometry
  -> rowsBody_of_framed
       actual matrix chain + terminal pairing norm
  -> height_chain_atR
       coupled-chain sum - frame/eigenvalue corrections
       + average over infinite places
  -> HtNums.le_hu
  -> height_bound_at_set
       10 internal mean/size conditions
       + 11 terminal determinant conditions
       + covolume tail and distinguished place
  -> exists_cu
       common correction preserving exact log mean
  -> divClausesR_of
  -> wordFacts_of_face / wordFacts_of_clauses.
```

The third `DivClausesR` clause then follows a different arithmetic
cancellation:

```text
divisor_inequality_assembly
  -> cancel pq*w*logOm against kernel exponents
  -> retain card(J)*(ph(a)-a*logOm)-a*logT
  -> error_absorption
       passage/kernel/level-six/terminal/exponent/character errors
  -> divIneqRecord_of + RecNums.divIneq
  -> Nc rescaling and final x^eps*(B0+Nc) form.
```

The nearby theorem

```text
HtNums.hPn_le_hA -> third_descent_inequality
```

is a proved side branch, but a usage check finds no call from the active final
route.  It must not be credited to the final exponent budget.

## 3. Object and normalization graph

The same chain object is transported through:

```text
kernel datum
  -> tied rows/columns
  -> positive-definite metric frames
  -> placewise operator chain
  -> terminal bilinear period pairing
  -> averaged logarithmic height
  -> lattice/metric equivalences in wordFacts.
```

The first-column map is proved isometric after constructing inverse metric
frames; this is stronger than an integral basis change.  At the record bridge,
`meanEmb_eq_meanLog` supplies the factor-two conversion between complex
embeddings and infinite places in a totally complex field.  `hTie_of` unfolds
the actual height formula.  These conversions are part of the normalization,
not cosmetic rewrites.

`exists_cu` starts with pointwise exponential majorants, then multiplies all
of them by one common correction so that

```text
mean(log cu) = hu - meanLog(kappa)
```

holds exactly.  Independent pointwise rescalings would destroy the prescribed
mean and cannot replace this step.

## 4. Budget graph

| Budget component | Provider | Consumer / charging point |
|---|---|---|
| internal operator maps | `KerSide`, coupled chain bounds | once in `height_chain_atR` |
| terminal operator and period pairing | `LastSide`, terminal bilinear estimate | terminal part of `height_chain_atR` |
| covolume tail and determinant terms | 10 internal + 11 terminal conditions | `height_bound_at_set` |
| distinguished infinite place | separated in `height_bound_at_set` | absorbed into the single `Ch` |
| scalar frame/minimum eigenvalue | explicit subtraction in `height_chain_atR` | before place averaging |
| exact mean normalization | one common correction | `exists_cu` |
| main finite/infinite cancellation | exponent-sum identity | `divisor_inequality_assembly` |
| residual errors | explicit constants `5,3,9,15,6` and `La<=3L` | `error_absorption` |
| final rescaling | `(50*C0+10)*(ce/C0)<=60*ce` | `divIneqRecord_of` |

This graph prevents two common mistakes: multiplying a per-place maximum by
the number of places, and charging the same determinant tail once in the
height theorem and again in the divisor inequality.

## 5. Three frame-like routes that must remain separate

1. `FrameNumberBoundFamily` is produced from finite-place weight bounds,
   fullness and a rank-weighted slope average.  Its active route is
   `placesF_min' -> slopesNF_of -> height_bound_of_slope_fullness`.
2. `Compl3` cancels common explicit height terms and bounds the remaining
   kernel-place difference by the elementary constant `20+6/eps`.
3. `LinkS` is the actual near-orthogonality/relative-trace input used by the
   global `FrameF` construction.

They have different objects, suppliers and consumers.  Calling all three
"near-tight frame" would erase the budget graph and invite duplicate use.

## 6. Reusable paradigms and interfaces

- **Merge providers before optimizing.**  `KerSide` and `LastSide` are merged
  into one record and one common threshold before the height consumer.
- **Mean-preserving majorant normalization.**  Correct all pointwise
  majorants by one scalar selected from the desired logarithmic mean.
- **Distinguished-place decomposition.**  Separate one exceptional place,
  control the uniform tail, then absorb both into one named constant.
- **Active-route linter.**  A proved stronger theorem counts only if the final
  consumer calls it; source-name similarity is not evidence.
- **Cancellation-first error accounting.**  Perform the exact exponent-sum
  cancellation before taking absolute values of residual defects.

## 7. Failure certificates

- A theorem being present in the library does not make it part of the final
  proof: `third_descent_inequality` is the concrete counterexample.
- Independent rescaling at every place can satisfy pointwise bounds while
  changing the mean required by the slope inequality.
- Taking absolute values before cancelling `pq*w*logOm` loses the main term.
- A single label such as "frame bound" can falsely merge three incompatible
  providers and charge one conclusion twice.
- Record constructors such as `DivisionInputsWithoutNorm.ofRows` merely copy
  fields; the real providers remain `ArithAt`, `KerSide`, `LastSide` and
  `FactorBounds` descendants.

## 8. Applicability boundary and Schanuel transfer

The portable core is the coupled-chain height aggregator, exact-log-mean
normalization, cancellation-first error ledger and active-route audit.  The
RH-specific inputs are theta-period pairings, totally-complex place
normalization and the particular kernel/row chain.

For Schanuel, T2 would provide the minimum-norm chain and T4 the finite
content line.  The II3 lesson says their local estimates cannot simply be
multiplied step by step: first identify one common endpoint metric, merge
bulk and terminal providers, preserve the intended logarithmic mean, and
only then combine with the product formula.  The current
`T2-T4-ENDPOINT-IDENTIFICATION.md` shows that this object identification is
still open.

## 9. Exit criteria

II3 remains partial until:

1. the active proof-term closure below `height_bound_at_set`, `FactorBounds`,
   theta pairing and the real inequalities is reconciled;
2. all 21 internal/terminal conditions have supplier, quantifier and consumer
   entries in the constant ledger;
3. the common correction in `exists_cu` is tracked through the final slope
   consumer without a second normalization;
4. II1 divisibility, II2 slope and II4 relative-trace objects are shown to be
   the same objects consumed by the final word package.

The active main chain is understood; the complete method and end-to-end
integration are not yet closed.
