# RH III3 Galois/local input fidelity: seven-asset package

Date: 2026-11-26

## 1. Status and evidence boundary

III3 audits whether published local/Galois inputs are transported to the
same objects consumed by the global row.  It is not merely an inventory of
theorems whose names contain `literature` or `published`.

The final three-field record, internal strong-row constructor, 35-file closed
Frobenius subtree, and direct spherical/Iwahori local-global adapter are
source-reconciled.  Deeper `LitLoc`/`LitAut` mathematical inputs,
field-by-field transitive descendants, compiled proof-term closure and the
exact axiom ledger remain open.

Three evidence levels are kept disjoint:

```text
SOURCE   declaration body and direct supplier/consumer occurrence
COMPILED `.olean` dependency and kernel-checked proof-term slice
AXIOM    exact printed assumptions of the compiled declaration
```

Source inspection cannot certify either of the latter two.

## 2. Asset 1 and graph A: published/internal/consumer graph

```text
internal theta lift + geometry
  -> CoreAll + spherical compatibility + Iwahori compatibility
  -> Row0 -> Row0b
  -> galoisLocalGlobalStrong_recParameter = h

internal local LLC construction
  -> UpperTheory.Zero.LLC.recTExists

OpenLiteratureStatements
  { caraianiLocalGlobalDual      : Row
  , localLanglandsExists        : RecTExists
  , galoisRepOfPolarizedPairLit : Row }
  instantiated as { h, recTExists, h }
          |
          v
every_character_of_literature_of_vWin + vwin_of_row h
          |
          v
EveryCharacter -> RH consumer
```

The final record is therefore instantiated, not an unfilled bundle.  This
does not erase lower published boundaries.  The reconstructed LLC uses
precise `LitLoc` fields such as local existence, converse, depth-zero,
multisegments, cosocles, geometric lemma and BZ finiteness.  Purity and
polarized Galois rows ultimately expose named `LitAut` inputs such as Clozel,
Gelfand--Kazhdan, polarized-pair and Caraiani local-global statements.

Wrapper names are not evidence of projection.  For example,
`field_of_starFull_alt` accepts LLC/converse/exhaustion arguments but its
source body returns the already supplied strong row; by contrast the direct
LLC projection and Caraiani projection genuinely consume record fields.

## 3. Asset 2 and graph B: Frobenius/local object normalization

```text
cuspidal global object `pi`
  + local component witness `pi.IsLocComp w sigma`
  + normalized local representation `algNorm sigma`
  + local correspondence `rc` with `IsRecT h rc`
                         |
                         v
              local WD object `rc (algNorm sigma)`
                 /                         \
away from l: `wdOf h hl iota r`       above l: `wdAt P iota Bw h hj ...`
                 \                         /
        compare dimension, `mono0`, degree-zero Weil charpolys
```

The comparison never silently identifies raw `sigma` with its parameter:
the absolute-value normalization is explicitly `algNorm`.  `IsLocComp`
binds the local representation to the global cusp object.  `IsPlaceOver`,
`LocBridge` and `Pst.Induces` bind the coefficient embedding and decomposition
group above `l`.

At spherical places, `exists_hasSat` transports local spherical Satake data
back to `(CG.mk pi).HasSat`; `CoreAll` then supplies crystalline and de Rham
clauses for that identical Satake object.  At Iwahori-fixed places, the
adapter additionally records fixed-vector nonvanishing, `Apart`, tame/square-
free guards and the same normalized WD object.

The Hodge normalization is explicit: infinitesimal-character entries are
shifted by `(a-1)/2`, and conjugate embeddings satisfy the common purity
weight relation `HT(conj tau) = wt - HT(tau)`.

## 4. Asset 3 and graph C: closed Frobenius and hypothesis-use ledger

The internal closed-Frobenius chain is:

```text
joint trace approximation
 -> closed crystalline/de Rham model
 -> finite Breuil--Kisin coordinates
 -> Frobenius-compatible Acris/Bcris operators
 -> trace limit for every Weil power
 -> equality of power traces
 -> equality of Frobenius characteristic data (`ClosedPhi`)
```

Its terminal source constructor is
`congPhi_of_closedTr ClosedTr_holds powTr_holds`.  Reading the 35 files proves
source implementation at that directory boundary; it is not compiled or
axiom closure.

Direct local-to-global hypothesis use is:

| Hypothesis | Actual use |
|---|---|
| `CoreAll` | constructs the weak global row and spherical crys/dR clauses |
| `R1` | toral/plain local comparison branch away from and above `l` |
| Iwahori compatibility | non-toral tame branch and degree-zero charpoly comparison |
| `IsRecT h rc` | dimension, normalization laws and WD comparison |
| `pi.IsLocComp w sigma` | genericity and global/local Satake identification |
| spherical fixed vector | produces `HasSat`, then crys/dR |
| `LocBridge` + `Pst.Induces` | identifies the above-`l` decomposition object |
| `mono0` | removes monodromy ambiguity before equality/charpoly transport |

`charPol_of_ine` extends inertia-coset comparisons only to degree-zero Weil
elements using the explicit Frobenius-times-inertia decomposition.  It is not
a claim that finitely many Frobenius traces identify arbitrary representations
without continuity, semisimplicity and the stated rigidity hypotheses.

## 5. Asset 4: reusable fidelity interfaces

```text
PublishedInputCertificate
  fieldName; exactStatement; projectionSites; internalOrExternal

LocalObjectKey
  globalCusp; place; coefficientPlace; localComponent
  normalization; localCorrespondence; decompositionBridge

LocalGlobalCompatibilityCertificate
  awayL; aboveL; spherical; Iwahori
  assumptionsUsed; outputObject; normalizationEqualities

EvidenceCertificate
  sourceBody; compiledEdge; axiomSlice
```

The reusable method is to require the same `LocalObjectKey` on both sides of
every transport square, then attach a hypothesis-use list.  This prevents a
correct theorem about one normalization or coefficient embedding from being
silently applied to another.

## 6. Asset 5: failure certificates

Reject a purported closure if any of the following occurs:

1. A small top-level record is treated as proof of its deep literature fields.
2. A theorem named `*_of_literature` is assumed to project a record field
   without checking its body.
3. Raw `sigma` is identified with `rc sigma` instead of `rc (algNorm sigma)`.
4. `pi.IsLocComp w sigma`, coefficient place or decomposition bridge changes
   across a local-global square.
5. Spherical Satake compatibility is substituted for the Iwahori branch, or
   conversely.
6. Away-`l` `wdOf` is confused with above-`l` `wdAt`.
7. Equality after `mono0` is upgraded to equality with monodromy without the
   toral/tame hypotheses.
8. Frobenius trace agreement is used without all power traces, density,
   continuity/closedness or semisimple rigidity.
9. Purity/twist shifts are dropped while comparing Hodge or Satake data.
10. A source-level 35-file read is reported as compiled closure.
11. A clean placeholder scan is reported as an empty axiom slice.
12. A final instantiated record is used to claim every lower `LitLoc`/`LitAut`
    mathematical input has been internally proved.

## 7. Asset 6: applicability boundary

Reusable components are dense test-object recovery via all power traces,
normalization-keyed local transport, separate away/above-prime branches,
spherical/Iwahori case separation, and field-by-field assumption-use ledgers.

Specific components are unitary/CM polarization, `algNorm`, the exact
Weil--Deligne and p-adic Hodge packages, Breuil--Kisin/Acris/Bcris models,
Clozel/Caraiani/local-Langlands inputs and the repository's `Row0/Row0b`
schema.  These must be replaced, not renamed, in another application.

## 8. Asset 7: formalization and low-memory boundary

`computations/rh_iii3_seven_asset_audit.py` checks the exact three record
fields, their final instantiation, internal row constructors, 35-file
ClosedPhi terminal constructor, local normalization anchors, four branch
objects and registry/gap wording.  It does not invoke Lean, infer `.olean`
edges or print axioms.  Compiled and axiom closure remain explicit false
flags in its result.
