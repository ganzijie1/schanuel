# A=2 spectral degeneracy locus

## 1. Complete modular rank tests

For additive degree two, spectral degree one, three nodes, and three jets,
the nested-tail flag space has dimension 211. The memory-bounded modular
scanner was run over the prime field of order `1000003` with spectral values

```text
1, q, q^2.
```

For every tested nondegenerate ratio, the full-minor space reaches the flag
upper bound:

```text
q       -1    2    3    4
rank    211  211  211  211.
```

The same lexicographic prefix of 11355 column subsets suffices in all four
cases. Complete scans at the two structural degeneracies give

```text
q=0: rank 85,
q=1: rank 159.
```

Thus among these integer ratios the observed degeneracy locus is exactly the
one proved symbolically at `A=1`. A later polynomial chart audit found a
common `q^2+1` factor in two selected charts, but a full scan over
`F_p[q]/(q^2+1)` still has rank 211. The factor is therefore chart-dependent,
not a degeneracy of the complete coefficient map. See
`A2-FITTING-SUPPORT-AUDIT.md`.

## 2. Localized formulation

Let `F_A` be the free module on the degree-`2A+2` flag monomials and let
`P_A` be the free module on maximal-minor labels. The coefficient map is

```text
Theta_A(q): P_A -> F_A.
```

The uniform target can now be stated without selecting an exponentially large
minor basis:

```text
Theta_A(q) is surjective over Z[q,q^(-1),(q-1)^(-1)]     (1)
```

after also inverting the fixed Euler/factorial factors when the spectral
degree exceeds one.

Surjectivity in (1) is exactly enough for the arithmetic application. Its
Fitting ideal is supported only on the divisors `q=0`, `q=1`, and the fixed
structural primes. It therefore yields coefficient-prime strictness while
charging spectral collisions once.

The calculations are reproducible through
`computations/a2_spectral_ratio_rank_scan.py` or parameterized calls to
`computations/adjacent_ideal_modular_a2_scan.py`. They are evidence for (1),
not a proof over the Laurent localization.
