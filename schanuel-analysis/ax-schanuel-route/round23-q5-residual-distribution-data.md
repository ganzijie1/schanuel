# Q=5 residual distribution in weight and prime directions

## Status

`EXACT FINITE SCAN` for the level-five vertical pair `02`.  In the stable
range `p>n=24`, residuals are sparse and every observed nonzero residual has
order one.  At `p=41`, one weight component shows evidence consistent with
`mu=1` and one simple `lambda`-zero, but this is not yet an Iwasawa theorem.

## 1. Cached modular method

The checker constructs the level-five packet product once.  For each prime
it generates the recurrence polynomials `R_m` coefficientwise modulo `p^N`
up to the largest requested weight, then caches them.  Every weight window
only selects its 24 indices and performs monic reduction modulo the degree-24
vertical packet.

This avoids rebuilding rational division polynomials or rational recurrence
rows for each weight.  The reported Smith exponents lie strictly below the
chosen precision `N=max_c(L_c)+8`.

## 2. The p=41 weight scan

For every even `K` from 4 through 120, the Kummer volume is `E_41=4`.
Only three weights have nonzero residual:

| `K` | Smith profile | `delta_41` |
|---:|---|---:|
| 8 | `(0^20,1^3,2)` | 1 |
| 48 | `(0^20,1^3,2)` | 1 |
| 88 | `(0^20,1^3,2)` | 1 |

Thus the exceptions are exactly `K=8 mod 40` in this interval.

The longer component scan uses

\[
 K=8+40j,qquad 0\leq j\leq40.                                  \tag{2.1}
\]

All 41 values have `delta>=1`.  Forty have `delta=1`; the unique exception
is

\[
 j=15,\qquad K=608,\qquad
 \operatorname{Smith}_{41}=(0^{20},1^3,3),\qquad \delta_{41}=2. \tag{2.2}
\]

The control component `K=6+40j`, for the same 41 values of `j`, has
`delta=0` throughout.

For a one-variable weight-space determinant, this pattern is exactly what
one expects from content `mu=1` on the component `K=8 mod 40`, multiplied by
a distinguished factor with one simple root `j=15 mod 41`.  It does not
prove that interpretation: proving it requires the integral Katz determinant
and a lift scan along `j=15 mod 41^r`.

## 3. Stable prime scan

For every prime `7<=p<200`, the checker verifies packet square-freeness and
counts curve points.  The supersingular primes `23` and `191` are excluded.
There are no division-discriminant failures among the tested primes.

Restricting to the stable range `p>24` leaves 36 ordinary good primes and 72
matrices at `K=6,48`.  Only three residuals are nonzero:

| `p` | `K` | `E_p` | actual valuation | `delta_p` |
|---:|---:|---:|---:|---:|
| 41 | 48 | 4 | 5 | 1 |
| 59 | 6 | 0 | 1 | 1 |
| 163 | 48 | 0 | 1 | 1 |

All other 69 stable matrices have `delta_p=0`.  Thus the observed incidence
is `3/72`, and every exceptional determinant has only a simple additional
factor.

The weight periodicity persists in short follow-up scans:

\[
\begin{array}{c|c|c}
p&\text{tested weights}&\delta_p\\ \hline
59&6,64,122,180\ (K=6\bmod58)&1,1,1,1\\
163&48,210,372\ (K=48\bmod162)&1,1,1.
\end{array}                                                       \tag{3.1}
\]

These are consistent with residual factors supported on individual tame
weight components, but the samples do not distinguish constant content from
a higher-conductor distinguished factor at `59` or `163`.

## 4. Small primes are not Katz residual data

For completeness, the nonzero signed raw differences below the stable range
are

| `p` | `delta(K=6)` | `delta(K=48)` |
|---:|---:|---:|
| 7 | 3 | 42 |
| 11 | 1 | 1 |
| 13 | -6 | 0 |
| 19 | -2 | 0 |

The negative values at `13` and `19` prove that raw derivative Smith volume
minus `E_p` is not the saturated Katz residual there.  Factorial/Hasse
normalization and the lower endpoint of the derivative window interfere.
Consequently none of these four primes is included in the sparsity or
Weierstrass-order interpretation above.

## 5. Reproduction

Run:

```powershell
python ax-schanuel-route\check-q5-residual-distribution.py
```

The complete scan, including the 82 long-component weight tests and the
ordinary-prime audit, runs from the modular cache without unbounded rational
recomputation.
