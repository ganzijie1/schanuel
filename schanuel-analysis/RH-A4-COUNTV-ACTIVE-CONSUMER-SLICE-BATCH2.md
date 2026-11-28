# RH A4 CountV Active Consumer Slice, Batch 2

## 1. Purpose and evidence rule

This batch expands the `CountV` frontier already proved active by A4.  Its
specific purpose is to give the SELM crosswalk a concrete consumer side from
the final VWin route down to the Selmer/obstruction complex.

Only direct proof-body use is credited.  A same-named module, a record
constructor, or an import does not receive theorem credit: import reachability is not an active edge.

The certificate pins 19 source files at commit
`7cbf7a0c32fca1badf05931879a37c3f8a2b03b4` and records their SHA-256 hashes.

## 2. Active CountV spine

The direct route is:

```text
vwin_of_hypotheses_H_E_alt
  -> count_v_of_printed_bound_k_reduced_unitary_lift
  -> countV_of_finiteness_duality_euler_host
  -> abstract_count
  -> final CountV inequality
```

The concrete CountV theorem creates a host frame, obtains local vanishing,
and calls `abstract_count`.  At the `F.Count` argument position it passes the
actual theorem `hostFrame_count`; this is not inferred from matching types.

After `abstract_count` returns one shared `V`, the concrete theorem calls
`vlen_le` and uses the same `V` in the trace-valuation inequality.  Thus the
Selmer/cotangent output is consumed by the final CountV bound rather than
ending at an unused intermediate record.

## 3. The F.Count and Selmer route

The consumer chain is direct:

```text
abstract_count requires F.Count
  <- hostFrame_count
  <- hc_count
  <- selmerComplex_finite_and_euler_characteristic
```

Equivalently in consumer-to-supplier notation:

```text
hostFrame_count -> hc_count -> selmerComplex_finite_and_euler_characteristic
```

`hc_count` is a private helper inside `HostCount.lean`.  It consumes:

- the graded-piece and complex-conjugation rank calculation;
- global and local H1/H2 finiteness and Euler ranks;
- local tame-place cancellation;
- the global H2 lifting statement;
- the generic Selmer-complex Euler identity.

It then specializes the generic identity to

```text
finrank(selmerCohomologyQuotient j) - finrank(Ob j)
  = Frame.defect j.
```

`hostFrame_count` supplies the arithmetic hypotheses using
`global_euler_characteristic_rationals_odd_prime`,
`local_euler_characteristic_rationals`, and
`global_cohomology_finite_set`.

## 4. Six-term consumer

`selmerComplex_finite_and_euler_characteristic` directly uses the private
helpers `cone` and `quot`.  Its visible inputs include:

- continuity and the coefficient action;
- finiteness of the graded piece;
- `B1 <= ZL` at every local place;
- finite global and local H1/H2;
- a global H2 cocycle lifting every local tuple modulo B2.

Its conclusion simultaneously provides finiteness of
`F.selmerCohomologyQuotient j`, finiteness of `F.Ob j`, and the rank identity.
The proof explicitly unfolds/uses `selmerCocycles`, framed two-cocycles and
framed two-coboundaries in the mapping-cone construction.

## 5. Relation and coordinate consumer branch

The sibling branch inside `abstract_count` is also direct:

```text
F.Count
  -> exists_relations
  -> Abs.coord_count
  -> shared V
  -> vlen_le and final CountV arithmetic
```

`exists_relations` uses the obstruction rank from `F.Count` as the size of
the weighted relation family.  `Abs.coord_count` consumes those relations and
returns the coordinate family and the single cotangent/valuation budget `V`.
This is the precise point where SELM-style dimensions become CountV data.

## 6. Constructor and import separation

The `Frame` destructuring in `hostFrame_count` and the `IsHostFrame` record
boundary are classified `constructor_only`.  Their fields can support actual
edges only where a proof body projects and consumes them; the constructor
itself proves no Euler or Selmer theorem.

Two tempting same-name/import paths are rejected:

- `UnitaryThreeDeformations/CountVOf.lean` imports the required modules and
  contains private arithmetic helpers, but it exports no
  `countV_of_finiteness_duality_euler_host` theorem.  The active theorem is in
  `DenseThresholdCases/CountVOf.lean`.
- `HeightAndVanishing/FinalU.lean` broadly imports `CountVOf`, but its import
  does not occur as a proof-body edge in the active CountV producer.

`CountVs` is a distinct sibling branch used by `SumIn`; it is not substituted
for the `CountV` root audited here.

## 7. SELM consumer-side crosswalk

| SELM-side concept | Lean consumer object | First active consumer |
|---|---|---|
| Selmer H1 quotient | `F.selmerCohomologyQuotient j` | `hc_count` through `F.Count` |
| framed obstruction H2 quotient | `F.Ob j` | `hc_count`, then `exists_relations` |
| six-term exactness | private `cone` helper | `selmerComplex_finite_and_euler_characteristic` |
| arithmetic Euler specialization | global/local Euler theorems | `hostFrame_count`/`hc_count` |
| obstruction-to-relation bound | `exists_relations` | `abstract_count` |
| shared cotangent budget | `Abs.coord_count` output `V` | concrete CountV theorem and `vlen_le` |

This table identifies consumers only.  It does not assert that an external
SELM artifact is definitionally the same object; that requires its own
same-object crosswalk.

## 8. Open boundary

Three obligations remain open:

1. `hc_count`, `cone`, and `quot` are private helpers.  Their direct source
   calls are fixed, but a separate per-declaration external compiled join is
   unavailable.
2. The full transitive compiled and axiom closure below the exact sequence and
   arithmetic cohomology suppliers is not reconstructed in this batch.
3. The complete `Frame`/`IsHostFrame` field projection census remains open.

Therefore the checker passing means the direct source route and
classification boundary are internally consistent.  It is not a completion
claim.

```text
source_direct_slice=PASS
selm_consumer_side=PASS
private_helper_compiled_join=OPEN
deep_compiled_axiom_closure=OPEN
field_projection_census=OPEN
BATCH2_OVERALL=PARTIAL
completion_claim=NONE
```
