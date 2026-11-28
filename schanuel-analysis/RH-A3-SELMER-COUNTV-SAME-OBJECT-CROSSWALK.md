# RH A3 Selmer-to-CountV same-object crosswalk

Date: 2026-11-26

## 0. Result

The source-level same-object crosswalk is closed. No coefficient, field/place,
dual, local-condition, host/character, normalization or charge drift was found
between the framed six-term cone and the actual A4 `CountV` consumer.

```text
source same-object crosswalk   CLOSED
A4 actual CountV consumer      SOURCE_MATCHED
source drift                   NONE_FOUND
charge uniqueness              CLOSED_AT_SOURCE
compiled column                OPEN
semantic column                OPEN
exact axiom column             OPEN
overall                        OPEN
completion claim               false
```

This is a source theorem-chain result. It does not borrow a compiled edge,
semantic row or axiom set from another declaration or version.

## 1. Exact source chain

```text
hN.coh.{lf,lt,le,gf,ge,pt}
  -> countV_of_finiteness_duality_euler_host
  -> hostFrame_count
  -> hc_count
  -> selmerComplex_finite_and_euler_characteristic
  -> Frame.Count
  -> abstract_count
  -> CountV
  -> count_v_of_printed_bound_k_reduced_unitary_lift
  -> vwin_of_hypotheses_H_E_alt
  -> Core.of_four_alt (argument h5 : CountV)
  -> vwin_of_counts
```

The A4 artifact pins `WindowBoundOfLiteratureLevel.lean` and `HVCore.lean`,
records `vwin_of_hypotheses_H_E_alt`, `vwin_of_counts`, and the aggregate
Count frontier, and classifies the route as an actual consequence. The exact
source body now identifies which CountV supplier fills `h5`.

## 2. Field crosswalk

| Field | Cone / `hc_count` object | Active CountV object | Result |
|---|---|---|---|
| coefficient ring | generic local ring `O`; scalar `ResidueField O` | `O := c.O`; scalar `ResidueField c.O` | match |
| base field | generic global/local groups | `Q`, algebraic closure `Omega` | match |
| places | index `iota`, local groups `F.D v` | `S={v : v divides l*N}`, `A v`, `D v=Dec(A v)` | match |
| global group | `Gamma` in the frame | `Gam Omega S` | match |
| representation | `F.gbar j`; local restriction `F.gloc j v` | `gRep F.eta F.Psibar j` on the same `Gb(ResidueField c.O,j)` | match |
| weight | one integer `j` throughout the cone | `Frame.Count` quantifies the same `j`; CountV consumes all `j` | match |
| local condition | `F.ZL j v` before cohomology | the same distinguished/tame table in `hc_count` | match |
| host character | frame characters `eta,Psi` | same active `h,chi,c,e,psi`; `HostData` keeps `psi` and `h.o` | match |
| normalization | integer finrank difference over the residue field | same `Frame.defect j` and weight grading | match |

### Coefficient and field/place identity

`CountV` quantifies `Omega,l,c,e,psi`. The proof calls
`hostData_of_host h c e ... psi` and then exactly once calls
`exists_hostFrame Omega c e psi`. The resulting frame is

```text
F : Frame c.O (G Q Omega) (Gam Omega S) S
```

with `pi=toGS`, `D v=Dec(A v)`, `I v=Ine(A v)`, and
`S` the places over `l*N`. `hostFrame_count` receives that same `F`; neither
the coefficient ring nor the place family is reconstructed downstream.

### Host and character identity

The outer consumer has `h.chi=chi` and `psi in h.X c e`. `HostData` retains
the same `psi`, exponent `e`, and `o1=h.o`. `exists_hostFrame` defines `F.Psi`
from the `l`-adic character to exponent `e` multiplied by the same `psi`
pulled through `mu_N`. There is no replacement character at the cone layer.

## 3. Dual twist audit

Local Tate duality is universally quantified over the same base field, prime,
coefficient exponent, module, place and representation. The terminal
Poitou--Tate provider is instantiated in `global_cohomology_finite_set` at

```text
Q, Omega, l, r=1, S, A, rho=F.gbar j.
```

That proof constructs a cyclotomic lift and uses `twDual` internally to prove
surjectivity. Its returned object is nevertheless

```text
forall local kappa in Z2(F.gloc j v),
  exists z in Z2(F.gbar j), ...
```

which is precisely the `hs` argument consumed by the six-term cone. Thus the
dual twist is discharged inside the provider and does not drift into a
different downstream representation.

## 4. Local conditions and normalization

The frame defines

```text
ZL(j,v) <= Z1(F.gloc j v),
SelmerCocycles(j) = Z1(F.gbar j) intersect all res1^-1 ZL(j,v),
Ob(j) = framedTwoCocycles(j) / framedTwoCoboundaries(j).
```

The six-term cone proves the exact rank identity. `hc_count` then evaluates the
same local table:

- tame places cancel by the unramified condition;
- at the distinguished place, negative `j` gives `ZL=B1`;
- positive `j` gives `ZL=Z1` with local `H2` vanishing;
- `j=0` uses inertia and conjugation invariants.

It obtains the same fixed defect

```text
defect(-1)=-1; defect(1)=1; defect(2)=1; otherwise 0.
```

No rank, place count, or scalar-field normalization is changed before
`Frame.Count` reaches `abstract_count`.

## 5. Charge ownership

The cone identity is exact and costs zero. `hc_count` owns the finite defect
table and packages it as `F.Count`.

`F.Count` is reused in two compatible ways inside `abstract_count`:

1. `exists_relations` uses `finrank(F.Ob j)` to construct exactly that many
   relation generators;
2. `hcard` rewrites the same Count equality to obtain

```text
finrank(F.Ob j) + defect(j)
  <= card {i | W.wt i = j}.
```

The nonzero defect appears only in the second step. Reuse of the same
certificate is not a second additive charge. The later `C+1` in the CountV
proof comes from the final arithmetic conversion of `V`, `E`, the logarithmic
sum and the `VLe` target; it is not another Selmer-defect term.

## 6. A4 actual consumer

`WindowBoundOfLiteratureLevel.lean` constructs the active CountV by calling
`count_v_of_printed_bound_k_reduced_unitary_lift`. In the same proof body it
passes that result as the final argument to `Core.of_four_alt`. The latter has
the explicit parameter

```text
h5 : CountV
```

and passes `h5` unchanged to `vwin_of_counts`. This closes the source edge from
the Selmer defect package to the actual A4 CountV consumer, not merely to a
same-named theorem.

## 7. Remaining OPEN columns

| Column | Status | Reason |
|---|---|---|
| source same-object | closed | all nine rows match on pinned source files |
| A4 actual consumer | source matched | exact `h5` call site identified |
| compiled | open | no per-declaration compiled edge join for this internal chain |
| semantic | open | no independent normalized semantic row for `hc_count/hostFrame_count/CountV` |
| exact axiom set | open | intermediate exact axiom sets are unavailable |

Therefore the A3 Selmer row is upgraded from `OPEN same-object crosswalk` to
`OPEN compiled/semantic/axiom`. It is not globally closed.

## 8. Machine artifacts

```text
computations/rh_selmer_countv_same_object_crosswalk.json
computations/rh_selmer_countv_same_object_crosswalk.py
```

The checker pins all source hashes and the repository commit, verifies the A4
frontier nodes, checks the exact source anchors for every field, and requires
all compiled/semantic columns to remain open.
