# RH P0 CountCert/SumCert witness interface

Date: 2026-11-26

## Claim boundary

This artifact specifies the smallest witness-bearing repair for gap G1 in
`RH-P0-COUNT-SUM-POINTHV-VWIN-LOCAL-GLOBAL-AUDIT.md`.  It does not change the
meaning of `CountI`, `CountShape`, `CountIV`, `SumIn`, or `SumOut`.  Every new
certificate has a `forget` map whose target is the existing proposition at the
same dependent key.

The records below are a formal specification and a checked finite prototype.
They have not been added to or compiled in the Lean project.  In particular,
this document does not close G1 and makes no RH-completion claim.

## 1. Why two Sum layers are necessary

An output witness alone and an assembled witness have different information.
The minimal interface therefore separates them:

```text
BareSumInCert / BareSumOutCert
    = output exponent, retained CountI primes where applicable, semantic proof

AssembledSumInCert / AssembledSumOutCert
    = exact input bundle + bare output + formula equalities + cost ledger
```

The bare layer has exactly the data of the current existential proposition.  It
cannot recover which input proofs or constants were used.  The assembled layer
retains those inputs explicitly and is the only legitimate domain for a
`project` map.

## 2. Minimal records

Lean-style pseudocode, deliberately not presented as compiled code:

```text
CountShapeCert (branch) (chi) : Type
  exponent : Nat
  valid    : original CountShape body at chi and exponent
  producer : ProducerRef                 -- audit metadata, not semantics

CountICert (chi) : Type
  exponent r1 r2 : Nat
  r1_prime r2_prime
  valid    : original CountI body at chi, exponent, r1, r2
  producer : ProducerRef

CountIVCert (chi,l,j,hl) : Type
  exponent : Nat
  valid    : original CountIV body at chi,l,j,hl and exponent
  producer : ProducerRef

BareSumInCert (chi,l,j,hl) : Type
  exponent : Nat
  valid    : original SumIn body at chi,l,j,hl and exponent

BareSumOutCert (chi) : Type
  exponent r1 r2 : Nat
  r1_prime r2_prime
  valid    : original SumOut body at chi, exponent, r1, r2
```

`CountShapeCert` is instantiated for `II`, `III`, `V`, `Vs`, and `Z`.
Dependent parameters, rather than copied equality strings, force `chi`, `l`,
`j`, and `hl` to agree.  The `valid` fields quantify over the original `host`,
`host.chi=chi`, `t`, `B`, `E`, `IsChiField`, `Omega`, `ld`, and local branch
data, so the semantic object is unchanged.

The two trace-bearing records are:

```text
AssembledSumInCert (chi,l,j,hl) : Type
  inputs    : CountII x CountV x CountVs x CountIV bundle
  output    : BareSumInCert chi l j hl
  cm        : Nat
  cm_eq     : cm = max C2 (max C5 C6)
  output_eq : output.exponent = C4 + 2*cm + 9 + l*chi.N
  charges   : CostLedger

AssembledSumOutCert (chi) : Type
  inputs    : CountI x CountZ x CountII x CountIII bundle
  output    : BareSumOutCert chi
  k         : Nat
  k_eq      : k = max CZ (max C2 C3)
  output_eq : output.exponent = C1 + 3*k + 4
  charges   : CostLedger
```

`BareSumOutCert.r1/r2` must be definitionally copied from its `CountICert`.

## 3. Assemble/project exchange diagram

For either inside or outside aggregation, the checked interface shape is:

```text
 Count input bundle b  ---------------- assemble ---------------->  AssembledSumCert b
        |                                                            |       |
        | forget each input                                          |       | forget
        v                                                            |       v
 existing Count Props  -------- existing proof body ------------> existing Sum Prop
                                                                     |
                                            project_i ---------------+
```

The left-to-right square must commute propositionally at the identical
dependent key.  The return triangle is stronger and definitional:

```text
project_i (assemble b) = b_i
```

There is intentionally no arrow from `existing Sum Prop` or `BareSumCert` back
to the original bundle.  Existential aggregation forgets that data.  Adding
such an arrow would assert a false inverse, not improve formalization.

## 4. Exact assembly formulas

The source body of `sumIn` gives

```text
Cm   = max C2 (max C5 C6)
C_in = C4 + 2 * Cm + 9 + l * chi.N
```

The source body of `sumOut` gives

```text
K     = max CZ (max C2 C3)
C_out = C1 + 3 * K + 4
r1_out = r1_CountI
r2_out = r2_CountI
```

These are not inferred from the result propositions; they are formulas visible
only in the current proof bodies.

## 5. Unique cost owners

| assembly | term | owner | charging rule |
|---|---|---|---|
| inside | `C4` | `CountIV` | pass through once |
| inside | `2*max(C2,max(C5,C6))` | `sumIn.max_normalization` | aggregate once, not once per branch |
| inside | `9` | `sumIn.final_le_slack` | add once |
| inside | `l*chi.N` | `sumIn.local_prime_field_absorption` | add once |
| outside | `C1` | `CountI` | pass through once |
| outside | `3*max(CZ,max(C2,C3))` | `sumOut.case_normalization` | aggregate once, not once per branch |
| outside | `4` | `sumOut.final_le_slack` | add once |

The max-selected branch exponents are not separately additive charges.  This
prevents the ledger from charging all mutually exclusive cases and then also
charging their maximum.

## 6. What can be extracted from current Lean

The numeric witnesses and their semantic proof fields are available from the
current propositions by a classical, noncomputable wrapper.  At the logical
level one forms a `Nonempty` certificate from the existential proposition and
uses classical choice.  This preserves the theorem meaning but does not create
computable provenance.

The output validity proof is present in the source bodies of `sumIn` and
`sumOut`, but it is not exported as a record constructor.  Implementing
`assembleIn/assembleOut` therefore requires refactoring those bodies into a
shared constructor or repeating their local proof.  Merely importing the
theorem result cannot expose its formula trace.

The following fields have no current semantic supplier:

```text
producer declaration identity                 NO_SEMANTIC_SUPPLIER
source artifact hash                          NO_LEAN_TERM_SUPPLIER
unique cost-owner labels                      NO_SEMANTIC_SUPPLIER
original Count bundle from arbitrary Sum Prop NO_SUPPLIER
```

The first three are auditable annotations.  The fourth is deliberately
unfillable; only `AssembledSumCert.inputs` supplies projections.

## 7. Finite prototype

The checker evaluates both exact formulas and retained-prime projections:

```text
inside:  C2=3, C5=5, C6=4, C4=7, l=11, chi.N=13
         Cm=5, C_in=169

outside: C1=8, CZ=4, C2=6, C3=5, r1=7, r2=11
         K=6, C_out=30, projected primes=(7,11)
```

It also pins the four source files and requires the exact proof-body formulas.
This verifies the finite specification, not the proposed Lean implementation.

## 8. Status

```text
minimal_interfaces=7
assembly_maps_specified=2
projection_laws=9
cost_owner_terms=7
specification_status=CLOSED_FINITE_SPEC
lean_implementation_status=OPEN
G1=OPEN_IMPLEMENTATION
completion_claim=NONE
```
