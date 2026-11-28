# RH III1 Selmer--obstruction family counting: seven-asset package

Date: 2026-11-26

## 1. Status, scope and separation from I3

III1 is not another proof of the six-supplier Poitou--Tate/Euler identity.  I3
ends with the imported certificate

```text
dim Selmer(j) - dim Ob(j) = defect(j),
defect(-1)=-1, defect(1)=defect(2)=1, defect(j)=0 otherwise.
```

III1 starts there and follows the certificate into a concrete consumer:
framed deformation coordinates, a constructive relation bound, a weighted
presentation, one cotangent-length budget, a family of characteristic-zero
points, and finally `CountV`.  Rechecking the six I3 suppliers would obscure
the new mechanism and is deliberately outside this package.

The source-level semantic chain is reconciled.  A compiled transitive
dependency closure and complete axiom slice are not available, so this is not
reported as an end-to-end compiled proof certificate.

## 2. Asset 1 and graph A: causal supplier--consumer graph

```text
I3 defect certificate (`F.Count`)
       |
       v
Selmer dimensions bound the weighted variables of an adapted presentation
       |
       v
`exists_relations`: at most dim Ob(j) relations of weight j
       |
       v
weighted presentation + fixed defect window {-2,-1,0,1,2}
       |
       v
`Abs.coord_count`: finitely many orbit-distinct characteristic-zero points
       |                         |
       |                         `-- one V bounds the trace-separator valuations
       `-- the same V bounds every injected Sha/cotangent module
       |
       v
`abstract_count`
       |
       v
`countV_of_finiteness_duality_euler_host`
       |
       v
`count_v_of_printed_bound_k_reduced_unitary_lift` -> `CountV`
```

The load-bearing direct calls occur in source: `abstract_count` invokes
`exists_relations` and `Abs.coord_count`; the dense `CountVOf` theorem invokes
`abstract_count`, obtains a single `V`, applies `vlen_le` to it, and combines
that length bound with the valuation bound.  `LinkedUnlE.lean` supplies the
actual printed-input consumer, including `hostNumberUE_alt` and
`numberU3U_of_prints`.

## 3. Asset 2 and graph B: framed object-normalization graph

```text
global residual representation `F.gbar j`
  |-- global Selmer cocycles with every local condition `F.ZL j v`
  `-- global 2-cocycle
          + local comparison 1-cochains
          modulo
        global coboundary + locally admissible corrections
                              |
                              v
                           `F.Ob j`

marked universal framed deformation `(g1,u)`
  -> adapted minimal weighted power-series presentation `W`
  -> kernel ideal split by weights
  -> selected algebra maps modulo the one-dimensional torus orbit
  -> characteristic-zero representations modulo `MatIso`
```

The word *framed* is structural.  `framedTwoCocycles` is the compatibility
fiber product of a global 2-cocycle with local 1-cochains;
`framedTwoCoboundaries` combines global coboundaries with the selected local
conditions.  Their quotient is `Ob`.  Marking and minimal weighted
coordinates remove the residual conjugation/gauge ambiguity needed by the
universality argument.  An unframed `H2` dimension is not a substitute.

## 4. Asset 3 and graph C: constructive relation and shared-budget graph

For every weight `j`, `exists_relations` returns exactly an indexed family

```text
Fin(finrank(F.Ob j)) -> weight-j power series
```

whose union spans the complete kernel ideal.  The bound is constructive.  If
a small extension kernel were larger than `|k|^dim Ob(j)`, the proof obtains a
noninjective obstruction functional, factors it through a graded small
extension, solves all local lifting branches, corrects the global cocycle,
and produces a thicker admissible deformation.  Universality gives a
section; minimality of the weighted coordinates then forces the map that was
constructed noninjectively to be injective, a contradiction.

The local branches are not interchangeable:

- the distinguished tame place uses the graded unitary local lift;
- the remaining bad places use the `d` branch;
- unrestricted places use the `u` branch.

After this relation bound, the common Selmer/obstruction bulk cancels:

```text
variables(j) >= dim Selmer(j)
relations(j) <= dim Ob(j)
variables(j) - relations(j) is controlled by defect(j).
```

Only the fixed weights `-2,-1,0,1,2` remain in the weighted geometry.  This
is the reason a family-independent counting shape exists; it is not an
absolute uniform bound on either Selmer or obstruction dimensions.

The second cancellation is budgetary.  `Abs.coord_count` returns one number
`V` satisfying both

```text
length(M) <= V
V <= 2 * e(O) * sum_i valuation(trace(r_i)-trace(r_Eis)).
```

Using separate unrelated witnesses for these two inequalities would break
the `CountV` consumer.  At family level, `HostNumber_s` chooses `C` after the
fixed CM field `K` but before all host data.  The `CountV` theorem returns
`C+1`; the extra power absorbs the elementary factor introduced when the
shared valuation budget is converted into the final length estimate.

## 5. Asset 4: reusable interfaces

```text
FramedDefectCertificate
  selmer        : Weight -> FiniteDimensionalSpace
  obstruction   : Weight -> FiniteDimensionalSpace
  defect        : Weight -> Int
  eulerIdentity : dim(selmer j) - dim(obstruction j) = defect j

ConstructiveRelationBound
  presentation  : MinimalFramedWeightedPresentation
  relations     : (j : Weight) -> Fin(dim(obstruction j)) -> Equation j
  spansKernel   : kernel(presentation) = span(all relations)

OneCotangentBudget
  V             : Nat
  moduleBound   : every admissible injected module has length <= V
  pointBound    : V <= separator valuation sum

FamilyUniformExponent
  exponent      : chosen before host data
  hostEstimate  : every matching host satisfies the same exponent
  consumerShift : final exponent = exponent + fixed overhead
```

These four interfaces expose the genuine reusable pattern: a framed Euler
certificate controls the difference of two large spaces; obstruction
functionals must be realized by actual square-zero lift problems; and one
shared cotangent witness must survive into the arithmetic family estimate.

## 6. Asset 5: failure certificates

Reject a purported transfer if any of the following occurs:

1. It claims an absolute uniform Selmer bound from `Selmer-Ob=defect`.
2. It replaces the framed obstruction quotient by bare global `H2`.
3. It uses a dimension-counting functional without realizing a small
   extension and an actual lifted deformation.
4. It constructs a square-zero quotient but never derives the conflicting
   injectivity from universality and minimal coordinates.
5. It silently merges the three local lifting branches.
6. It drops the marking or fails to quotient the torus/conjugation gauge.
7. It bounds module length and point valuations by unrelated numbers.
8. It chooses the family exponent after seeing the host.
9. It assumes weights outside the fixed defect window contribute nothing
   without the weighted support proof.
10. It repeats I3's supplier ledger and calls that a III1 consumer audit.
11. It reports source imports as a compiled dependency or axiom closure.

## 7. Asset 6: applicability boundary

Reusable components are the framed mapping-cone obstruction, the
functional-to-square-zero-lift contradiction, bulk cancellation against a
finite defect profile, orbit-normalized point selection, and the single
cotangent budget.

Proof-specific components are the unitary rank-three weights, the particular
local conditions `ZL`, the tame/`d`/`u` local lift trichotomy, the Eisenstein
trace separator, `TypeI`, `BPrime_s`, the Gaussian CM field, and the final
arithmetic conversion giving the `+1` exponent shift.  A new application
must rebuild those objects even if it reuses the four interfaces above.

## 8. Asset 7: formalization and low-memory tool boundary

`computations/rh_iii1_seven_asset_audit.py` checks:

- the framed definitions of Selmer, obstruction and the fixed defect;
- the direct source edges through `exists_relations`, `Abs.coord_count`,
  `abstract_count` and the concrete `CountV` consumer;
- the three local lifting branches and the contradiction's universality and
  injectivity anchors;
- finite bulk-cancellation models for every defect value;
- the quantifier order in `HostNumber_s` and the final `C+1` shift;
- registry and gap-matrix wording that keeps compiled closure open.

It does not launch Lean, build `.olean` files, or recompute I3's six-supplier
certificate.  Those exclusions keep the audit low-memory and preserve the
distinction between semantic source reconciliation and compiled closure.
