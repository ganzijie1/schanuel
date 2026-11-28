# I2 audit: the `ASK - MAIN = De` balance identity

## Status and scope

This audit is in progress.  The core source proof of `ch_balance`, its
finite-group/character lemmas in `StronglyIrreducible`, the arithmetic host
interface in `SplitInertia`, and the parallel older balance implementation in
`ThickAverageProofs.Balance` have been read.  The file-import closure is:

```text
54 local modules
10,896 source lines
883 explicit source declarations
```

That closure is not the proof-term closure.  In particular,
`StronglyIrreducible` imports `PChain`, which recursively imports substantial
later slope machinery and an older Zeta/Landau route that the visible proof of
`ch_balance` does not cite.  The compiled dependency graph must decide which
of those declarations occur in the elaborated proof term.  They remain on the
source-reading ledger until that graph is available.

## Exact statement

For a finite abelian group `H`, arithmetic data `D`, host facts `hD`, a
character correction `ell`, a positive scale `a`, positive weights on the CM
half `PhiSet`, and a truncation `N` at least `a / w rho` for every CM point,
`ch_balance` proves

```text
(ASK D N a t w : C) - MAIN ell a w = De D ell a t w.
```

The identity is finite and exact.  It is not an asymptotic estimate and does
not use RH, a zero-free region, a slope bound, or a theta-lift hypothesis.

## Objects on the two sides

- `ASK` is the explicit contribution from inert prime powers together with
  the distinguished ramified prime `D.d`.
- `MAIN` is

```text
a * (log a - 1 - EulerGamma + ell chC
     - mean_{rho in PhiSet} log (w rho)).
```

- `De` is a finite character average of corrected weighted prime sums `GPsi`.
- `primVal` is the finite Fourier coefficient that detects the relevant
  Frobenius class.

The equality therefore converts an arithmetic prime-power count into a main
size term plus a character-sum error.  Later estimates act on `De`; they are
not assumptions of this identity.

## Core derivation checked

### 1. Character orthogonality

`primitive_value_pow` and the orthogonality lemmas expand the character sum
over `E0 x H`.  For an unramified prime power this is the indicator of the
corresponding Frobenius coset.  The normalization is the cardinality of
`PhiSet`, and `card_G_eq` verifies that the full group has twice that size.

No analytic hypothesis occurs here.  The nonzero-character Fourier sum
vanishes by finite Pontryagin duality; the trivial character is handled
separately.

### 2. Local prime cases

The prime-power sum is partitioned into three cases.

- A split prime contributes zero (`lsplit`).
- An unramified inert prime contributes twice its real local count
  (`ounram`, `lunram`).  The factor two is the inertia/coset multiplicity.
- The distinguished ramified prime contributes `log D.d * askD`
  (`cardI`, `ld`).

The host facts explicitly supply primality, the split/inert classification,
the two-element inertia group at `D.d`, and the Frobenius realization.  These
are arithmetic data assumptions, not consequences manufactured inside the
balance proof.

### 3. Von Mangoldt reindexing and truncation

The von Mangoldt support lemma rewrites the integer sum as a sum over prime
powers.  `sum_cut` uses positivity of `w` and the bound `a / w rho <= N` to
replace the max expression by the finite interval up to `floor(a / w rho)`.
The lemma `ramifiedPrimeTerm_eq_zero_of_lt_ramifiedPrime` checks the edge case
where the truncation lies below `D.d`; it does not discard a surviving term.

### 4. Corrected prime sums

`inner_eq` identifies each truncated linear weight with

```text
w * GPsi(a / w)
```

plus its explicit trivial-character correction.  Positivity of `a` and `w`
is used to justify `log(a / w) = log a - log w` and the exact endpoint cut.
There is no limiting interchange in this step: all sums are finite.

### 5. CM colour Fourier transform

`colour_sum` proves that the Fourier transform of the complement of the CM
half is supported only at the trivial character and the distinguished colour
character `chC`.  The supporting lemmas verify:

- `chC` squares to the trivial additive character;
- `chC` is nontrivial;
- multiplication by `chC` exchanges the two exceptional Fourier modes;
- every other character sum is zero.

This is the exact reason the correction contains only `ell chC`, rather than
an uncontrolled sum over all characters.

### 6. Partner bijection and collection of terms

`sum_partner` gives an explicit inverse pair between non-CM group points and
`PhiSet`.  It converts

```text
sum over non-CM g of log w(partner(t,g))
```

to the sum of `log w rho` over the CM half, with no multiplicity loss.  The
trivial-character correction, the `chC` correction, and this logarithmic sum
then combine by ring identities to exactly `MAIN`; the remaining character
average is `De`.

## Hypothesis-use ledger

- `ha : 0 < a`: logarithm and division identities in the corrected-sum step.
- `hw : InPhi rho -> 0 < w rho`: nonzero denominators, logarithms, and the
  finite support cutoff.
- `hN : a / w rho <= N`: ensures all nonzero linear-weight terms occur in the
  chosen finite interval.
- `HostFactsS D S`: supplies the local Frobenius, split/inert, ramification,
  and inertia statements used by the three local prime cases.
- finite abelian group and decidable equality instances: finite Fourier
  orthogonality and explicit reindexing.

So far, every visible hypothesis is used for its advertised local purpose.
No field packages an RH-like conclusion or the balance identity itself.

## Construction of the arithmetic host facts

The downstream construction
`Development.AutomorphicArithmetic.PrimitiveCosets.hostFactsS` has also been
read.  It builds `HostFactsS (arith H.toHostRaw) (insert H.q H.small)` rather
than assuming it:

- membership in the bad-prime set is identified with prime divisors of
  `H.QS * H.q`;
- away from that set and `H.d`, the local unit subgroup is trivial, giving
  unramified inertia;
- primes in the bad set have Jacobi symbol `+1`, so their inertia and
  Frobenius images lie in the CM half;
- at `H.d`, local-unit decomposition and CRT prove both inclusions
  `inertia(H.d) = {0, sgc0}`.

The last equality is exactly what `cardI` uses to obtain the factor two.  Its
reverse inclusion is constructive: CRT produces a unit congruent to `1`
modulo `H.QS * H.q` and `-1` modulo `H.d`, and the Artin/Jacobi compatibility
forces its image to be `sgc0`.  No zero-free or RH statement enters this
construction.

## Parallel older implementation

`Formalism.ThickAverageLoss.ThickAverageProofs.Balance` proves the analogous
`character_sum_balance`.  Its route is the same:

1. identify the CM half and its complement in `E0 x H`;
2. evaluate the finite Fourier transform of the complement;
3. rewrite the truncated von Mangoldt sum as `w * GC(a/w)` plus corrections;
4. use the partner bijection to collect the mean logarithm;
5. isolate the trivial and `chC` modes.

This duplicate is useful as an independent source-level cross-check of the
normalization and signs.  It is not yet known whether it is retained in the
compiled dependency closure of the newer `ch_balance` theorem.

## Current assessment

The core balance identity is a genuine finite harmonic-analysis identity.
The sensitive points -- the factor two, the ramified-prime term, the cutoff,
the sign of the colour mode, and the partner multiplicity -- are represented
by separate lemmas and agree in the two implementations read so far.

I2 is not closed.  Remaining work is:

1. finish the declaration-by-declaration ledger for the 54-module file-import
   closure;
2. extract the compiled proof-term dependency closure of `ch_balance`;
3. record the exact axiom closure of that theorem;
4. continue through the deeper Artin/local-unit lemmas used by the now-read
   `hostFactsS` construction and include them in the compiled closure ledger;
5. connect `De` to the later family estimates without using the desired
   zero-free conclusion circularly.
