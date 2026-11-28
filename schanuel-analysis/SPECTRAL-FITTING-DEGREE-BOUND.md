# Spectral Fitting valuation from polynomial degree

## 1. Determinant-line lemma

Let

```text
Phi(q): S -> F[q],       rank(F)=N,
```

be a polynomial coefficient map, written as an arbitrary number of row
generators in a fixed basis of `F`. Suppose every entry has degree at most
`D`, and `Phi` has rank `N` over `K(q)`. Choose any `N` rows that are
independent over `K(q)`. Their square determinant `Delta(q)` is nonzero and

```text
deg Delta <= N D.
```

Since the zeroth Fitting ideal contains `Delta`, at every finite spectral
point `a` one has

```text
v_(q-a)(Fitt_0(coker Phi)) <= v_(q-a)(Delta) <= N D.   (1)
```

Equivalently, the sum of all local Smith exponents is at most `ND`. After
normalizing the determinant-line height by `N`, the local cost is at most
`D`. This argument uses a chart only as an upper-bound witness; it does not
confuse the possibly larger order of that chart with the full Fitting order.

## 2. Orbit-minor degree

For spectral degree `B`, nodes `0,1,2`, and spectral values
`b,bq,bq^2`, every entry of the orbit matrix has `q`-degree at most `2B`.
The invariant derivative `partial_Z+W partial_W` preserves the `W`-degree,
so jets do not increase this bound. A maximal orbit minor has

```text
R = 2(A+1)
```

rows. Every coefficient of that minor in the geometric variables therefore
has degree at most

```text
D <= 2 B R = 4B(A+1).                                (2)
```

Combining (1) and (2), generic Plucker surjectivity implies

```text
v_(q-a)(Fitt_0) / N <= 4B(A+1).                       (3)
```

For `m` nodes with exponents `0,...,m-1`, the same proof gives
`D <= (m-1)BR`.

## 3. What this closes

The exact Smith histogram remains valuable for identifying a filtered
fusion model, but it is no longer needed to prevent the spectral-scale
denominator from growing with the flag-space dimension. The potentially
large dimension `N` cancels under determinant-line normalization, leaving a
cost linear in `A` for fixed `B`.

This statement is conditional only on the still-open uniform generic-rank
theorem. It does not prove that theorem. It shows that once the filtered
ASL/Fitting surjectivity is established, no second asymptotic Smith problem
remains in the finite-truncation adelic estimate.

`computations/spectral_degree_budget.py` checks the orbit-entry bound through
`A=6` and expands every minor in the small cases `A=0,1`.
