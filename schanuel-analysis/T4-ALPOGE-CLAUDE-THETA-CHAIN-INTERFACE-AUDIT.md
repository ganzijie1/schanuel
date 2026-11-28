# Alpoge-Claude theta-chain interface audit

## Scope and status

This note isolates the exact interface by which the public Alpoge-Claude
RH/GRH development combines finite-place divisibility with archimedean
smallness.  It is a source audit, not an endorsement of the claimed RH/GRH
proof and not a transfer theorem for Schanuel's conjecture.

Sources inspected:

- the public 265-page readable v2 manuscript,
  <https://math.uwaterloo.ca/~mrubinst/alpoge_claude_grh/zeta-paper_v2.pdf>;
- its status page,
  <https://www.math.uwaterloo.ca/~mrubinst/alpoge_claude_grh/>;
- the public compact Lean repository,
  <https://github.com/lsernau/grh-lean>, especially `grh-compact/GUIDE.md`
  and `grh-compact/src/New/`.

The Waterloo status page describes readable v2 as work in progress.  Part III,
section III.11 of the manuscript reduces the main theorem (M) to thirteen
hypotheses H0--H12 and says that none is proved outright in that manuscript.
Many are deduced from named Lean declarations; other passages are quoted or
assumed.  Therefore the human manuscript is not an independently complete
proof.

## Executive distinction

The theta-chain mechanism is **not** the assertion that at every level one
scalar simultaneously has a fixed finite character, a large prime-adic
valuation, and a tiny complex absolute value.

The mechanism actually used is adelic and determinant-valued:

1. a chain of normalized theta maps acts on one rational/algebraic family;
2. at each finite prime, the chain has a gauge/divisibility bound on a
   finite-index submodule, with the index charged as an explicit loss;
3. at every archimedean conjugate, the same chain has a squared-norm bound;
4. local submodules are represented by one common family/lattice;
5. the squared covolume of that family is bounded from above and below;
6. the product formula says the height of the resulting constant family is
   nonnegative, so the two covolume bounds force the prime-sum inequality.

Thus "finite integrality" and "analytic smallness" are two local metrics on
the same global map/family/covolume.  They are not separately constructed
properties of a hand-picked scalar.

## Exact compact-Lean spine

The following are theorem declarations in the public compact repository, not
analogies.

### 1. Level-by-level finite gauge accumulation

`New/Columns/ChainValuation.lean`, `IsGoodDatum.gaugeLe_chain` (around line
324), states schematically:

```text
each modified level j raises the gauge by at most p^(r_j)
----------------------------------------------------------------
the complete modified chain raises the gauge by at most p^(sum_j r_j).
```

This is the precise sense in which the chain preserves finite control.  It
does not preserve a literal character value level by level; it preserves the
relevant integral/gauge structure while additive valuation losses accumulate.

`New/Columns/LocalStatement.lean`,
`Data.IsGoodDatum.gaugeLe_markOperator_pow` (around line 184), applies the
chain lemma after inserting scaled Hecke/mark operators.  The file's module
comment says that these operators repair divisibility at inert-prime pairings.

### 2. Divisibility holds on a submodule, not for free on the source lattice

`New/Columns/LocalStatement.lean`,
`Data.exists_indexDvd_Bmu_divisible` (around lines 280--305), asserts:

- for an integer exponent below `gain(p) - allowedLoss(p) + 1` at a selected
  nonsplit prime, there exists a submodule `S` of integral columns;
- its index divides `p^l`, with
  `l <= allowedLoss(p) * dim(Column)`;
- every ramified column in `S`, for all admissible twists and good data, maps
  under the chain to a form divisible by the requested power of `p`.

This theorem is the exact finite-place interface.  The net useful amount is
gain minus allowed loss; replacing it by "the full theta chain is divisible on
all integral vectors" would be false to the typed statement.

`New/Columns/SizeEstimates.lean`, `sum_allowedLoss_mul_log_le` (around line
88), proves that the logarithmically weighted sum of all allowed losses is at
most the global `budget`.  This is why many local index corrections remain
globally affordable.

### 3. Archimedean size is a separate theorem about the same chain

`New/Columns/LocalStatement.lean`, `Data.weylNormSq_Bmu_le` (around lines
198--226), bounds the squared Weyl norm of every archimedean conjugate of the
same chain operator `B_mu`.  The exponent contains:

```text
input size + heightPerRow + 2 * sum_p gain(p) log p + budget.
```

This is not a consequence of prime-adic divisibility.  It is an independent
Gaussian/theta-kernel estimate, attached to the same operator.

The readable manuscript makes the same separation in Part I section I.4.2,
equations (I.16)--(I.17): the Gaussian squared norm gives
`||z^a||^2 = a!`, and Cauchy-Schwarz controls derivatives.  Squared norms are
used on both finite/determinant and infinite sides so that the height ledger
matches.

### 4. Gluing occurs through a common family and its index

`New/Endgame/ShortAndEnough.lean`, `Data.short_forms` (around line 138),
constructs one rational scaling of projected Poincare/theta data such that:

- short integral forms span the ramified columns;
- all archimedean conjugates satisfy one norm bound;
- every finite family has a simultaneous prime-adic index bound `IndexLe`.

`Data.enough_forms` (around line 173) says that few translates span almost all
of the target.  Consequently the local finite data and the archimedean data
are not compared on unrelated choices: they enter one sufficiently large,
linearly independent family.

`New/Endgame/LongForms.lean`, `Data.exists_family_covolumeSq_le` (around line
78), packages this into one family whose squared covolume is small at every
archimedean conjugate and whose simultaneous finite index is bounded.

### 5. The lower bound and product formula use the same covolume

`New/Endgame/LongForms.lean`, `Data.integral_forms_long` (around line 63),
gives the lower bound

```text
rowDim * (mainHeight - error) <= log(covolumeSq bound) + 2 * index bound.
```

Its proof explicitly combines the volume of the chain, compatible twists,
and the product formula.  `New/Heights/Heights.lean`, `HeightLe.nonneg`
(around line 65), is the product-formula statement that a height upper bound
for the constant family `1` must be nonnegative.

Finally `New/Main.lean`, `star_inequality` (around lines 121--145), applies the
upper and lower bounds to **one covolume**.  The file's proof-spine comment
records the schematic sandwich

```text
mainHeight <= (V + 2*index)/rowDim <= mainHeight - m*remainder
```

up to controlled errors.  The common `mainHeight` cancels and produces the
prime-sum inequality.

## Readable-manuscript correspondence and caveats

The human-readable v2 expresses the same architecture in a less compressed
language.

- Part II, especially equation (II.58), is the size/height inequality.  The
  common lattice slope and finite divisibility offset are placed in the same
  ledger.
- Part III section III.4 estimates theta kernels at infinity.  Theorem III.7.1
  later derives the first line of (II.58) from eleven named inputs
  (S1)--(S8), (W1), (W2), and (G).
- Part III section III.5 is the local divisibility argument at inert primes.
  Theorem J controls valuations of products of minors/derivatives.  For orbit
  length two it is conditional on Hypothesis (B), the asserted integrality of
  the actual theta kernels in height-two formal-logarithm coordinates.  For
  longer orbits it also uses `strongDuality` as a cited input.
- Part III section III.6, equation (III.109), labels the valuation statement
  `(Val)`.  Theorem L4 glues the local divisibility lattices: part (i) gives
  integrality of the pairing and part (iii) the slope lower bound.  The net
  exponent is gain minus the lattice/index correction `tau`.
- Part III section III.8 obtains rank/dimension control from quoted
  trace/rank/pairing statements.  Rank is essential: without enough surviving
  vectors, a determinant/covolume statement can vanish and the product formula
  says nothing.
- Part III section III.11 records the thirteen-hypothesis status described
  above.

Two warnings in the readable manuscript are especially relevant here:

1. Gaussian size alone does not imply divisibility.  A lemniscate example is
   given where the expected divisibility fails.
2. Proposition L15 is an illustrative model, not an input to the proof; its
   injective equal-rank single-map hypothesis does not hold for the actual
   source.  The proof uses a mean over a family, not a memberwise scalar bound.

## What can and cannot be translated to the Schanuel program

### Genuine reusable paradigm

The transferable idea is to replace the current request for one mysteriously
balanced conormal row by an adelic pairing or determinant for which all local
estimates are inherently estimates of the same object.

The chain can amplify finite valuation while retaining archimedean control if
all four pieces are proved:

1. each level is integral after an explicit normalization;
2. valuation gains add along the chain;
3. the archimedean operator norms multiply/add in logarithmic height;
4. all local correction lattices glue to one rational family, with their
   index and denominator losses counted once.

This is a method, not yet a theorem for exponential periods.

### What the RH development does not provide

It does not provide any of the following Schanuel-specific assertions:

- a theta chain acting on the selected-prime derivative conormal module;
- identification of its output with
  `b_N * R_{p+1}(D^h P_N)`;
- nonvanishing of that selected scalar/determinant;
- a `p^(T-h)` valuation gain with sublinear total index/denominator loss;
- a Roy-type archimedean estimate for the same global pairing;
- preservation of the required exponential-period character.

Calling multilevel theta lifting a "multiplicity simulator" does not prove
these interfaces.  In the RH code, multiplicity-like gain is paid for by
larger spaces, a submodule restriction, missing dimensions, and a covolume
argument.  Those costs must be reconstructed explicitly in the Schanuel
setting.

## Minimal axiomatised lemma for the current bridge

The smallest faithful target is determinant/pairing-valued, not scalar-row
valued.

```text
lemma PrimeDerivativeAdelicPairingBridge (N) :
  exists
    K_N, U_N, V_N,
    Lambda_src_N subset U_N,
    Lambda_div_N subset Lambda_src_N,
    R_N subset V_N,
    beta_N : U_N x V_N -> K_N,
    y_N in Lambda_div_N,
    z_N in R_N,
  such that
    (same_object)
      beta_N(y_N,z_N) = b_N * R_{p+1}(D^h P_N),
    (nonzero)
      beta_N(y_N,z_N) != 0,
    (finite_gain)
      v_p(beta_N(Lambda_div_N,R_N)) >= T-h,
    (gluing_loss)
      log index(Lambda_src_N : Lambda_div_N)
        + denominator_loss_N + rank_loss_N <= E_fin(N),
    (archimedean_same_map)
      sum_{sigma : K_N -> C} log ||sigma(beta_N)||
        + slope/covolume corrections <= E_inf(N),
    (strict_budget)
      E_fin(N) + E_inf(N) < (T-h) log p.

Then the product formula contradicts nonzero.
```

For a robust version, `y_N,z_N` should be replaced by a nonzero minor of a
large enough family.  That mirrors the actual RH proof and avoids requiring a
memberwise scalar estimate.  A scalar conclusion can be extracted only after
a separate rank/nonvanishing theorem identifies an appropriate minor with the
desired prime-derivative remainder.

This lemma should refine, not silently replace,
`PrimeDerivativeConormalAnalyticBridge`.  The exact reduction obligation is:

```text
AdelicPairingToPrimeDerivative:
  the common adelic minor equals the cleared selected-prime derivative
  remainder, and every finite, archimedean, index, denominator, and rank loss
  in that equality is included in the strict product-formula budget.
```

## Bottom line

The useful difference is categorical:

- the current Schanuel obstruction asks one scalar to be both very divisible
  and very small;
- the Alpoge-Claude theta-chain framework compares two bounds on one global
  lattice family/covolume and lets the product formula perform the closure.

The latter is a plausible blueprint for strengthening the bridge.  It is not
evidence that multilevel theta lifting already supplies the missing Schanuel
lemma, and the public readable manuscript itself retains substantial quoted or
conditional inputs.
