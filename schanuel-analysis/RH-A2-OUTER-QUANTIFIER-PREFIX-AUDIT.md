# RH A2 Outer Quantifier Prefix Audit

## 1. Scope and rule

This audit follows the A4 active source spine from the count branches through
`SumIn`/`SumOut`, `PointHV`, `VWin`, and `EveryCharacter`.  It records the
literal outer binder order.  It does not infer a stronger prefix from a proof
idea or from import reachability.

The governing rule is:

```text
forall character -> exists C
```

is not rewritten as

```text
exists C -> forall character
```

unless the active proof supplies a finite family or an independent uniform
bound from which the common witness is constructed.

Source tree: commit `7cbf7a0c32fca1badf05931879a37c3f8a2b03b4`.
The certificate pins 12 fixed files and their SHA-256 hashes.  No whole-tree
scan is required by the checker.

## 2. Canonical branch prefixes

The literal source interfaces are:

| Interface | Canonical prefix | Exact uniformity |
|---|---|---|
| `CountI` | `forall character, exists C,r1,r2, forall matching host` | character-local; host-uniform |
| `CountII/III/V/Vs/Z` | `forall character, exists C, forall matching host` | character-local; host-uniform |
| `CountIV` | `forall character,l,j, membership -> exists C, forall matching host` | character-and-component-local; host-uniform |
| `SumIn` | same component prefix as `CountIV` | character-and-component-local; host-uniform |
| `SumOut` | `forall character, exists C,r1,r2, forall matching host` | character-local; host-uniform |
| `PointHV` | `forall character,j-function, exists C,r1,r2, forall matching host` | character-and-j-local; component-aggregated; host-uniform |

The active producers return these propositions as written:

```text
count_i_of_printed_bound_k_kato_automorphy -> CountI
countII_and_countIII_of_printsH_of_sp4In   -> CountII and CountIII
count_v_of_printed_bound_k_reduced_unitary_lift -> CountV
countZ PropZ                               -> CountZ
```

`of_four_alt` passes them to `vwin_of_counts`, so these prefix constraints are
on the final A4 route.

## 3. Consumer DAG

```text
CountII + CountV + CountVs + CountIV
  -> SumIn

CountI + CountZ + CountII + CountIII
  -> SumOut

SumIn + SumOut
  -> PointHV -> ThmHV -> JointWin -> VWin

row -> vwin_of_row -> VWin
OpenLiteratureStatements + VWin -> EveryCharacter
```

`SumIn` chooses the `CountII/V/Vs` witnesses after fixing the character and
the `CountIV` witness after fixing the component `l,j`.  Its output exponent
contains `l * character.modulus`; it is not a character-global constant.

`SumOut` combines the four already character-local branches using a fixed
nested maximum and inherits the two primes from `CountI`.

## 4. The proved finite reordering

The one nontrivial component uniformization is in `point`:

1. Fix `character` and the whole component-index function `j`.
2. For each `l` in `Bchi(character)`, choose the `SumIn` witness `Cl(l)`.
3. Use the concrete provider `Bchi(character):Finset`.
4. Set `D = sum_l Cl(l)` and build the `PointHV` exponent from `D` and the
   `SumOut` exponent.

Thus the following local movement is proved:

```text
forall l in Bchi(character), exists Cl(l)
  -> exists D, forall l in Bchi(character), Cl(l) <= D
```

It does not cross the already fixed `character` or `j` binders.

The other finite combinations need no family theorem: `SumIn` uses a fixed
three-entry nested maximum and `SumOut` a fixed four-branch combination.

## 5. VWin and terminal threshold

The canonical terminal prefixes are:

```text
VWin = forall character psi, VWinAt psi 401

VWinAt psi Ct =
  forall eps, eps hypotheses ->
  forall exponent-function e, page condition ->
  exists J, J hypotheses and
  exists X0,
  forall X >= X0, forall q,d, WinPair ... ->
  exists Y, forall x in the terminal range, ...
```

Therefore `X0` is chosen after `psi`, `eps`, the universally supplied `e`,
and `J`, but before the
later window variables `X,q,d,Y,x`.  The active theorem
`vwin_of_row h : VWin` consumes `row h` before all internal VWin witnesses.
No source prefix here supports a single `X0` before every row and character.

`EveryCharacter` itself has the conclusion prefix
`forall modulus, character, s, ...`; it exports no common `C` or `X0`.

## 6. Concrete inversion edges

| Edge | Verdict | Reason |
|---|---|---|
| `forall character, exists branch C` to `exists C, forall character` | forbidden/unproved | no finite or uniformly bounded `PChar` provider |
| component-local `SumIn C` to fixed-character `PointHV C` | proved locally | `Bchi(character):Finset` and explicit finite sum |
| `exists C, forall host` to `forall host, exists C` | only a weakening | reversing back would lose the proved host-uniform witness |
| `row -> forall character -> exists X0` to `exists X0 -> forall row,character` | forbidden/unproved | row is consumed first; `X0` is internal to `VWinAt` |
| `forall character,eps,e -> exists X0` to `exists X0 -> forall character,eps,e` | forbidden/unproved | opposite of the canonical type |
| hidden cover/component fields to a common pre-cover constant | OPEN | the cover binders are not exposed; A4 field projection census is open |

## 7. Uniformity result

For branch `C`:

- before host: proved after the outer character/component data are fixed;
- before character: not supported by the prefix;
- before row: not supported by the active constructor order;
- before component: false at `CountIV`/`SumIn`, then proved locally at
  `PointHV` by the finite `Bchi(character)` aggregation;
- before cover: OPEN.

For `VWinAt X0`:

- before character: not supported by the prefix;
- before row: not supported by the active constructor order;
- before host/component/cover: these binders are not exposed at the VWin
  interface, so a cross-interface claim remains OPEN.

There is no active finite provider for all `PChar`, all rows, or all hidden
covers.  Absence of such a provider is not converted into an impossibility
theorem; it is recorded as an open uniformization obligation.

## 8. Machine artifacts and boundary

- `rh-outer-quantifier-prefix-a2.json`: canonical prefixes, dependency DAG,
  finite providers, and inversion edges.
- `computations/rh_outer_quantifier_prefix_audit.py`: fixed-file, streaming
  hash and source-anchor checker.

Final status:

```text
canonical_prefixes=PASS
dependency_dag=PASS
local_host_uniformity=PASS
finite_component_aggregation=PASS
global_character_constant=OPEN
global_row_constant=OPEN
cover_prefix=OPEN
A2_OVERALL=PARTIAL
completion_claim=NONE
```
