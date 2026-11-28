# Half-quadratic anchored Hermite--Pade certificate scan

Date: 2026-11-28

## 0. Verdict

For the exact main-scale system

```text
N=floor(s^2/2),
A_s c=b_s,
(A_s)_(h;(j,r))=(h)_r j^(h-r),
(b_s)_h=s^h,
```

an HNF kernel followed by an anchored LLL embedding produces the following
literal integral certificates:

| `s` | `N` | certified `H=max|c_(j,r)|` | `log H/s^2` | support |
|---:|---:|---:|---:|---:|
| 2 | 2 | 1 | 0 | 2 |
| 3 | 4 | 1 | 0 | 5 |
| 4 | 8 | 4 | 0.08664340 | 12 |
| 5 | 12 | 13 | 0.10259797 | 22 |
| 6 | 18 | 638 | 0.17939829 | 34 |
| 7 | 24 | 2845 | 0.16231262 | 49 |
| 8 | 32 | 172930 | 0.18844753 | 62 |
| 9 | 40 | 5936162 | 0.19255029 | 79 |
| 10 | 50 | 520084918 | 0.20069503 | 100 |
| 11 | 60 | 74184366507 | 0.20685801 | 121 |
| 12 | 72 | 24445566967483 | 0.21407965 | 142 |

Every vector is checked by exact integer multiplication.  These are upper
bounds from one deterministic reduction procedure, not proofs of the true
minimum.  In particular, no monotonicity or asymptotic constant may be
inferred from the table.

```text
HALFQUADRATIC_GRADE_ONE_CERTIFICATES_S2_TO_S12:      VERIFIED
ALL_CERTIFICATES_LITERAL_INTEGRAL:                   VERIFIED
LLL_OUTPUT_EQUALS_TRUE_MINIMUM:                      NOT_CLAIMED
OBSERVED_LOG_HEIGHT_O_S2:                            NOT_PROVED
PARAMETERIZED_GLOBAL_STAIRCASE_FORMULA:              OPEN
SCHANUEL_PROVED:                                     FALSE
```

## 1. Construction

Compute a row HNF with transformation

```text
H=U A_s^t.
```

The nonzero HNF rows solve for one integral particular vector `p`; the zero
rows of `H` give an integral kernel basis.  Append one embedding coordinate:

```text
(kernel row,0),       (p,W_s).
```

After LLL, any row whose last coordinate is `+/-W_s` is an endpoint-grade-one
certificate.  The deterministic weights used here are

```text
W_2=...=W_6=100,
W_7=1000, W_8=10000, W_9=100000, W_10=100000000,
W_11=10^11, W_12=10^14.
```

The embedding weight is an algorithmic search parameter only.  It does not
enter the certificate or its reported height.

## 2. Interpretation

For `s>=7` the selected certificate is essentially dense.  This agrees with
the Newton--log audit: low-height endpoint absorption appears to use a global
rectangular staircase rather than a fixed-width top-diagonal fan.

The data through `s=10` were compatible with, but did not prove, a height law near

```text
log H=Theta(s^(3/2) polylog(s)),
```

which would fit between the universal Chebyshev lower bound
`(1-o(1))s^(3/2)` and the current `O(s^2)` CRT upper bound.  They are also
compatible with a positive quadratic asymptotic constant.  The new ratios
at `s=11,12` rise to `0.20685801,0.21407965`; this weakens the former
subquadratic visual heuristic but proves neither alternative.  A theorem
must come from a parameterized construction or a
uniform anchored lattice estimate, not extrapolation of the table.

The data suggest a concrete discovery task: express the LLL vectors in the
Newton--log basis

```text
sum_(r<s)D_r(t)log(1+t)^r=t^s mod t^floor(s^2/2)
```

and search for stable recurrences across `s`.  Any recurrence must retain
integer coefficients and the literal right-hand coefficient one.

## 3. Reproduction

Run

```powershell
python computations/check_t4_h3_halfquadratic_anchored_lll_scan.py
```

The checker reconstructs all eleven certificates and verifies the table using
exact integer arithmetic.
