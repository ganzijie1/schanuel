# RH II4 QUANT-RATE provider reconciliation

## 1. Purpose

The earlier II4 ledger correctly separated `QUAL-FINITE` from `QUANT-RATE`,
but its phrase "deep local-density/covolume leaves remain open" became too
coarse after the later source descent.  This note distinguishes:

1. a theorem body proved in source;
2. its lower recursive suppliers;
3. binding its constants to the active family/tower quantifiers;
4. compiled proof-term closure.

These four levels are not interchangeable.

## 2. Provider matrix

| Domain | Active consumer | Source-exact core now recorded | Remaining boundary | Status |
|---|---|---|---|---|
| kernel summability | `OOLintSumC` | `MajPtC` has pointwise constant `1`; `CountC` is supplied by finite Levi representatives; the shared majorant is used only for integrability and rearrangement | transitive finite-index/compiled reconciliation | QUAL-FINITE-PARTIAL |
| loop | `LoopRowS` / `LinkS` | `loop_rows_closed_gap` and `loopRowBounds_along_family_largeGaps` assemble raised thresholds, row counts, `RowsND`, `RowsDeg`, and `RowsOne` | large-gap Bessel amplitude, discrete-series endpoint expansion, stabilizer/local-`J` constants and their family quantifiers | QUANT-RATE-OPEN |
| rank-one Bessel shell | Theorem-B restriction | the 2,776-line shell body proves finite-support iteration, coefficient `l1` multiplication, Hilbert--Schmidt integration, moment/energy iteration and exact `+6` shift | `JMeas`, `ExFam`, lowest-`K` transfer, two one-step shell estimates, fields of `BesselShellOpenHypotheses`, remaining direct imports | QUANT-RATE-PARTIAL |
| real-object energy | `EnergyFin -> energy_prod -> norm_eq -> uniform_restriction_of_energy` | product assembly, local-mass rewrite, root-discriminant evaluation and the final restriction implication are explicit | real-object convergence and local harmonic-analysis descendants; declaration-level family uniformity | QUANT-RATE-PARTIAL |
| local density / Euler | Siegel--Weil main term | rank recursion, block density, congruence transport, linear-change Euler law, rank-one normalization, general `O(absNorm(v)^-2)`, recurrent rank-one lower bound, primitive near-one recursion and finite-field count are source-exact through the recorded chain | active-consumer parameter binding, a few wider imported suppliers, whole-chain assumptions and compiled closure | QUANT-RATE-CORE-CLOSED |
| finite covolume | loop normalization and adelic quotient | the real-place finite-covolume drift/compactness subchain is closed end to end; compact stabilizer and finite-class assembly are source-exact at their stated layers | adelic consumer integration and remaining classification/transport descendants | QUANT-RATE-CORE-CLOSED |

Canonical status tokens:

```text
II4_PROVIDER_GRAPH=PROVED
II4_QUAL_FINITE_DIRECT_LAYER=PROVED
II4_LOOP_FAMILY_RATE=OPEN
II4_BESSEL_SHELL_BODY=PROVED_WITH_OPEN_INPUTS
II4_ENERGY_FAMILY_RATE=PARTIAL
II4_LOCAL_DENSITY_CORE=SOURCE_EXACT
II4_REAL_COVOLUME_CORE=SOURCE_EXACT
II4_ACTIVE_FAMILY_BINDING=OPEN
II4_COMPILED_CLOSURE=OPEN
```

## 3. Local-density correction

The local-density branch is no longer an unspecified black box.  The source
descent records the following causal chain:

```text
finite-field quadratic count + class-volume substitution
  -> primitive near-one density
  -> nonzero local quadratic-density recursion
  -> rank-one almost-all-place estimate
  -> general O(absNorm(v)^-2) induction
  -> absolute Euler convergence
  -> block-density and linear-change transport
  -> Siegel--Weil local-density product.
```

The important quantitative constants are explicit at the core:

- primitive recursion error `2/q^(M-1)` for `M>=3`;
- finite-field point-count error `q^M` in dimension `2M`;
- rank-one uniformizer exponent `e*(2M-2)`;
- Euler-tail summability at order `absNorm(v)^-2`.

What remains open is not re-proving those formulas.  It is showing, at the
actual II4 consumer, that rank, bad-place set, form, measures and family
thresholds are instantiated with exactly the quantified uniformity required
by `LinkS`, followed by compiled closure.

## 4. Bessel-shell correction

The shell file is also neither an empty wrapper nor a closed unconditional
theorem.  Its iteration mechanism is genuine and reusable:

```text
one-step shell estimates
  -> additive support-radius growth
  -> multiplicative coefficient-l1 growth
  -> finite-sum Hilbert--Schmidt bound
  -> measurable integration
  -> moment/energy iteration and tail bound.
```

However, the one-step estimates and several geometric/measurability inputs
are fields or imported suppliers.  Therefore the correct status is
"proved transformer with open inputs", not "open black box" and not
"unconditional closure".

## 5. Transferable methodology

Every quantitative provider should carry two orthogonal types:

```text
purpose: QUAL-FINITE | QUANT-RATE
evidence: INTERFACE | TRANSFORMER | CORE-THEOREM | INSTANTIATED | COMPILED
```

This prevents two recurring errors.  A `CORE-THEOREM` is not yet an
`INSTANTIATED` family theorem merely because its formula is uniform-looking;
conversely, an open consumer binding must not erase a long source-exact
mathematical core and relabel the whole provider "unproved".

For Schanuel transfer, the analogous distinction is between a general
labelled-contraction theorem and its actual BIR endpoint instantiation, or
between a colour-frozen exterior dichotomy and the real mode-colour chain.

## 6. Remaining II4 exit certificate

II4 can move beyond `partial` only after one machine-readable graph records,
for every `QUANT-RATE` edge:

1. theorem declaration and proof supplier;
2. all quantified family/tower parameters;
3. exact constant or exponent consumed downstream;
4. threshold dependence;
5. unique charge site;
6. active consumer occurrence;
7. compiled dependency closure.

Until that graph exists, II4 methodology is substantially clarified but not
complete.

