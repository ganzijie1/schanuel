# RH P0 Count/Sum actual-source witness certificate

Date: 2026-11-26

## Claim boundary

This artifact repairs one precise weakness of
`RH-P0-COUNT-SUM-WITNESS-INTERFACE.md`: the new Lean source imports the real RH
modules and its certificate fields have the existing `CountI`, `CountII`,
`CountIII`, `CountIV`, `CountV`, `CountVs`, `CountZ`, `SumIn`, and `SumOut`
types.  It is no longer an `Init`-only finite model.

The source has not yet been accepted by a Lean compiler.  The pinned project
requests `leanprover/lean4:v4.33.1`; that toolchain is absent locally, and the
first `elan` installation attempt failed with an SSL connection reset.  Thus
this is an exact source certificate with a reproducible compile obligation,
not a claim that G1 is closed.

## 1. Exact theorem-application certificate

The file
`computations/rh_count_sum_actual_witness.lean` defines two records:

```text
SumInCert:
  countII : CountII
  countV  : CountV
  countVs : CountVs
  countIV : CountIV
  output  : SumIn
  output_eq : output = UpperTheory.V.HV.sumIn countII countV countVs countIV

SumOutCert:
  countI   : CountI
  countZ   : CountZ
  countII  : CountII
  countIII : CountIII
  output   : SumOut
  output_eq : output = UpperTheory.V.HV.sumOut countI countZ countII countIII
```

Unlike a record that merely stores an unrelated proof of `SumIn` or `SumOut`,
`output_eq` identifies the conclusion with the exact existing assembly theorem
applied to the retained inputs.  `assembleIn` and `assembleOut` fill this field
by `rfl`.

## 2. Return laws

The source gives definitional projection lemmas for all eight inputs and both
outputs.  For example:

```text
(assembleIn hII hV hVs hIV).countIV = hIV
(assembleOut hI hZ hII hIII).countI = hI
(assembleOut hI hZ hII hIII).output
  = UpperTheory.V.HV.sumOut hI hZ hII hIII
```

These are the valid return maps: they return the inputs from the enriched
assembly object.  No inverse from an arbitrary bare `SumIn`/`SumOut` proof to
the forgotten Count inputs is asserted.

## 3. Real existential witnesses

The source also defines noncomputable projections from the real dependent
existentials:

```text
countIExponent, countIR1, countIR2
countShapeExponent
countIVExponent
sumInExponent
sumOutExponent, sumOutR1, sumOutR2
```

The prime facts for `countIR1`, `countIR2`, `sumOutR1`, and `sumOutR2` are
recovered from the exact nested `Exists` proofs.  Hence these values are tied
to the actual propositions and dependent keys, although they are classical
choices and not executable numeric algorithms.

## 4. Remaining formula-trace obligation

The records certify theorem provenance and exact projections.  They do not yet
export the source-local equalities

```text
C_in  = C4 + 2 * max C2 (max C5 C6) + 9 + l * chi.N
C_out = C1 + 3 * max CZ (max C2 C3) + 4.
```

Those formulas occur inside opaque theorem bodies.  A robust completion should
refactor `sumIn` and `sumOut` so that a witness-bearing constructor is the
primary theorem and the old proposition theorem is its forgetful corollary.
Trying to infer the formula from an arbitrary proof of `SumIn` or `SumOut`
would again demand an invalid inverse to a forgotten existential.

## 5. Reproduction and status

Intended compile command from the RH Lean project root:

```text
lake env lean E:\schanuel\schanuel-analysis\computations\rh_count_sum_actual_witness.lean
```

Current status:

```text
real_RH_types_bound=YES
exact_theorem_application_edges=2
definitional_projection_laws=10
real_existential_choice_projections=9
prime_recovery_lemmas=4
lean_source_status=CONSTRUCTED
lean_compile_status=BLOCKED_MISSING_TOOLCHAIN_NETWORK_RESET
formula_trace_status=OPEN_REFACTOR
G1=PARTIAL_SOURCE_CERTIFICATE_NOT_COMPILED
RH_completion_claim=NONE
Schanuel_completion_claim=NONE
```

