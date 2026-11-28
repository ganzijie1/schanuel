# RH I3 cohomology and local-condition cancellation: seven-asset package

Date: 2026-11-26

## 1. Status and claim discipline

I3 is not a theorem saying that every Selmer or obstruction group vanishes.
The source-visible mechanism proves a relative Euler identity and then
specializes its surviving boundary terms to a fixed weight defect.  Large
Selmer and obstruction dimensions may both remain; their common bulk cancels.

The six arithmetic suppliers are source-audited at their declared interfaces:

```text
lf : LocalFiniteness
lt : LocalTateDuality
le : LocalEulerChar
gf : GlobalFiniteness
ge : GlobalEulerChar
pt : PoitouTateNormalised
```

Exact compiled dependency/axiom closure and the all-declaration audit below
generic algebraic-closure, Krull-topology, long-exact-sequence, Shapiro and
cohomological-dimension leaves remain unavailable.  Import closure is not
used as an active proof slice.

## 2. Asset 1: causal supplier--consumer graph

The actual source graph is:

```text
LocfinHolds.locfin_holds --------------------------- lf
ExistsMulEquiv.localTateDuality -------------------- lt
LoceulerHolds.loceuler_holds ----------------------- le
GlobalFiniteness.globalFiniteness ------------------ gf
GlobalEulerCharOfLemmaX.globalEulerChar_full -------- ge
PoitouTateNormalisedHolds.poitouTateNormalised_holds  pt
                          | literature/LitCoh assembly
                          v
                     hN.coh.{lf,lt,le,gf,ge,pt}
                          |
                          v
countV_of_finiteness_duality_euler_host
                          |
                          v
                     hostFrame_count
                          |
                          v
                        hc_count
                          |
                          v
selmerComplex_finite_and_euler_characteristic
                          |
                          v
relative Euler budget -> fixed defect -> relation budget -> CountV
```

The dense-threshold call site is explicit in `LinkedUnlE.lean`: it passes all
six `hN.coh` fields to
`countV_of_finiteness_duality_euler_host`.  That theorem passes them to
`hostFrame_count`; `hc_count` consumes the exact-cone theorem.  Record
projection is transport, not evidence that the supplier proof body is open or
closed.  The six named constructors above are the supplier evidence.

## 3. Asset 2: object normalization

For every matrix weight `j`, the objects must remain in one frame:

```text
gbar(j)       residual global adjoint weight representation
gloc(j,v)     its restriction at v
ZL(j,v)       local-condition cocycles inside local Z1
Selmer(j)     (global Z1 satisfying all ZL conditions) / global B1
Ob(j)         framed relative Z2 pairs / framed coboundaries
```

`Ob(j)` is not bare global `H2`: it remembers a global multiplication defect
and local comparison cochains simultaneously.  The local conditions are put
inside the deformation complex before taking cohomology.  The six arithmetic
predicates are instantiated for the same coefficient exponent, field,
restricted ramification set, local places and dual convention.  Changing any
one of these silently invalidates the Euler cancellation.

## 4. Asset 3: cohomological and numerical budget

The exact six-term mapping-cone ledger yields

```text
dim Selmer(j) - dim Ob(j)
  = dim H1_global(j) - dim H2_global(j)
    + sum_v (dim H2_v(j) - dim Z1_v(j) + dim ZL(j,v)).
```

Each supplier has a distinct budget role:

| supplier | budget role |
|---|---|
| `lf` | makes local cohomology dimensions finite |
| `lt` | identifies local dual terms and controls local `H2` |
| `le` | converts local cochain terms to Euler corrections |
| `gf` | makes global `H1/H2` dimensions finite |
| `ge` | evaluates the global alternating term |
| `pt` | supplies the terminal global-to-local lifting/surjectivity |

Local-condition cancellation is branch-specific:

```text
tame places              inflation/restriction cancels the local correction;
distinguished, j < 0     ZL = B1;
distinguished, j > 0     ZL = Z1 and local H2 = 0;
distinguished, j = 0     inertia and conjugation invariants give a finite table.
```

After inserting the three-dimensional adjoint weight calculation, only

```text
defect(-1) = -1,
defect(1)  =  1,
defect(2)  =  1,
defect(j)  =  0 otherwise
```

survives.  This is a relative defect, not separate bounds for `Selmer(j)` and
`Ob(j)`.  Downstream, Selmer supplies tangent variables while obstruction
supplies relations; the common dimension cancels before the outer exponent is
chosen.

## 5. Asset 4: reusable migration interface

A transferable implementation should expose four records:

```text
LocalConditionSubcomplex
  (global/local restriction, ZL inclusion, gauge stability)

FramedObstructionPair
  (global Z2 defect, local comparison cochains, framed coboundaries)

SixTermConeCertificate
  (maps, kernel=image witnesses, terminal surjectivity, finiteness)

DefectTable
  (finite weight support, tame cancellation, exceptional-place tables,
   archimedean involution contribution)
```

The migration sequence is: normalize the representations and duals; define
local conditions as subcomplexes; prove the exact cone; cancel bulk; only then
evaluate a finite defect table.  A target problem may reuse the cone pattern
without inheriting the unitary-rank-three defect values.

## 6. Asset 5: failure certificates

The following conditions reject a purported transfer:

1. A record projection is presented as the proof of its field.
2. The three-field open-literature record is confused with the constructed
   six-field cohomology record.
3. The proposition-only AbelianVariety Poitou--Tate file is cited as the
   proof supplier instead of the WeilBound normalized construction.
4. `Ob` is replaced by bare global `H2`, losing the local comparison defect.
5. `ZL` is imposed after cohomology or is not stable under gauge/restriction.
6. Terminal Poitou--Tate surjectivity is missing; a dual-Selmer correction is
   then required and the displayed defect table is false.
7. Finiteness is omitted, so dimensions/cardinality cancellation is illegal.
8. The coefficient exponent, dual twist, place set or local/global group is
   changed between suppliers.
9. The fixed rank-three weight table is extrapolated to growing rank or a
   growing exceptional-place set.
10. An import closure or a same-named statement theorem is treated as the
    active proof-term slice.

The checker emits omission certificates for each of the six suppliers and a
specific terminal-surjectivity residual.

## 7. Asset 6: applicability boundary

The mapping-cone cancellation, framed obstruction object and exact Euler
ledger are broadly reusable.  The following are problem-specific:

- the unitary rank-three weight decomposition `Gb(j)`;
- the selected tame and distinguished local normal forms;
- the Gaussian/CM host and its local vanishing package;
- the fixed exceptional-place and complex-conjugation tables;
- the six arithmetic supplier implementations.

The method remains useful when Selmer groups grow, provided tangent and
obstruction bulk enter the same exact cone.  It does not imply rigidity,
unique lifting or absolute Selmer vanishing without additional hypotheses.

## 8. Asset 7: formalization and low-memory tool boundary

`computations/rh_i3_seven_asset_audit.py` checks:

- the six supplier declarations and their distinct files;
- the `countV -> hostFrame_count -> hc_count -> cone` source direction;
- the exact relative Euler coefficient ledger;
- the finite defect support;
- failure on omission of every supplier and on loss of terminal surjectivity;
- the registry and gap-matrix claims.

It does not compile Lean, infer transitive `.olean` edges, or claim an axiom
slice.  The source proof routes are reconciled at their declared interfaces;
compiled reconciliation and deep generic foundational leaves remain explicit
gaps.

