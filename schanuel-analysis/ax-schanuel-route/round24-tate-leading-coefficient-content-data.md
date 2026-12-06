# Round 24: global lowest-q coefficient and fixed-fiber residuals

## Scope

This note audits the lowest Cauchy--Binet coefficient in Note 485.  It asks
whether the exceptional fixed-fiber residual primes `41,59,163` can be the
integral content of the global two-vertical-sheet determinant.  All
factorizations are exact; the accompanying checker prints the complete prime
factorization, including primes above `200`.

## 1. Exact lowest coefficient

Put `n=Q^2-1` and use the unique lowest frequency set
`M_0={1,...,n}`.  Up to sign and a root of unity, its coefficient is

\[
 L_{Q,K}=A_{Q,K}\,B_Q,
 \qquad
 A_{Q,K}=\prod_{m=1}^{n}m^{K-1}
              \prod_{1\leq a<b\leq n}(b^6-a^6),                 \tag{1.1}
\]

where `B_Q` is the product of `(Q-1)/2` standard Fourier determinants of
size `2Q` and the terminal cosine determinant

\[
 C_Q=(2\cos(\pi mk/Q))_{1\leq m,k\leq Q-1}.                    \tag{1.2}
\]

For

\[
 S(r)=\sum_{k=1}^{Q-1}\cos(\pi rk/Q),
\]

one has `S(0)=Q-1`, `S(r)=-1` for nonzero even `r mod 2Q`, and
`S(r)=0` for odd `r`.  Hence `C_QC_Q^t` splits by row parity into two
copies of `2Q I-4J`, of size `(Q-1)/2`.  Therefore

\[
 \det(C_Q)^2=4(2Q)^{Q-3},\qquad
 |\det C_Q|=2(2Q)^{(Q-3)/2}.                                   \tag{1.3}
\]

In `K_Q=Q(zeta_{2Q})`, of degree `Q-1`, each standard Fourier block has
absolute norm `(2Q)^{Q(Q-1)}`.  Consequently

\[
 |N_{K_Q/\mathbf Q}(L_{Q,K})|
 =A_{Q,K}^{Q-1}\,|N(B_Q)|.                                     \tag{1.4}
\]

The source-column norms are:

| `Q` | Fourier-block part | terminal part | total `|N(B_Q)|` |
|---:|---:|---:|---:|
| 5 | `10^40` | `20^4` | `2^48 5^44` |
| 7 | `14^126` | `392^6` | `2^144 7^138` |
| 11 | `22^550` | `(2*22^4)^10` | `2^600 11^590` |

Thus no source-column block contributes `41`, `59`, or `163`.

## 2. Exact row-factor audit

The following table lists every prime at most `200` in `A_{Q,K}`.  The
checker emits the complete factorization (87 primes for `Q=5`, 275 primes
for `Q=7`).

| case | factorization of `A_{Q,K}` for `p<=200` |
|---|---|
| `Q=5,K=6` | `2^924 3^541 5^158 7^271 11^54 13^134 17^27 19^86 23^18 29^10 31^49 37^38 41^4 43^30 47^1 61^19 67^17 73^15 79^15 97^12 103^11 109^11 127^8 139^8 151^8 157^6 163^6 181^6 193^5 199^5` |
| `Q=5,K=48` | `2^1848 3^961 5^326 7^397 11^138 13^176 17^69 19^128 23^60 29^10 31^49 37^38 41^4 43^30 47^1 61^19 67^17 73^15 79^15 97^12 103^11 109^11 127^8 139^8 151^8 157^6 163^6 181^6 193^5 199^5` |
| `Q=7,K=6` | `2^3752 3^2224 5^696 7^1114 11^228 13^546 17^126 19^359 23^90 29^62 31^208 37^172 41^39 43^143 47^30 53^22 59^19 61^94 67^86 71^13 73^75 79^68 83^7 89^4 97^48 103^45 109^43 127^36 139^33 151^31 157^28 163^28 181^25 193^24 199^23` |

In particular:

| case | `v_41(A)` | `v_59(A)` | `v_163(A)` | valuations in raw norm |
|---|---:|---:|---:|---:|
| `Q=5,K=6` | 4 | 0 | 6 | `(16,0,24)` |
| `Q=5,K=48` | 4 | 0 | 6 | `(16,0,24)` |
| `Q=7,K=6` | 39 | 19 | 28 | `(234,114,168)` |

The equal `Q=5` values at `K=6,48` are forced: changing the weight only
multiplies (1.1) by `(24!)^42`, whose prime divisors are at most `23`.

## 3. Comparison with the fixed fiber `lambda=-1/2`

The exact `Q=5` fixed-fiber audit of Round 23 found residual `+1` only at

\[
 (p,K)=(41,48),(59,6),(163,48).                                 \tag{3.1}
\]

This pattern cannot be the raw global row content:

- `41` occurs in `A_{5,K}` with valuation `4` at both weights, whereas the
  fixed-fiber residual occurs only at `K=48` and has valuation `1`;
- `59` does not divide `A_{5,K}` at either weight, but occurs at the fixed
  fiber for `K=6`;
- `163` occurs in `A_{5,K}` with valuation `6` at both weights, whereas the
  fixed-fiber residual occurs only at `K=48` and has valuation `1`.

One must not infer global primitive content merely by formally removing the
explicit factors in (1.1).  Such a conclusion requires a single integral
coefficient lattice on which the proposed common divisor is defined and a
proof that the resulting section remains integral.  That saturation has not
yet been constructed here.

There are also direct coefficient-level witnesses, which avoid relying only
on this normalization statement.

### The forced `p=41` Bockstein

Modulo `41`, the nonzero sixth-power image has size only `20`, so any 24-row
alternant has at least four collisions.  For `M_0={1,...,24}` the only
colliding pairs are

\[
 (17,24),(18,23),(19,22),(20,21).
\]

Each difference has valuation exactly one.  The four quotients

\[
 \frac{b^6-a^6}{41}\pmod {41}
   =2,35,2,13
\]

have product `16 mod 41`.  Both ten-frequency blocks are complete residue
systems modulo `10`, and `det(C_5)=+-20`, so all phase factors are units.
Thus `M_0` attains the forced lower bound `v_41=4`, and its *summand-level*
four-fold Bockstein quotient is a `41`-adic unit.  This does **not** yet
define a canonical division by `41^4` on the global integral q-series or its
coefficient lattice.  Consequently it is evidence against identifying the
fixed-fiber residual at `(41,48)` with this particular lowest-term factor,
but it is not a proof that `41` is absent from primitive global content.

### Unit Cauchy--Binet summands at `p=163`

Here the sixth-power image has size `27>24`.  The ordered frequency set

```text
1,2,3,4,
36,42,43,50,51,54,55,57,68,79,
96,98,99,102,107,110,111,124,125,153
```

has 24 pairwise distinct sixth powers modulo `163`.  Frequencies 5--14 and
15--24 in the ordered list each form a complete residue system modulo `10`,
so both Fourier phase determinants are nonzero; the terminal frequencies
remain `1,2,3,4`, with determinant `+-20`.  This proves only that this
individual Cauchy--Binet **summand** has unit leading factor.

It is not isolated at its q-exponent.  For example, the distinct set

```text
1,2,3,4,
22,36,43,50,51,54,55,57,68,79,
98,99,102,107,110,111,124,125,153,156
```

also has 24 distinct sixth powers and both complete phase blocks, and has
the same weighted leading exponent: multiplying the exponent by `10` gives
`2780` for both sets.  Hence the actual q-series coefficient at that degree
is a sum of multiple Cauchy--Binet terms.  They may cancel modulo `163`.
Until the complete exponent fiber is enumerated and summed, this witness
does **not** prove that any actual q-series coefficient is a `163`-adic unit
or that `163` is absent from global content.

The rigorous conclusions are therefore asymmetric.  Prime `59` is excluded
from global content because the *unique lowest-q coefficient itself* is a
unit at `59`.  For `41` and `163`, the mismatch with the weight-dependent
fixed-fiber residuals is strong evidence for a specialization phenomenon,
but the present computation does not yet exclude primitive global content.
That requires, respectively, a global integral Bockstein/saturation and an
exact sum over complete equal-exponent fibers.  Calling the residuals an
identified specialization divisor additionally requires an integral
two-parameter model and local equation.

## Reproduction

Run:

```text
python ax-schanuel-route/check-tate-leading-coefficient-content.py
```

The checker uses only integer arithmetic, verifies (1.3) for `Q=5,7,11`,
prints every prime factor of the requested `Q=5,7` row factors, and asserts
all displayed special valuations.  Its `p=163` assertions deliberately stop
at the summand level and exhibit the equal-exponent nonuniqueness.

## Subsequent resolution

Round 25 performs the missing collected-series computation rather than an
individual-summand check.  It finds
`det M_6=147t^620+O(t^621)` and
`det M_48=130t^620+O(t^621)` modulo `163`.  Thus the cancellation warning in
this Round 24 note was necessary, but `163` is ultimately excluded from the
global collected-series content in both cases.  Note 500 also supplies the
global ordinary relative Bockstein lattice required to interpret the four
forced powers at `41`.
