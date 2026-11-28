# RH methodology cross-document consistency audit

Date: 2026-11-25

## 1. Audit question

This audit checks whether three overview documents describe the same proof
methodology rather than three incompatible conclusion lists:

```text
RH-METHODOLOGY-ASSET-REGISTRY.md
RH-PROOF-METHODOLOGY-PARADIGMS-TOOLS.md
RH-TENSOR-SCHANUEL-INTEGRATION-2026-11-25.md
```

For each shared paradigm it compares four fields:

1. evidence level;
2. proved supplier;
3. intended consumer;
4. open boundary.

No new mathematical theorem is inferred from agreement among documents.

## 2. The three status languages are not interchangeable

| Document | Status language | What it measures |
|---|---|---|
| asset registry | `C/M/T/I` | conclusion, mechanism, transfer asset, whole-system integration |
| methodology map | `V/M/L/H` | kernel verification, mathematical audit depth, interface-only evidence, heuristic transfer |
| Schanuel integration | proved / exact finite evidence / methodological transfer / open | theorem strength for a stated Schanuel-side object |

An RH mechanism marked `M` may supply only a methodological transfer `H` on
the Schanuel side.  A Schanuel lemma marked proved does not increase RH
whole-proof coverage.  A kernel-verified RH conclusion `V` does not close its
mechanism or integration axes.  These are typing rules, not differences of
opinion.

## 3. Canonical supplier--consumer ledger

| Asset | Proved supplier | Consumer | Current boundary |
|---|---|---|---|
| RH whole-proof methodology | verified top exports plus partially audited analytic, arithmetic, automorphic, geometric and slope chains | complete seven-field asset package and cross-branch reconciliation | open as a whole; deep suppliers, compiled reconciliation and semantic census remain |
| T1 solvability | rational filtered surjectivity on the stated window | common finite-window construction | closed rationally; it supplies neither balanced metric nor primitive integral content |
| T2 metric | exact reductions, finite checks and several quotient/transfer identities | archimedean factor of the same `Q_N` used by Gate I | global balanced inverse/closure remains open |
| T3 content | conservative `A!(B!)^2` finite-content theorem | finite-place ledger on the common window | closed at its stated hypotheses; does not identify the Gate I quotient |
| T4 finite place | BIR-conditional primitive integral adjacent presentation with `D_p^{L_p}` | finite divisor of `CommonRoyCertificate` | conditional theorem proved; BIR-1--BIR-7 applicability to every arbitrary fixed prime open; same-object T2/Roy identification open |
| coordinate Koszul | split rectangular coordinate complex with unit nonzero Smith factors | removal of a coordinate relation-complex charge | does not cover arbitrary regular sequences/primes and does not imply `a_N=1` |
| CommonRoyCertificate | abstract rank-one quotient identity and exact finite prototypes | Gate I product-formula contradiction | concrete lattice, metric, constant class, evaluation and Roy columns not yet one object |

The decisive dependency is therefore

```text
T1 + T3 + T4(finite) + T2(metric)
                   --same-object identification-->
CommonRoyCertificate
                   --Roy smallness and a_N>=1-->
Gate I.
```

Separate subcritical bounds cannot bypass the middle arrow.

## 4. Definite stale states corrected

1. The methodology table formerly said T1 still lacked the returned-spill
   invariant space.  The integration audit later proved rational filtered
   surjectivity.  It now records T1 rationally closed and leaves T2/integral
   compatibility separate.
2. The methodology table formerly treated the T4 primitive integral adjacent
   presentation as unconditionally closed.  The BIR applicability audit now
   separates the proved conditional theorem from the still-open construction
   of BIR-1--BIR-7 for every arbitrary fixed relation prime; same-object
   metric/evaluation assembly is independently open.
3. The prolongation/Spencer row formerly asked for chain telescoping after
   the localized Spencer theorem had already supplied it.  It now separates
   proved four-face support from unproved metric/evaluation identification.
4. The support/exponent row formerly stopped at the warning that Neumann
   lifts may raise prime powers.  The later filtration theorem controls them
   by `D_p^{L_p}`; the warning remains only as the reason a one-copy divisor
   is false.
5. The coordinate Koszul row formerly made it sound as though that local
   theorem itself still awaited the general T4 finite-place proof.  It now
   distinguishes the unit coordinate relation index from the independent
   arbitrary-relation `D_p^{L_p}` theorem.
6. The integration conclusion formerly described the only residual T4 issue
   as an archimedean norm.  It now states the stronger and necessary
   CommonRoyCertificate interface: the finite map, T2 metric, constant class,
   evaluation and Roy-small columns must be literally the same object.

## 5. No contradiction after correction

The following apparently different statements are compatible:

- "T4 finite-place is conditionally closed" and "Gate I is open": the
  supplier exists only after BIR-1--BIR-7 are constructed, and its output has
  not yet been identified with the T2/Roy consumer object.
- "coordinate Koszul index is one" and "the certificate generator may be
  greater than one": relation-complex saturation and adjacent image content
  are different invariants.
- "RH exports are kernel verified" and "RH methodology research is open":
  conclusion verification is only the `C/V` side, not semantic and global
  integration completion.
- "a finite checker is exact" and "the uniform theorem is open": exact
  bounded evidence proves the tested instance, not all parameters.

## 6. Unresolved conflicts and missing interfaces

These are not editorial inconsistencies and were not changed into claims:

1. T2 still has no global balanced inverse theorem in the common endpoint
   metric.
2. The T2 structured matrix and T4 four-face/relation endpoint are not yet
   connected by based chain maps with controlled pullback Gram distortion.
3. Evaluation has not yet been shown to descend through that same concrete
   quotient using only the full Roy-small column box.
4. The RH asset registry still has open deep supplier/consumer reconciliation
   in II4, III1, III2, I2 and the corpus-wide semantic census.
5. The three evidence languages remain intentionally different; a future
   theorem must be entered in all three documents with its own typed status,
   not copied by textual analogy.

## 7. Lightweight regression check

`computations/rh_methodology_crossdoc_check.py` verifies the canonical status
anchors above and rejects the exact stale phrases corrected in this audit.
It is a documentation consistency test only.  It does not validate proofs,
infer completion percentages, or replace supplier/consumer semantic review.
