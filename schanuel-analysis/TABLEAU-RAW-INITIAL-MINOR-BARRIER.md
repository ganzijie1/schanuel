# Raw-minor initial forms do not generate the tableau degeneration

## 1. The genuine weight

The periodic-wall inversion rank is the monomial weight

```text
wt(p_i)=2n-1-2i,       wt(r_i)=2n-2-2i.               (1)
```

Thus it defines an honest one-parameter coefficient degeneration, not only
a combinatorial ordering.

## 2. Exact A=1 failure

At `A=1`, take all 495 orbit maximal minors and retain the lowest-weight
part of each minor separately. There are 408 nonzero minors. At each of
`q=-2,-1,2,3`, their initial forms have total rank only

```text
8 / 22.
```

Across weights `rho=0,...,8`, the target dimensions and raw-initial ranks
are

```text
target:       1 1 2 3 4 4 4 2 1
initial rank: 1 1 2 2 1 1 0 0 0.                     (2)
```

In particular no raw minor has a leading term in the top three tableau
weights. This is stable across the tested nondegenerate spectral ratios.

## 3. Corrected straightening object

The full minor span is nevertheless the complete 22-dimensional target
after localizing at `q(q-1)`. Therefore the missing high-weight initial
vectors arise only after linear combinations cancel lower-weight terms.
The relevant initial module is the initial module of the **saturated
Plucker span**, not the span of the initial forms of the displayed minors.

This rules out a direct SAGBI proof using orbit minors as generators. A
successful Rees proof must run a Plucker Buchberger/straightening process:
form combinations with equal lower tableau symbols, cancel them, and retain
the new higher symbol. Semi-infinite Plucker relations are relevant exactly
because they organize these cancellations.

The A=1 structural chart determinant `-q^8(q-1)^25` proves that this
saturation reaches every tableau symbol in the base case without additional
localization. The uniform problem is to construct those cancellation chains
recursively while controlling their Fitting ideal, rather than inverting the
entire coefficient matrix.

`computations/a1_tableau_initial_minor_audit.py` reproduces (2).
