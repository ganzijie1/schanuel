# RH I2 theorem-specific compiled-slice status

## Scope and result

This note narrows the open compiled-reconciliation item for
`Deduction.ch_balance`.  It uses only the released compressed node/module
indexes and a static read of the already located Lean sources.  It does not
run a full build and does not infer dependency edges that are absent from the
downloaded data.

The current result has three levels.

1. **Compiled membership is confirmed.**  `Deduction.ch_balance` is node
   `1478030` in compiled module `13370`,
   `Development.AutomorphicArithmetic.DedekindLFunctions.LandauTheorems.ChBalance`.
   Twenty named declarations on its visible source chain are also present in
   the compiled node index.
2. **A small direct source candidate is identified.**  The visible proof uses
   a finite Fourier/local-arithmetic chain much smaller than the 883
   declarations in the 54-module import ledger.  This is a direct named
   candidate set, not a transitive proof-term slice and not a minimality proof.
3. **Exact constant and axiom slices remain open.**  The downloaded release
   omitted the 128.6 MB edge table.  `graph-nodes.tsv.gz` records only
   `node-id / kind / module-id / name`; it cannot recover parent-child proof
   dependencies.  A local Lean `v4.33.1` executable and the source tree are
   present, but the cached build contains only three unrelated `olean` files
   and no compiled `ChBalance` environment.  Thus `#print axioms
   Deduction.ch_balance` and environment traversal first require rebuilding
   the large recursive import closure; that rebuild has not been run under
   the current low-memory policy.

No claim that all 883 declarations have been dispositioned, or that the
following list is transitively complete, is justified by the available data.

## Proof role

`ch_balance` is the exact bridge

```text
ASK - MAIN = De.
```

Its role is normalization and finite accounting.  It does not prove a bound
for `De`.  The source proof factors through:

```text
finite character orthogonality
  -> split / unramified inert / distinguished ramified local cases
  -> finite von Mangoldt prime-power reindexing
  -> exact cutoff and corrected GPsi identity
  -> two-mode colour transform
  -> partner bijection
  -> ASK - MAIN = De.
```

This separation is important for the compiled audit: later slope, Landau, or
family estimates are not allowed to become hidden premises of the equality.

## Direct named candidate and compiled evidence

The table below records declarations explicitly used in the visible top proof
or in its named local expansion lemmas.  Every entry was found in the compiled
node index.  It is a conservative direct-source manifest; standard library
lemmas, definitions unfolded by tactics, generated private declarations, and
transitive dependencies are not enumerated here.

| Role | Compiled declarations | Module |
|---|---|---|
| exported identity | `Deduction.ch_balance` (`1478030`) | `ChBalance` (`13370`) |
| arithmetic expansion | `CharacterBalance.askExp` (`1478039`), `lunram` (`1478078`), `ounram` (`1478085`), `lsplit` (`1478074`), `ld` (`1478073`), `cardI` (`1478099`) | `ChBalance` |
| ramified cutoff | `CharacterBalance.ramifiedPrimeTerm_eq_zero_of_lt_ramifiedPrime` (`1478082`) | `ChBalance` |
| finite prime-power mechanics | `sum_vonMangoldt_primePow` (`1478071`), `max_zero_of_gt` (`1478072`), `orthogonality_ramified` (`1478088`), `primitive_value_pow` (`1476224`) | `StronglyIrreducible` (`10874`) |
| endpoint and main-term conversion | `partner_inPhi` (`1476385`), `inner_eq` (`1478041`) | `StronglyIrreducible` |
| sparse colour packet | `colour_sum` (`1478043`), `PB.chC_ne_zero` (`1478044`), `PB.phi_card_ne_zero` (`1478038`) | `StronglyIrreducible` |
| partner/cardinality collection | `PB.sum_partner` (`1478046`), `PB.card_notPhi` (`1478045`) | `StronglyIrreducible` |

The local case lemmas additionally project fields of `HostFactsS`, notably
`d_prime`, `unram`, `split_inertia`, `split_frob`, and `inertia_d`.  The
compiled index confirms the `HostFactsS` structure and its construction-side
nodes exist, including `UpperTheory.Comparison₂.hostFactsS` (`1476403`) and
the private proof node in module `13366`.  Without edges, it is not known
which construction-side facts occur in the proof term of a particular
application of `ch_balance`; the theorem itself receives `hD : HostFactsS D S`
as an argument.

Thus the strongest defensible statement is:

```text
20 compiled declarations have been matched to the visible named chain,
but neither transitive completeness nor minimality has been established.
```

## Import redundancy audit

The source import routes are:

```text
ChBalance
  -> SplitInertia
       -> RunBaseDimensionLeRankAddGenusTerm
       -> PChain
  -> StronglyIrreducible
       -> FirstPrimeNeSecondPrime
       -> old ThickAverageProofs.Balance
```

The visible `ch_balance`/`askExp` proof uses `HostFactsS` and elementary
definitions from `SplitInertia`, plus the finite character lemmas from
`StronglyIrreducible`.  It does not explicitly cite a `PChain` theorem, a
slope estimate, a zero-free theorem, or the old
`ThickAverageProofs.Balance.character_sum_balance` theorem.  Therefore the
following are **redundancy candidates at the module-import level**:

- the `PChain` branch imported by `SplitInertia`;
- later slope machinery recursively imported by `PChain`;
- the old Zeta/Landau route carried by that import closure;
- the old balance implementation imported by `StronglyIrreducible`.

They cannot yet be labelled proof-term-unused.  That conclusion requires the
missing compiled edges or a successful thin-module rebuild.  In particular,
the directory name `LandauTheorems` is not evidence that a Landau estimate is
used by the equality, and source non-citation alone is not an exact compiled
dependency calculation because elaboration can retain instance and generated
declaration dependencies.

A clean refactoring test would split out two thin modules:

```text
HostFactsS.Basic       -- structure and only the types/definitions it needs
CharacterBalance.Basic -- finite Fourier and local balance lemmas
```

and compile `ch_balance` against those modules.  Until that succeeds, the
current finding is an import-boundary diagnosis, not a certified pruning.

## `De` to family estimate: source-level non-circularity

The source route downstream of the exact identity is visible:

```text
ch_balance
  -> ChCore.CharacterBalanceMoves.core
  -> Deduction.ch_core
       conclusion: GmA <= power error + SigA.
```

`ChCore.lean` invokes `ch_balance` explicitly in the proof of
`CharacterBalanceMoves.core`; it replaces each real part of
`ASK - MAIN` by the real part of `De`, and then compares the resulting `GPsi`
packet with the supplied top-error bound.  The compiled index contains
`Deduction.ch_core` as node `1477879` in module `21433`.

The top-error input has a separate source route:

```text
raw Data.ASK and Data.Main estimates
  -> Deduction.ch_top
  -> gapA <= x^(CErr*epsilon) * errorBracketSizeWindows.
```

`ChTop.lean` imports `SplitInertia`, not `ChBalance` or `ChCore`; its proof
uses `ch_top_main_eq`, `each_unit_bound_statement`, and `errX5at_le` to bound
the raw difference `Dd.ASK - Dd.Main`.  The compiled index contains
`Deduction.ch_top` as node `1477887` in module `21432`.  Since Lean's module
imports are acyclic and `ChTop` does not import the balance module, this is
good source-level evidence that the top bound is not proved by feeding
`ch_balance` or `De` back into itself.

The remaining qualification is material: the exact compiled transitive route
from `ch_balance` through `ch_core`, and the final application that supplies
`ch_top` to the `hTop` interface, have not been extracted from the missing
edge table.  Hence the status is:

- source theorem bodies and module direction: non-circular on the inspected
  route;
- compiled theorem-specific dependency DAG: not yet certified;
- complete family-level call-site reconciliation: still open.

## Axiom-slice status

No exact axiom list can be reported from the available indexes.  The source
contains `classical` blocks and uses ordinary finite sums, quotient-backed
characters, real/complex analysis definitions, and standard tactics, but
these observations are not a substitute for Lean's axiom report.  In
particular, this note does not guess whether the elaborated theorem reports
only standard axioms or retains any corpus-specific axiom.

Required command once the `ChBalance` compiled environment is available:

```lean
import Development.AutomorphicArithmetic.DedekindLFunctions.LandauTheorems.ChBalance
#print axioms Deduction.ch_balance
```

For the exact constant slice, obtain the release edge table and traverse
backwards from node `1478030`, retaining node kind, module id, and declaration
name.  The traversal should be repeated for nodes `1477879` (`ch_core`) and
`1477887` (`ch_top`) and checked for a path from either downstream node back
through the desired conclusion.

## Method and tool transfer

The reusable audit pattern is a four-layer manifest:

1. **source role manifest:** named lemmas grouped by mathematical function;
2. **compiled membership manifest:** node and module ids for every named item;
3. **edge closure:** theorem-specific backward traversal, kept distinct from
   the file import closure;
4. **axiom closure:** `#print axioms` or environment-level axiom traversal.

This prevents three common errors: calling an import closure a proof slice,
calling a direct source list transitive, and inferring axioms from theorem
subject matter.  It also makes redundant-import work actionable: first split
thin interfaces, then compile, then compare compiled edge and axiom closures.

## Failure boundary and current status

The I2 mathematical mechanism remains source-supported, and the named core is
confirmed to exist in the released compiled corpus.  The theorem-specific
compiled reconciliation is **not closed** because:

1. the edge table needed for exact dependency traversal is absent;
2. local Lean `v4.33.1` and source are present, but the target compiled
   environment is absent and has not been rebuilt under the memory budget;
3. the 883-declaration import ledger has not been partitioned into used versus
   unused proof-term declarations;
4. PChain/Landau/slope and old-balance branches are only redundancy
   candidates, not certified unused branches;
5. the final family call-site that joins `ch_top` to `ch_core` has not been
   reconciled in the compiled graph.

Accordingly I2 should retain status `M`: its proof mechanism and source-level
non-circular organization are understood, while exact compiled constant,
axiom, pruning, and final family-composition certificates remain open.
