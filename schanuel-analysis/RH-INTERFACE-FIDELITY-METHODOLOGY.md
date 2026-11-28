# RH Lean interface-fidelity methodology

## 1. Proof role

This audit asks a different question from kernel validity and placeholder freedom:

> Does the type actually consumed by the RH proof carry the mathematical content suggested by its name, file, record field, and informal proof narrative?

The answer is not obtained by counting files or by scanning only for `sorry`, `admit`, and declared axioms.  A proof can be kernel-valid and placeholder-free while a named field is definitionally `True`, a parameter is disconnected from the result, an adapter merely renames a deeper obligation, or a geometric API is inhabited by a deliberately degenerate model.

The audit therefore protects four proof roles:

1. **assumption fidelity**: every advertised hypothesis channel reaches an active consumer or is explicitly classified as redundant;
2. **conclusion fidelity**: a named theorem or record field has the proposition its name claims, rather than an empty compatibility slot;
3. **supplier fidelity**: a short adapter is credited only after its substantive supplier and that supplier's assumptions are followed;
4. **model fidelity**: an abstract instance used on the critical route represents the intended mathematical category, or its usable consequences are restricted to what the instance really proves.

This is a corpus-wide semantic interface audit, not a request to reproduce every Lean file.  The unit of analysis is a declaration together with its suppliers and consumers.

## 2. Core mechanism: declaration-consumer-supplier triangles

For every load-bearing declaration `d`, record three interfaces:

```text
advertised role/name
        |
        v
actual normalized type of d  <---- substantive supplier closure
        |
        v
critical consumers and the fields/arguments they really use
```

Fidelity is established only when all three sides agree.  In particular:

- the declaration's normalized type must contain the advertised invariant;
- its proof must obtain that invariant from a genuine supplier rather than a vacuous inhabitant;
- the critical consumer must project or otherwise use that invariant;
- any interpretation stronger than the normalized type must be excluded from the methodology ledger.

This triangle avoids two opposite errors.  It does not call every `True`, unused parameter, or one-line theorem a mathematical defect; and it does not accept a plausible filename or theorem name as evidence that the corresponding mathematics has been formalized.

## 3. Candidate scanners

The scanners below generate review candidates.  They never by themselves establish a mathematical error.

### 3.1 Vacuous-field scanner

High-signal syntax:

- a `True` conjunct inside a bundled specification;
- a record field whose type unfolds to `True`;
- constructors or monotonicity lemmas that fill a position with `trivial`;
- destructuring patterns that discard a field, such as `obtain <..., -, ...>`;
- a family of constants with one channel absent from every bound.

The follow-up check is a **projection census**: search the transitive consumer closure for projections, destructuring positions, rewrites, and applications of the candidate field.  A field is confirmed dead on a route only when no critical consumer extracts proof data from it.

### 3.2 Ignored-parameter scanner

Candidate signal: a theorem or definition declares a parameter, but its body does not mention the binder.  The audit then asks:

1. Is the conclusion itself substantive?
2. Does the body forward to a proved theorem independent of the parameter?
3. Is the parameter merely part of a uniform API, or was it advertised as a necessary mathematical input?
4. Do downstream constructors rely on the apparent dependency for provenance?

An ignored parameter can mean an over-strengthened signature, a compatibility convenience, a stale dependency, or a real specification break.  It is not automatically a vacuous conclusion.

### 3.3 Thin-adapter scanner

Candidate signals are very short proof modules, `exact`/direct-term forwarding, same-named `...Statement` modules, and aggregators that export declarations from imported implementations.

Classify each file as one of:

- **specification only**: defines a proposition but proves it nowhere;
- **transparent adapter**: forwards exactly to a substantive imported theorem;
- **projection adapter**: extracts a field from an assumption bundle;
- **renaming aggregator**: republishes selected results but may leave other advertised names unproved;
- **assumption boundary**: packages literature or open hypotheses as record fields.

A transparent adapter is legitimate, but it contributes no independent mathematical closure.  Its proof credit belongs to the supplier closure.  Conversely, a proposition-only `Statement` file is not evidence that the proposition has been proved.

### 3.4 Degenerate-model scanner

High-signal constructions include:

- `PUnit` used for geometric classes, metrics, or moduli;
- `Empty` used for a parameter space with obligations discharged by elimination;
- positivity, smoothness, nefness, bigness, or plurisubharmonicity defined as `True`;
- cohomology spaces set to bottom objects;
- volumes, intersections, heights, and curvature set uniformly to zero;
- abstract existence predicates specialized to `fun _ _ _ => True`.

The decisive test is **route activity**.  If the degenerate instance is merely a consistency test or unused toy model, it is harmless.  If the critical RH constructor instantiates its advertised geometric interface with that model, the route proves only the explicit consequences valid in the degenerate model.  It does not prove existence of the intended concrete geometry without a nondegenerate realization and comparison theorem.

### 3.5 Name/type and import/body mismatch scanner

Two further warnings are useful:

- a record field or filename names theorem `X`, while its normalized type is a different proposition;
- a file imports implementations of several advertised results but exports only a strict subset.

These are provenance and specification signals.  Lean attaches meaning to declarations and types, not filenames.  Therefore a misleading filename is not a mathematical error, but the absent declaration must not receive proof credit.

## 4. Lightweight static-check protocol

The low-memory pass should be staged rather than run as one corpus-wide regular expression over all source text.

1. Use the existing declaration/import database to locate exact modules and declaration headers.
2. Run targeted `rg -n -C` searches inside the located module or narrow branch for `True`, `trivial`, `PUnit`, `Empty`, the declaration name, and its record projection.
3. Read the complete declaration body and the immediately imported supplier or statement module.
4. Search the known top-chain consumers for projections and call sites.
5. Add a manifest row with normalized type, supplier, consumers, and evidence class.
6. Compile only when elaboration or definitional reduction is genuinely ambiguous; do not trigger a full build for a textual provenance question.

The declaration database is useful for location and deduplication, but a header index is not a semantic proof.  Text search is useful for candidate generation, but must be followed by source and consumer review.

## 5. Evidence scale

Every finding receives one of the following statuses:

| Status | Meaning |
|---|---|
| `S0 signal` | Textual or naming anomaly only; no semantic conclusion. |
| `S1 source-confirmed` | The declaration body and normalized local type were read. |
| `S2 consumer-confirmed` | Relevant direct consumers were checked for actual projections/argument use. |
| `S3 route-confirmed` | The critical transitive RH route was checked far enough to classify the effect. |
| `S4 compiled` | The relevant focused closure was elaborated/compiled in addition to source review. |

The labels "dead field," "active degenerate model," and "conclusion mismatch" require at least `S2`; claims about the final RH route require `S3`.  `S4` strengthens kernel evidence but does not replace semantic review.

## 6. Confirmed interface samples

### 6.1 Dead conjunct, not a false inference: `ResidueKilled.DM`

`Development/WeilBound/RepresentationTheoryGL/EisensteinResidues/AnisotropicGlobalForms/DmOfHyp.lean` defines `DM` with a middle `True` conjunct.  `dm_of_two` accepts a `True` input, ignores it, and reconstructs the middle output with `trivial`.  The audited consumers use the continuation/regularity and basic-identity/zeta-continuation components, not the `True` component.

- **proof role**: continuation plus doubling identity package;
- **mechanism retained**: the two real analytic clauses;
- **tool finding**: field projection census;
- **failure boundary**: the middle slot cannot support any separate analytic claim;
- **evidence**: `S3 route-confirmed` in `RH-LEAN-FULL-AUDIT.md`.

### 6.2 Disconnected parameter channel: `TransportedAlt.t`

`Formalism/SharpRestriction/ParamsHeightRankConstant.lean` gives `TransportedAlt` four channels, `pre`, `t`, `mid`, and `last`.  `FamP.Large` constrains `pre`, `mid`, and `last`, but places literal `True` in the `t` position; its monotonicity and supremum lemmas fill that position with `trivial`.  The audited threshold route uses the other channels and no theorem extracting a `t` bound has been found.

- **proof role**: simultaneous threshold transport;
- **mechanism retained**: the three connected bound channels;
- **tool finding**: constructor-field alignment plus projection census;
- **failure boundary**: no claim of simultaneous four-channel transport is reusable;
- **evidence**: `S2 consumer-confirmed`; corpus-wide absence remains a searchable frontier, not an absolute theorem.

### 6.3 Composite-name mismatch: Zhang input

`ZhangDimensionPushDownGrassmannianHeightBounds` is actually
`ZhangLowerX.Statement AND DimX.Statement AND True AND PushDown.Statement AND GrassmannianHeightZTwo.Statement`.
The audited equivalence consumers use the four named real propositions and fill/discard the unnamed third position.

- **proof role**: bundle four geometry/height inputs;
- **mechanism retained**: the four explicit propositions;
- **tool finding**: normalized proposition shape versus composite name;
- **failure boundary**: there is no fifth proved geometric condition;
- **evidence**: `S3 route-confirmed`.

### 6.4 Genuine conclusion mismatch: `siegelEisensteinSimplePole`

`DiscreteSpectrumResidualClassification.lean` defines
`GlobalTheory.Published.UnusedSlot72 : Prop := True`.  Multiple hypothesis records type the field named `siegelEisensteinSimplePole` by this unused slot.  In `EveryCharacterOfLiteratureOfVWin.lean`, the supplying theorem returns `UnusedSlot72` by `trivial`, and the final constructor installs that value.  A separate substantive proposition `GlobalTheory.Published.SiegelEisensteinSimplePole` exists in `SiegelEisensteinSimplePoleOfDoublingMethod.lean`, but it is not the type of the final field.

- **proof role advertised**: simple-pole theorem;
- **actual mechanism**: empty compatibility slot;
- **tool finding**: record-field type normalization and final-constructor tracing;
- **failure boundary**: this field provides no simple-pole theorem and cannot be cited as one;
- **evidence**: `S3 route-confirmed`.

### 6.5 Ignored parameter without vacuous conclusion

In `EveryCharacterOfLiteratureOfVWin.lean`, both
`unramified_doubling_gl_of_literature (O : OpenLiteratureStatements)` and
`weil_siegel_formula_unitary_of_literature (O : OpenLiteratureStatements)` do not use `O`.  Their conclusions are nevertheless supplied respectively by `GlobalTheory.UnramDoublingProof.unramifiedDoublingGL` and `UpperTheory.Lit.Sw47.weilUnitary`.

- **proof role**: publish proved results through a uniform literature API;
- **mechanism retained**: substantive parameter-independent suppliers;
- **tool finding**: binder-use check followed by supplier chase;
- **failure boundary**: `O` is not evidence for these results, and provenance graphs must remove that dependency edge;
- **evidence**: `S2 consumer/supplier-confirmed`; not a mathematical-vacuity finding.

### 6.6 Active degenerate geometry: `anyGeometry` and `geoDegenerateNoTau`

`OverIx.lean` defines `anyGeometry : GeoP := fun _ _ _ => True`; `OAt anyGeometry` therefore retains `LamAre` but makes its `geo` field vacuous.  `oAt_any` constructs that field with `trivial`.  The wider route uses `geoDegenerateNoTau`, whose source sets classes and metrics to `PUnit`, cohomology to the bottom submodule, volumes/intersections to zero, and many geometric predicates to `True`; associated junk packages also use empty parameter spaces and elimination.

- **proof role advertised**: geometric realization supporting arithmetic data;
- **actual mechanism**: an abstract API instance preserving selected combinatorial/local/numerical fields;
- **tool finding**: degenerate-instance scan plus active-constructor trace;
- **failure boundary**: only explicit combinatorial, lattice, and numerical consequences may be reused.  Concrete Shimura/Arakelov geometry is not supplied without a nondegenerate model and comparison theorem;
- **evidence**: `S3 route-confirmed`.

### 6.7 Filename and aggregator mismatch: `SymGramPosSemidef.lean`

`Formalism/FockGram/SymGramPosSemidef.lean` imports statement and implementation files but exports only `fockHerm`, `subIndexNorm`, and `hermDual`; it proves neither `SymGramPosSemidef` nor `SymGramPosDef`.  The inspected RH consumers use `hermDual`.

- **proof role**: aggregation of Fock/Gram consequences used downstream;
- **mechanism retained**: the three actually exported theorems and their suppliers;
- **tool finding**: exported-declaration inventory versus filename/import list;
- **failure boundary**: no positivity theorem may be credited from this filename alone;
- **evidence**: `S2 consumer-confirmed`; this is not evidence that either positivity statement is false.

## 7. Failure boundaries of the scanner itself

The following inferences are forbidden:

- `True` occurs, therefore the final theorem is false;
- a parameter is unused, therefore the conclusion is vacuous;
- a proof is one line, therefore no mathematics exists below it;
- `PUnit`, `Empty`, a bottom object, or zero occurs, therefore the model is invalid;
- a filename names a theorem, therefore that theorem is exported;
- a placeholder scan is clean, therefore the specification is faithful;
- no textual projection was found, therefore no use exists through an abbreviation, coercion, typeclass, or higher-order bundle.

Definitional unfolding, notation, typeclass synthesis, coercions, and higher-order passage of whole records can hide use.  Ambiguous cases must be downgraded to `S0`/`S1` or checked by focused elaboration and consumer inspection.

## 8. Reusable tool produced by this audit

The reusable artifact is a **semantic interface ledger** with one row per load-bearing declaration:

| Declaration | Advertised role | Normalized type | Supplier | Used arguments/fields | Critical consumers | Model class | Evidence | Transfer permission |
|---|---|---|---|---|---|---|---|---|

`Transfer permission` is one of:

- `full`: the advertised invariant and its quantitative dependencies are present;
- `restricted`: only named projections or explicit consequences may migrate;
- `adapter-only`: reuse the supplier, not the wrapper as independent evidence;
- `excluded`: the advertised interpretation is absent on the audited route;
- `open`: evidence is insufficient.

This ledger should be joined to the existing file reconciliation and top-chain manifests.  File coverage answers "what was read"; the interface ledger answers "what mathematical content actually crossed each boundary."

## 9. Methodological consequence for RH and Schanuel work

The RH corpus yields transferable methods only after interface fidelity is imposed.  A combinatorial inequality proved inside a degenerate model may still be useful if restated with exactly its real hypotheses.  A dead threshold channel, empty simple-pole slot, or unused literature parameter supplies no transferable mathematical input.  A transparent adapter can be reused after its supplier closure is verified.

Accordingly, Schanuel work must import normalized contracts, not theorem names, filenames, or informal labels.  This audit is a gate on method extraction; it is not by itself a proof of RH, nor does it authorize entry into the Schanuel proof phase.

## 10. Current status

The scanner methodology and the representative high-risk classes are now source-grounded.  The examples above are sufficient to establish the audit paradigm, but they do not constitute a complete corpus-wide interface census.  Remaining work is to populate the semantic interface ledger for every load-bearing top-chain declaration, prioritizing whole-record passages, typeclass-provided structures, and the remaining assumption bundles where direct textual projection searches can miss use.
