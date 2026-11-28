# RH I2 methodology reconciliation: finite characters, sparse support, and selector interfaces

## Scope and evidence boundary

This note extracts methodology from the audited I2 identity

```text
(ASK D N a t w : C) - MAIN ell a w = De D ell a t w.
```

It uses the recorded source audit in `RH-LEAN-I2-BALANCE.md`, the top-chain
status ledger, and the current file-reconciliation ledger.  It does not claim
that the theorem-specific compiled dependency reconciliation has been closed.

The evidence must be kept in two layers.

1. **Source-proved chain.**  The visible proof of `ch_balance`, the finite
   character lemmas in `StronglyIrreducible`, the arithmetic host construction
   through `SplitInertia`/`hostFactsS`, and the older
   `ThickAverageProofs.Balance.character_sum_balance` route have been read.
   They establish the finite identity, the local case split, and the exceptional
   Fourier support described below.
2. **Compiled reconciliation still open.**  The 54 local modules, 10,896 source
   lines, and 883 explicit declarations are a file-import closure, not the
   proof-term closure of `ch_balance`.  In particular, `StronglyIrreducible`
   imports `PChain`, which recursively imports later slope machinery and an old
   Zeta/Landau route not cited by the visible proof.  The existing global
   compiled graph verifies the exported project, but the exact theorem-specific
   constant slice, axiom slice, and its match to the 54-module source ledger have
   not yet been recorded.  The present `RH-LEAN-FILE-RECONCILIATION.md` contains
   no I2-specific `ch_balance` manifest that closes this gap.  A matching
   Lean 4.33.1 executable and source checkout have since been located, but
   `ChBalance.olean` is absent from the three-file build cache; a fresh build
   would traverse the same broad import boundary and has not been attempted
   under the low-memory policy.

Thus the mathematical mechanisms below are source-supported, while claims
about their exact compiled minimality remain pending.

## Four-part methodology record

### 1. Proof role

I2 is the **exact accounting bridge** between a positive arithmetic count and
an analyzable family of character errors.  It does not estimate either side.
It converts the explicit inert-prime-power and distinguished-ramified-prime
quantity `ASK` into an elementary main term `MAIN` plus the finite character
average `De`.  Later analytic estimates are allowed to act on `De`; no RH,
zero-free region, slope estimate, or limiting interchange is used to obtain
the balance identity itself.

The proof is load-bearing for three reasons.

- It fixes every normalization before asymptotics begin.
- It isolates local exceptional behavior rather than hiding it in an error.
- It compresses a nominally full character family to two correction modes.

### 2. Reusable mechanism

The reusable pipeline is:

```text
local arithmetic classification
  -> exact finite Fourier expansion
  -> sparse exceptional-mode calculation
  -> endpoint/cutoff reconciliation
  -> partner-bijection collection
  -> main term + character-error packet.
```

Its components are independently reusable.

**Finite orthogonality as a selector.**  `primitive_value_pow` and finite
Pontryagin duality turn a character average into the indicator of a Frobenius
coset.  The transform is not merely an estimate: on the finite group it is an
exact selector with explicit cardinality normalization.

**Local-first decomposition.**  Prime powers are classified before the global
average: split primes give zero, unramified inert primes give the required
double local count, and the distinguished ramified prime gives
`log D.d * askD`.  Von Mangoldt support then reindexes a genuinely finite sum.
This order prevents a rare local term from being absorbed into a global error.

**Sparse support compression.**  The Fourier transform of the complement of
the CM half is supported only at the trivial character and `chC`.  The four
structural checks are that `chC^2` is trivial, `chC` is nontrivial, twisting by
`chC` exchanges the two exceptional modes, and every other mode vanishes.
Consequently the correction pays for two modes rather than all characters.

**Exact endpoint transport.**  Positivity and `a / w rho <= N` turn the
truncated linear weight into `w * GPsi(a / w)` with its explicit correction.
The below-ramified-prime case is discharged by a separate vanishing lemma; no
surviving endpoint is silently dropped.

**Partner compression.**  An explicit inverse pair identifies the non-CM half
with `PhiSet`, transporting the logarithmic weights with multiplicity one.
This converts a complement sum into the mean logarithm in `MAIN`.

**Independent implementation as regression oracle.**  The older balance proof
uses the same mathematical route with a different surrounding implementation.
Agreement of the two source routes is evidence for signs, cardinalities, and
multiplicities, even though the old theorem is not yet known to lie in the
compiled dependency slice of the new theorem.

### 3. Failure boundary

The method is exact only if the following local anomaly ledger is maintained.

| Sensitive datum | Actual source | Typical false simplification |
|---|---|---|
| Full-group/CM-half normalization | `card_G_eq` | Treating the half as if it had full group cardinality |
| Unramified inert factor two | `ounram`, `lunram`; inertia/coset multiplicity | Reusing a Fourier normalization factor without proving the local multiplicity |
| Ramified factor two | `cardI`; `inertia(D.d) = {0, sgc0}` | Assuming it is the same factor as in the inert case |
| Ramified endpoint | `ramifiedPrimeTerm_eq_zero_of_lt_ramifiedPrime` | Deleting the ramified term whenever the cutoff is small |
| Colour sign | trivial/`chC` mode computation and the `chC` twist | Replacing complement by CM half without tracking the sign |
| Partner multiplicity | explicit inverse pair in `sum_partner` | Using only a surjection and losing or duplicating weights |
| Logarithmic correction | positivity of `a` and `w` in `inner_eq` | Applying `log(a/w) = log a - log w` at zero or with an invalid cutoff |

There are therefore at least three logically distinct appearances of a factor
two: full-group versus half-group cardinality, the unramified inert local
multiplicity, and the two-element inertia group at the distinguished ramified
prime.  Their numerical agreement does not permit one proof obligation to
stand in for another.

Further failure boundaries are structural.

- Sparse Fourier compression fails if the chosen colour object has broad
  transform support, or if the exceptional support is not stable under the
  twists used to collect terms.
- A multi-colour partition does not automatically give a low-mode selector.
  The relevant complexity is the cardinality and arithmetic height of the
  union of Fourier supports, not the number of named colours.
- Orthogonality alone does not supply the arithmetic local classification;
  the Frobenius, inertia, split/inert, and ramification facts must be built in
  the host and audited separately.
- The finite identity alone gives no bound for `De`.  Connecting `De` to later
  family estimates remains a separate non-circularity obligation.
- The 54-module import closure cannot be advertised as the minimal proof
  mechanism until the theorem-specific compiled constant slice is reconciled.

### 4. Transfer asset

The principal transfer asset is a **sparse Fourier selector contract** for a
finite abelian group `G`.

```text
Data:
  a colour/region weight c : G -> R,
  a certified exceptional set S in dual(G),
  local packets indexed by arithmetic types,
  a complement-to-target transport with controlled fibres.

Obligations:
  Fourier(c)(chi) = 0 for chi not in S;
  explicit Fourier(c)(chi) for chi in S;
  exact group/cardinality normalization;
  a complete local anomaly table, including endpoints;
  fibre multiplicities for every transport map;
  positivity/nonvanishing hypotheses used by logarithms or division.

Output:
  global arithmetic quantity
    = explicit main packet
    + at most |S| exceptional character packets.
```

For a multi-colour Hermite--Pade or Euler selector, one should therefore
design colours by their Fourier transforms.  If colour weights `c_i` have
supports `S_i`, the selector cost is governed by
`|union_i S_i|`, after identifying modes related by the permitted twists.
The I2 two-mode calculation is the rank-two prototype: trivial and `chC` form
a twist-stable exceptional packet.  A useful generalization must prove, not
assume, the analogous closure and must attach a separate local correction to
each ramified or endpoint orbit.

The regression asset should contain five small exact tests:

1. full-group versus colour-class cardinality;
2. each local arithmetic type, with inert and ramified factors separated;
3. all exceptional Fourier coefficients including their signs;
4. cutoff values immediately below, at, and above every exceptional prime;
5. fibre cardinalities of every partner/transport map.

This contract is directly relevant to the current multi-colour selector work:
it replaces a dense all-mode correction by a small exceptional packet, while
forbidding factor-two, sign, and endpoint costs from being merged into an
informal normalization constant.

## What is proved and what remains

**Source-supported now:** the exact finite balance identity; character
orthogonality; the split/inert/ramified local split; the exact cutoff; the
two-mode support theorem; partner multiplicity one; construction of the
two-element ramified inertia group by CRT and Artin/Jacobi compatibility; and
agreement with the older source implementation.

**Not yet reconciled:** the declaration-by-declaration disposition of all 883
source declarations; the exact compiled proof-term and axiom slices of
`ch_balance`; whether the older implementation occurs in that slice; the
precise removal of unused `PChain`/old Landau/slope imports; and the
non-circular compiled route from `De` to the later family estimates.

No stronger status should be inferred from the project-wide compiled graph.

## Suggested patch to the main methodology document

Replace the short I2 discussion in Sections 3.1--3.2 by a reference to this
reconciliation and add the following points:

- distinguish the three independent factor-two obligations;
- list the ramified cutoff, colour sign, and partner fibre as separate local
  anomaly tests;
- state that multi-colour cost is Fourier-support complexity, not colour count;
- expose the sparse-selector contract as the transfer interface;
- preserve status `M`, explicitly separating the read source chain from the
  still-open theorem-specific compiled reconciliation.

In the remaining-priority table, refine the I2 row to ask not merely whether
there are additional corrections, but whether every local correction has a
typed origin and whether the exceptional Fourier packet stays uniformly small
under the proposed multi-colour operations.
