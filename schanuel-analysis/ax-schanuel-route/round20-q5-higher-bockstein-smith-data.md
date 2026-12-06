# Q=5 higher-Bockstein Smith profiles

## Status

`EXACT FINITE CERTIFICATES` for the level-five vertical sheet pair, both
starting weights `K=6,48`, and `p=31,37,41,43,47`.  One genuine residual
factor occurs at `(p,K)=(41,48)`.

## 1. Identifying the vertical pair

The short coordinate is `x_L=X+1/6`.  In the packet ordering

\[
 T_0=-1/6,\qquad T_1=5/6,\qquad T_2=-2/3,
\]

the corresponding Legendre roots at the test point are `0,1,lambda`.
At the cusp `lambda -> 0`, the roots `0` and `lambda` collide and become the
two Tate sheets over `+q^(1/2)` and `-q^(1/2)`.  Thus sheets `02` are the
vertical pair of Note 485; sheet `1` is horizontal.

All five tested primes are away from `2*3*5`, the curve discriminant is `9`,
and direct point counts give

| `p` | 31 | 37 | 41 | 43 | 47 |
|---:|---:|---:|---:|---:|---:|
| `a_p` | -4 | 2 | 2 | 4 | -8 |

Hence every reduction is good and ordinary.  The degree-24 vertical packet
product is square-free modulo every tested prime, so no result below comes
from a division-fibre collision or packet discriminant.

## 2. Residue-class profiles

Put

\[
 t_p=\frac{p-1}{\gcd(6,p-1)}.
\]

For each row class `c mod t_p`, let `L_c` be its number of rows among the
24-row window.  Direct DVR Smith elimination gives the following rectangular
class profiles for both `K=6` and `K=48`:

| `p` | `t_p` | class lengths | Smith profile in each class | `E_p` |
|---:|---:|---|---|---:|
| 31 | 5 | `5,5,5,5,4` | four `0,1,2,3,4`; one `0,1,2,3` | 46 |
| 37 | 6 | `4,4,4,4,4,4` | six `0,1,2,3` | 36 |
| 41 | 20 | four `2`; sixteen `1` | four `0,1`; sixteen `0` | 4 |
| 43 | 7 | `4,4,4,3,3,3,3` | three `0,1,2,3`; four `0,1,2` | 30 |
| 47 | 23 | one `2`; twenty-two `1` | one `0,1`; twenty-two `0` | 1 |

Thus every individual periodic class has exactly

\[
 0,1,\ldots,L_c-1,
 \qquad E_p=\sum_c {L_c\choose2}.                                \tag{2.1}
\]

This verifies genuine higher pages through exponent four at `p=31`.

## 3. Full 24 by 24 profiles

For `K=6`, and for `K=48` except at `p=41`, combining the residue classes
introduces no new dependence.  The full profile is the sorted union of the
class profiles and its determinant valuation is exactly `E_p`.

At `p=41,K=48`, however, the vertical pair has

\[
 (0^{20},1^3,2^1),\qquad v_{41}(\det C)=5=E_{41}+1.              \tag{3.1}
\]

Every individual class still has its expected profile.  The extra factor is
therefore a one-dimensional dependence among the first associated-graded
rows of different residue classes, precisely a residual
`v_p(det B)` in the Katz--Mahler factorization of Note 487.

The anomaly is sheet-sensitive.  At the same `p=41,K=48`,

| sheets | full profile | residual `delta_p` |
|---|---|---:|
| `01` | `(0^20,1^4)` | 0 |
| `02` (vertical) | `(0^20,1^3,2)` | 1 |
| `12` | `(0^20,1^4)` | 0 |

Since the vertical packet is square-free modulo 41, this is an evaluation
Fitting factor, not division discriminant and not the universal derivation
recurrence by itself.

## 4. Factorials are not the Smith profile

The sums of the mechanical row-factorial valuations are:

| `p` | 31 | 37 | 41 | 43 | 47 |
|---:|---:|---:|---:|---:|---:|
| `K=6` | 46 | 36 | 33 | 30 | 27 |
| `K=48` | 78 | 64 | 57 | 54 | 48 |

These should be compared with actual determinant valuations
`46,36,4,30,1` for `K=6` and `46,36,5,30,1` for `K=48`.  The equality at a
few small-weight cases is accidental alignment.  Mechanical division by
`(k-1)!` is not an integral basis change; the periodic Hasse/Bockstein
filtration is the relevant lattice.

## 5. Reproduction

Run:

```powershell
python ax-schanuel-route\check-q5-higher-bockstein-smith.py
```

The checker constructs the packet polynomials and recurrence exactly over
`QQ`, then performs valuation-pivoted DVR elimination modulo `p^8` and
independently modulo `p^10`.  Every reported exponent is below the truncation
precision and both computations agree, so the profiles are exact.
