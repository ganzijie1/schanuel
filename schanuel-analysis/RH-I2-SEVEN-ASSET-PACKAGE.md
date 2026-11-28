# RH I2 finite Fourier balance: complete seven-asset package

Date: 2026-11-26

## 1. Status

This package completes the seven methodology assets for the source-visible
I2 mechanism. It does not close theorem-specific compiled reconciliation.
The exact mathematical identity is

```text
(ASK D N a t w : C) - MAIN ell a w = De D ell a t w.
```

The active proof body is finite algebra and finite Fourier analysis. It does
not use a zero-free region, RH, a slope estimate or an asymptotic limit.

The status split is:

```text
source proof-body mechanism                 reconciled;
object normalization and constant flow      reconciled;
failure and migration contracts             emitted;
compiled membership of named nodes          confirmed;
compiled transitive edge closure            open;
compiled axiom slice                         open;
final family call-site compiled composition open.
```

The 54-module, 10,896-line, 883-declaration import closure remains an import
closure. It is not used as evidence for the active proof slice.

## 2. Asset 1: causal proof-body graph

### 2.1 Suppliers of `ch_balance`

The actual source chain is:

```text
HostFactsS
  -> cardI / ounram / lunram / lsplit / ld
  -> askExp
       -> finite character orthogonality
       -> von Mangoldt prime-power reindexing
       -> split / unramified inert / distinguished ramified cases
       -> ramified cutoff reconciliation
  -> ch_balance
       -> sum_cut
       -> inner_eq
       -> colour_sum
       -> card_notPhi + sum_partner
       -> ASK - MAIN = De.
```

The declaration anchors are:

| Role | Declaration | Source line |
|---|---|---:|
| arithmetic host interface | `HostFactsS` | `SplitInertia.lean:14` |
| ramified inertia cardinality | `CharacterBalance.cardI` | `ChBalance.lean:34` |
| unramified orthogonality | `ounram` | `ChBalance.lean:42` |
| inert local sum | `lunram` | `ChBalance.lean:55` |
| split local vanishing | `lsplit` | `ChBalance.lean:77` |
| distinguished ramified sum | `ld` | `ChBalance.lean:99` |
| arithmetic expansion | `askExp` | `ChBalance.lean:122` |
| partner sum bijection | `PB.sum_partner` | `StronglyIrreducible.lean:47` |
| half/complement cardinality | `PB.card_notPhi` | `StronglyIrreducible.lean:69` |
| full/half normalization | `PB.card_G` | `StronglyIrreducible.lean:136` |
| two-mode Fourier support | `colour_sum` | `StronglyIrreducible.lean:171` |
| prime-power coefficient | `primitive_value_pow` | `StronglyIrreducible.lean:223` |
| exact cutoff | `sum_cut` | `StronglyIrreducible.lean:619` |
| corrected inner sum | `inner_eq` | `StronglyIrreducible.lean:655` |
| exported balance | `Deduction.ch_balance` | `ChBalance.lean:200` |

`HostFactsS` supplies exactly the local fields consumed above: `d_prime`,
`unram`, `split_inertia`, `split_frob`, and `inertia_d`. The proof does not
construct those facts from an analytic conclusion.

### 2.2 Consumers

The direct consumer is `CharacterBalanceMoves.core`
(`ChCore.lean:283`). At lines 304--312 it compares each `Th` term with
`ASK-MAIN`, takes the real part of `ch_balance`, and replaces that difference
by `De`. The resulting bound is consumed by `Deduction.ch_core`
(`ChCore.lean:343`), which concludes

```text
GmA <= x^(1/2+(C+3)epsilon) + SigA.                  (2.1)
```

The independent top-error supplier is `Deduction.ch_top`
(`ChTop.lean:37`). It first identifies `Data.Main` with the sum of normalized
`MAIN` terms through `ch_top_main_eq`, then uses
`each_unit_bound_statement` and `errX5at_le` to prove a `gapA` bound from raw
`Data.ASK-Data.Main`. `ChTop.lean` imports `SplitInertia`; it does not import
`ChBalance` or `ChCore`, and its proof body does not cite `ch_balance`.

Thus the inspected source direction is non-circular:

```text
raw top estimates -> ch_top -> hTop interface
ch_balance -> CharacterBalanceMoves.core <- hTop
                                  -> ch_core.
```

The final family theorem that supplies a particular `ch_top` result to a
particular `ch_core` call has not been reconciled in the compiled graph.

## 3. Asset 2: object normalization

The normalized object dictionary is:

| Source object | Normalized meaning |
|---|---|
| `G=E0 x H` | finite abelian Fourier group |
| `InPhi g` | first `ZMod 2` coordinate of `g` is zero |
| `PhiSet` | the CM half of `G` |
| `not InPhi` | the complementary colour class |
| `chC` | sign character on the `ZMod 2` colour coordinate |
| `0 : AddChar G C` | trivial additive character, whose value is one |
| `partner t g` | explicit complement-to-`PhiSet` bijection |
| `primVal D psi n` | finite Fourier coefficient of the arithmetic packet |
| `Kc` | inertia-coset selector obtained by character orthogonality |
| `ASK` | real local prime-power count, cast to `C` in the identity |
| `MAIN` | explicit complex main packet |
| `De` | corrected finite character-error average |

The Fourier convention in the proof is the conjugate coefficient
`starRingEnd C (psi g)`. The complement indicator is

```text
1_(not InPhi)(g)=(1-chC(g))/2,                       (3.1)
```

not `(1+chC)/2`. Its transform is supported at exactly the trivial character
and `chC`, with opposite signs. The normalization is `1/|PhiSet|`, while

```text
|G|=2|PhiSet|.                                       (3.2)
```

The partner map is proved by an explicit inverse, so logarithmic weights are
transported with fibre multiplicity one. No choice of representatives or
untyped quotient is hidden in this step.

## 4. Asset 3: factor-two, threshold and constant flow

### 4.1 Independent factors of two

Five appearances must remain separate.

| Factor | Typed origin | Consumer |
|---|---|---|
| `|G|/|PhiSet|=2` | colour group versus CM half | `colour_sum` normalization |
| inert local coefficient `2` | unramified inertia/coset orthogonality | `ounram -> lunram` |
| `card inertia(D.d)=2` | `inertia_d={0,sgc0}` | `cardI -> ld` |
| `delta2(T2)/2` | downstream thick-set normalization | `CharacterBalanceMoves.core` left side |
| `2b/x` | per-term analytic comparison error | summed to `2|TT|mb/x` |

Their numerical equality gives no permission to cancel or merge their proof
obligations.

### 4.2 Exact cutoff flow

The balance theorem requires

```text
0<a,
InPhi(rho) -> 0<w(rho),
a/w(rho)<=N.                                         (4.1)
```

`sum_cut` then replaces the interval `1..N` by
`1..floor(a/w)` exactly. At the boundary `n=floor(a/w)`, the linear term is
retained; above it the max term is zero. For the distinguished prime:

```text
N<D.d -> askD=0,
N>=D.d -> the ramified term remains in askExp.        (4.2)
```

The local partition is typed separately:

```text
p in S                    -> split contribution zero;
p notin S, p!=D.d         -> unramified inert/split classification;
p=D.d                     -> distinguished ramified contribution.
```

### 4.3 Downstream threshold flow

`CharacterBalanceMoves.core` additionally uses `3<=x`, `0<b`, and
`CostWindows` to derive

```text
2 fPl(H) [3(x+1)(eta+1)+(x+1)b theta] <= 2b/x.       (4.3)
```

After summing over `TT` and `Fin m`, the error is
`2|TT|mb/x`. The thick-set coefficient is `mb delta2(T2)/2`.

`ch_core` sets

```text
A1=5+Cd+|Ko|+|M|(4+Cd+|Ko|)+4|CE|,
s=x^(1/4),     e=x^epsilon,                           (4.4)
```

and chooses `x1=max 3 (max x_1 x_2)`, where the two eventual thresholds
dominate `26` and `|M|A1`. The final exponent is
`1/2+(C+3)epsilon`. These constants belong to the consumer estimate, not to
the finite Fourier identity.

`ch_top` supplies

```text
gapA <= x^(CErr(C) epsilon) * errorBracketSizeWindows,
```

under `LargeX`, `SizeData2`, `ErrWindows`, and `BNBoundsU`. This is a typed
input to `core`, not an output of `ch_balance`.

## 5. Asset 4: reusable migration interface

The reusable contract is a sparse finite Fourier selector.

```text
Input:
  finite abelian group G and normalized dual;
  colour weight c:G->R;
  certified exceptional support S subset dual(G);
  local arithmetic packets and a complete local-type partition;
  positive endpoint weights and a finite cutoff;
  a transport map with certified fibre multiplicities.

Obligations:
  Fourier(c)(chi)=0 outside S;
  exact coefficients and signs on S;
  exact full-group/colour normalization;
  separate ramified and endpoint corrections;
  exact cutoff equality, not tail asymptotics;
  transport bijection or explicit fibre count.

Output:
  arithmetic count = explicit main packet
                   + at most |S| exceptional packets.
```

For multi-colour work, complexity is the size and height of the union of
Fourier supports after permitted twists, not the number of colour names.
The I2 packet `{0,chC}` is the rank-two prototype.

## 6. Asset 5: failure certificates

The package records the following exact failures.

1. Replacing `1/|PhiSet|` by `1/|G|` loses a factor two even for
   `G=Z/2 x Z/3`.
2. The complement transform has coefficient `-|PhiSet|` at `chC`; using the
   plus-sign indicator selects the wrong colour.
3. The three arithmetic factors two cannot justify `delta2/2` or the
   analytic error `2b/x`; their types and consumers differ.
4. If `N<a/w`, a positive max term can lie beyond the chosen interval, so
   `sum_cut` is false.
5. Deleting the ramified term merely because the prime is exceptional is
   false when `N>=D.d`; only the proved `N<D.d` branch vanishes.
6. A surjective partner map is insufficient: without the explicit inverse,
   logarithmic weights can be duplicated by fibre multiplicity.
7. Sparse colour support does not follow from having finitely many colours.
8. `ASK-MAIN=De` supplies no estimate for `De`.
9. Source non-citation does not prove a declaration absent from the compiled
   proof term.
10. The 54-module import closure is not the theorem-specific dependency
    closure.

The low-memory checker realizes failures 1--2 and the cutoff boundary on
small exact finite models, and statically checks the source-direction claims.

## 7. Asset 6: transfer boundary

The following parts transfer unchanged to another finite selector problem:

```text
orthogonality -> local classification -> sparse support
 -> exact endpoint transport -> fibre-correct collection.
```

The arithmetic host does not transfer automatically. A new application must
rebuild Frobenius/inertia facts, identify every bad local type, and prove its
own endpoint vanishing. Likewise, the downstream `Th`, `delta2`, `gapA`,
`CostWindows`, and `errorBracketSizeWindows` objects are I2 consumer-specific
and are not part of the abstract Fourier lemma.

A valid migration must preserve object types at four interfaces:

```text
local packet -> Fourier coefficient;
colour class -> exceptional dual support;
finite cutoff -> corrected inner sum;
error packet -> downstream family estimate.
```

## 8. Asset 7: formalization and compiled boundary

The release node index confirms compiled membership of the named chain.
The key exported nodes are:

```text
Deduction.ch_balance  node 1478030, module 13370;
Deduction.ch_core     node 1477879, module 21433;
Deduction.ch_top      node 1477887, module 21432.
```

The existing manifest matches the visible local lemmas and the host-fact
constructor, for 20 direct compiled candidates. This is a membership
manifest, not a transitive slice.

The exact compiled boundary remains:

```text
release edge table                         absent;
ChBalance.olean in local three-file cache  absent;
theorem-specific backward edge traversal   not run;
#print axioms Deduction.ch_balance          unavailable;
PChain/Landau/slope import branches         redundancy candidates only;
old Balance implementation                  regression oracle only;
final ch_top -> ch_core call-site DAG        open.
```

Therefore no axiom list, minimal compiled closure or proof-term-unused import
claim is made here. A future closure requires either the release edge table
or a successful thin-module build, followed by environment traversal for
`ch_balance`, `ch_core`, and `ch_top`.

Run the current low-memory audit with

```text
python computations/rh_i2_seven_asset_audit.py
```

It reads five located source files, checks the proof-body anchors and source
direction, verifies that `ChTop` is independent of the balance imports,
tests the two-mode transform, partner bijection and cutoff boundary, and
emits both compiled unknowns explicitly. It does not compile Lean and reports
`I2_SEVEN_ASSET_AUDIT=PASS`.
