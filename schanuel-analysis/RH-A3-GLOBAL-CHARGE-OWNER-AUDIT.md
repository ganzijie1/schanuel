# RH A3 GlobalChargeOwnerAudit

Date: 2026-11-26

## 0. Result

This audit joins the existing branch ledgers to the A4 active source slice. It
does not infer a consumer from a theorem name, an import, or a numerically equal
constant.

```text
charge rows                         24
exact identities charged            0
exact zero-cost rows                 5
locally verified active rows         1
open rows                           18
orphan rows                         17
terminal-omission rows              17
proven duplicate rows                0
prevented duplicate-route candidates 1
global charge ownership           OPEN
completion claim                  false
```

The simultaneous auxiliary-prime cost is locally joined through the A4
Count/Sum frontier. A follow-up same-object crosswalk also closes the Selmer
relative-defect source chain through the actual A4 `CountV` consumer. The
Selmer row remains globally open only because its compiled, semantic and exact
axiom columns are unavailable.

## 1. Join rule

A charge can be merged only on the triple

```text
(same object certificate, same typed origin, same active consumer).
```

The rules are:

1. exact identities cost zero;
2. equal numerical values do not identify charges;
3. a local provider without an A4 active consumer is an orphan and remains
   `OPEN`;
4. an active branch name without a same-object certificate remains `OPEN`;
5. a terminal estimate not bound to the actual A4/final consumer is a terminal
   omission;
6. an alternate route is not a second owner.

A4 itself is a minimal direct source slice with an aggregate
`CountI/CountII/CountIII/CountV/CountZ` frontier. It explicitly does not claim
the full internal branch graph. This limitation is preserved here.

## 2. Global owner table

| Charge ID | Provider | Unique owner | Local consumer | A4 activity | Result |
|---|---|---|---|---|---|
| `LAND-TWO-TAIL-GROWTH` | global growth + gamma concentration | I1 Landau tail budget | one-sided window contradiction | no VWin edge | `OPEN orphan/terminal` |
| `LAND-INSIDE-FACTOR-TWO` | `g<=R`, `R>=0` | I1 inside-window algebra | weighted window integral | no VWin edge | `OPEN orphan/terminal` |
| `FOUR-COLOR-HALF-TWO` | `|G|/|PhiSet|=2` | colour/CM-half normalization | `colour_sum` | no A4 branch edge | `OPEN orphan/terminal` |
| `FOUR-INERT-LOCAL-TWO` | unramified orthogonality | inert local coefficient | `ounram -> lunram` | no A4 branch edge | `OPEN orphan/terminal` |
| `FOUR-RAMIFIED-INERTIA-TWO` | `inertia_d={0,sgc0}` | ramified inertia cardinality | `cardI -> ld` | no A4 branch edge | `OPEN orphan/terminal` |
| `FOUR-THICKSET-HALF` | `delta2(T2)/2` | thick-set normalization | `CharacterBalanceMoves.core` | no A4 branch edge | `OPEN orphan/terminal` |
| `FOUR-ANALYTIC-2B-X` | analytic comparison | error summation | `2|TT|mb/x` | no A4 branch edge | `OPEN orphan/terminal` |
| `FOUR-EXACT-CUTOFF` | `sum_cut` | exact interval replacement | finite sum | local only | `cost=0` |
| `SELM-EXACT-CONE-EULER` | framed six-term cone | `hc_count` exact-cone layer | relative Euler budget | local only | `cost=0` |
| `SELM-RELATIVE-DEFECT` | `lf/lt/le/gf/ge/pt` | post-cancellation Euler budget | relation budget -> actual `CountV` | source same-object matched | `OPEN compiled/semantic/axiom` |
| `AUX-TWO-PRIME-LOG` | simultaneous `r1,r2` selector | `U3.countI` absorb step | `caseI -> CountI -> sumOut` | frontier and `sumOut` matched | `VERIFIED local-active` |
| `THETA-BAD-PLACE-UNION` | old + ramified + exceptional places | theta/base-change layer | `SplitBad`/unramified | no A4 projection edge | `OPEN orphan/terminal` |
| `THETA-DEGREE-COMPOSITION` | degree composition | induction transition | next recursive layer | local only | `cost=0` |
| `TRACE-SCALE-DUS-DSTAR` | scale-window bound | `LinkS_at` aggregation | frame scale | no A4 object key | `OPEN orphan/terminal` |
| `TRACE-EQUAL-WORD-PAIR` | equal-word PSD pair | pair-degree/`duC` layer | frame off-diagonal | no A4 object key | `OPEN orphan/terminal` |
| `TRACE-FRAME-ENERGY` | `EnergyFin -> energy_prod -> norm_eq` | energy normalization | frame defect | no II2/III2/A4 bridge | `OPEN orphan/terminal` |
| `TRACE-LOCAL-DENSITY` | product-one Euler normalization | density rescaling | total mass | no A4 measure key | `OPEN orphan/terminal` |
| `TRACE-LOOP-RANK-THRESHOLD` | loop/rank suppliers | `max/sC'/sCl` | common threshold | active family unbound | `OPEN orphan/terminal` |
| `DET-FINITE-RELATIVE-INDEX` | saturated inclusion | finite determinant ledger | slope/covolume | no common chain line | `OPEN orphan/terminal` |
| `DET-INFINITE-GRAM-LOSS` | paired-place quotient determinant | archimedean determinant ledger | slope/covolume | no paired metric join | `OPEN orphan/terminal` |
| `DET-LOCAL-SMITH-GRAM-IDENTITY` | primitive exterior/Gram identity | same local matrix | determinant comparison | local only | `cost=0` |
| `COVER-DESCENT-ENERGY` | jointly injective maps | joint-descent amortization | covolume -> L3 | cross-cover certificate absent | `OPEN orphan/terminal` |
| `COVER-SINGLE-LEVEL-VOLUME` | `Proport/EqVolume` | one-cover normalization | single-family assembler | local only | `cost=0` |
| `COVER-CHAIN-ACCUMULATION` | required chain certificate | unassigned | actual L3/final RH | terminal binding absent | `OPEN orphan/terminal` |

## 3. Exact identities

Five local identities are explicitly zero-cost:

- the Fourier cutoff replacement `sum_cut`;
- the framed mapping-cone Euler identity;
- theta/base-change degree composition;
- the local primitive Smith--Gram/exterior identity;
- one-cover volume/degree identities.

Zero cost does not mean globally joined. It means the identity itself creates no
new error term. Its surrounding metric, object and consumer bridges are audited
separately.

## 4. Duplicate audit

No duplicated charge is proved in the current ledgers. Four hazards are kept
explicit:

1. **Prevented alternate-route duplicate.** The old
   `HV.countI : CorG -> CountI` route is not the active
   `PropGK -> U3.corGK -> U3.countI` route. It receives no ownership.
2. **Factor-two collision.** The Landau factor and five Fourier factors have
   different typed origins and consumers. Numerical equality is not a merge.
3. **Frame/Gram/cover collision.** II4 trace-frame energy, determinant Gram
   loss and III2 descent energy lack an object bridge and remain separate.
4. **Denominator recharge risk.** Finite index and paired Gram belong to one
   intended determinant line, but the common chain certificate is absent. The
   audit forbids charging the denominator again after Gram comparison while
   keeping the global row open.

## 5. Orphans and terminal omissions

The 17 orphan rows are not claims that the local mathematics is unused. They
mean that the current A4 artifact does not contain a charge-to-active-consumer
edge with the required object key. In particular:

- I1 stops before a unified `VWinAt/VWin` consumer certificate;
- I2 names local consumers but no Count/Sum edge appears in A4;
- theta bad-place transport lacks an A4 record-projection census;
- II4 providers lack the populated family/row/word/measure key at the A4 edge;
- determinant and cover rows lack one cross-cover determinant line;
- `ChainCompositionCertificate` is not bound to the actual L3/final consumer.

These are terminal omissions until a later artifact supplies the missing edge;
they cannot be closed by reusing a similarly named theorem or another version.

## 6. Machine artifacts

```text
computations/rh_global_charge_owner_audit_a3.json
computations/rh_global_charge_owner_audit.py
```

Run:

```text
python computations/rh_global_charge_owner_audit.py
```

The checker verifies evidence hashes, the fixed A4 commit and frontier nodes,
all required charge columns, category coverage, unique IDs, zero cost for exact
identities, mandatory openness for missing consumers/object certificates, and
the reported duplicate/orphan/terminal counts.

## 7. Exit condition

A3 may close only when every non-exact row has one provider, one owner, a
same-object certificate and an A4-active consumer, every terminal input is
bound, and the checker reports no orphan or duplicate. Current status is
`OPEN`; this document makes no RH completion claim.
