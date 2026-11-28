# Local Fitting valuations at the spectral scale

## 1. Truncated Toeplitz formula

Let the coefficient map near a spectral parameter value be

```text
Phi(q): S[[q]] -> F[[q]],       rank(F)=N,
```

and let its local Smith exponents be `e_1,...,e_N`.  Reduce the map modulo
`q^k` and write `T_k(Phi)` for its block-Toeplitz matrix. Then

```text
d_k := dim coker T_k(Phi) = sum_i min(k,e_i),          (1)
d_k-d_(k-1) = #{i:e_i>=k}.                             (2)
```

Thus ordinary finite-field ranks of `T_k` determine the complete local Smith
histogram without constructing a huge integer Smith form.

## 2. Exact A=1 calibration

`computations/a1_local_fitting_valuation.py` processes all 495 maximal minors.
Over `F_1000003` it gives at `q=0`

```text
rank 22,
Smith exponents: 0^15, 1^6, 2^1,
total valuation: 8.                                      (3)
```

This agrees with both the symbolic factor `q^8` and the integral Smith form
at the numerical specialization `q=2`:

```text
1^15, 2^6, 4^1.
```

At the collision point `q=1`, the full Fitting valuation is 14, with local
exponents `0^12,1^6,2^4`.  A previously selected single chart had collision
order 25, so the chart cover removes eleven spurious collision orders.

## 3. A=2 Toeplitz ranks

`computations/a2_local_smith_toeplitz.py` scans all 18564 maximal minors. At
`q=0` the results through order six are

```text
k                 1     2     3     4     5     6
rank T_k          85   223   414   615   824  1034
target dim       211   422   633   844  1055  1266
d_k              126   199   219   229   231   232
d_k-d_(k-1)      126    73    20    10     2     1.     (4)
```

Consequently the local Smith exponents have the form

```text
0^85, 1^53, 2^53, 3^10, 4^8, 5^1, 6^1.               (5)
```

The orders through six were first obtained independently from the Toeplitz
ranks. `computations/a2_exact_local_smith_jit.py` then processed all 18564
polynomial minor rows with precision 15 and a JIT weak-Popov reducer. It gives
rank 211, maximum exponent 6, and exactly the histogram (5). Therefore

```text
v_q(Fitt_0(coker Phi_2)) = 232.                         (6)
```

Two fully interpolated Plucker charts have common `q`-order 240. Hence the
complete chart family removes eight additional orders even at the structural
spectral divisor; the common order of two charts is not the full Fitting
order.

## 4. Arithmetic meaning

At the numerical spectral ratio `q=2`, reduction modulo 2 has rank only 21
of 211.  This is compatible with (5): many genuine powers of the spectral
scale occur and cannot be removed by changing Plucker charts.  They are
structural localization costs, unlike the chart-dependent factor `q^2+1`.

The finite-truncation adelic estimate must therefore charge a spectral-scale
valuation whose size grows with the flag space.  Treating the cost as a fixed
constant would be incorrect.  Formula (1) gives a scalable way to derive the
correct cost from the height-filtered map.

There is nevertheless a uniform normalized upper bound that does not require
the full Smith histogram. Every coefficient of an orbit maximal minor has
spectral degree at most `D=4B(A+1)`. Once the coefficient map has generic
rank `N`, one nonzero `N`-row chart has determinant degree at most `ND`, so
the full local Fitting valuation is at most `ND`. Thus the determinant-line
cost per target dimension is at most `4B(A+1)`. See
`SPECTRAL-FITTING-DEGREE-BOUND.md`.
