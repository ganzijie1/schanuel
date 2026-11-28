# Endpoint short-dual phase scan at half-quadratic order

Date: 2026-11-28

## 0. Verdict

For the literal endpoint system

```text
A_s c=-b_s,
A_s(h;(j,r))=(h)_r j^(h-r),
b_s(h)=s^h,                 0<=h<floor(s^2/2),
K_s=ker_Z A_s,
```

short vectors of `K_s^*` were generated for `4<=s<=10` by exact-denominator
LLL.  Every reported vector was then verified exactly to lie in `K_s^*`.
Its endpoint phase and the resulting height lower bound were also computed
by integer arithmetic.

None of the eight shortest rows in each reduced dual basis has zero endpoint
phase.  More significantly, for every tested `s` at least one of these eight
vectors gives a rigorous positive lower bound

```text
H(c) >= dist(<xi,c>,Z)/(s ||xi||_2).                (0.1)
```

The normalized logarithm of the best Euclidean ratio among the eight rows is
between `0.0846` and `0.1738` for all tested `s`; after the factor `s` in
(0.1), it remains positive.  Thus the endpoint does **not** simply annihilate
the observed short dual directions.

This finite scan does not prove an asymptotic quadratic lower bound.  LLL is
used only to generate candidates, and the eight-row selection is not an
all-vector optimization.  In particular, no conclusion about
`log H=o(s^2)` follows from seven values of `s`.

```text
DUAL_CANDIDATE_MEMBERSHIP_S4_TO_S10:                 EXACT_VERIFIED
EIGHT_SHORTEST_LLL_BASIS_PHASE_ZERO_COUNT:           ZERO
LLL_CANDIDATES_EQUAL_GLOBAL_SHORTEST_S6_TO_S10:       NOT_CLAIMED
FINITE_S_ENDPOINT_HEIGHT_LOWER_BOUNDS:                PROVED
ASYMPTOTIC_QUADRATIC_ENDPOINT_LOWER_BOUND:            NOT_PROVED
ANCHORED_TYPE_I_HP_LITTLE_O_S2:                       OPEN
SCHANUEL_PROVED:                                      FALSE
```

## 1. Exact construction

Let `B_s` be a saturated integer row basis of `K_s`, obtained from a
transforming HNF and then unimodularly LLL-reduced.  Put

```text
H_s=B_s B_s^t.
```

The rows of

```text
H_s^(-1) B_s                                             (1.1)
```

form a basis of `K_s^*`.  Let `D_s` clear all denominators in (1.1), and
apply integer LLL to `D_s H_s^(-1)B_s`.  If `v` is an output row, the
candidate is

```text
xi=v/D_s.                                             (1.2)
```

The checker does not trust LLL for membership.  It verifies directly that
all entries of `v B_s^t` are divisible by `D_s`, hence that
`<xi,K_s>` is integral.

At each `s`, one HNF also supplies an exact integer solution `c_0` of
`A_s c_0=b_s`.  The sign differs from the displayed endpoint convention but
does not change phase distance.  Since every two endpoint solutions differ
by an element of `K_s`,

```text
dist(<xi,c>,Z)=dist(<xi,c_0>,Z)                      (1.3)
```

for every integral endpoint solution `c` of either fixed sign.  For (1.2),
both norm and phase use the same denominator:

```text
||xi||_2=sqrt(sum v_i^2)/D_s,
dist(<xi,c_0>,Z)=p(v)/D_s,
p(v)=min((v.c_0) mod D_s, D_s-(v.c_0) mod D_s).     (1.4)
```

Consequently

```text
dist(<xi,c_0>,Z)/||xi||_2
 =p(v)/sqrt(sum v_i^2).                              (1.5)
```

The huge common denominator cancels exactly.

## 2. Rigorous lower bound from a candidate

For any endpoint solution `c`, choose the representative of
`<xi,c>` modulo integers with least absolute value.  Cauchy--Schwarz gives

```text
dist(<xi,c>,Z) <= |<xi,c>| <= ||xi||_2 ||c||_2.
```

Since `c` has `s^2` coordinates,

```text
H(c)=||c||_infinity
 >=dist(<xi,c>,Z)/(s ||xi||_2).                     (2.1)
```

All quantities in (2.1) are exact through (1.4).  This proves the finite-`s`
bounds independently of the quality of LLL.

## 3. Numerical summary of exact certificates

The following entries are logarithms of exact rational/algebraic quantities;
rounding is for display only.

| `s` | rank `K_s` | digits of `D_s` | `log ||xi_short||/s^2` | best `log(phase/||xi||)/s^2` | best `log H` lower exponent after `/s` |
|---:|---:|---:|---:|---:|---:|
| 4 | 8 | 18 | -0.309963 | 0.087127 | 0.000484 |
| 5 | 13 | 43 | -0.286509 | 0.108646 | 0.044268 |
| 6 | 18 | 113 | -0.345052 | 0.173736 | 0.123965 |
| 7 | 25 | 207 | -0.375402 | 0.086838 | 0.047126 |
| 8 | 32 | 375 | -0.403157 | 0.084622 | 0.052131 |
| 9 | 41 | 611 | -0.362207 | 0.090445 | 0.063318 |
| 10 | 50 | 995 | -0.405989 | 0.108323 | 0.085298 |

The shortest displayed row means the shortest among the LLL basis rows, not
the global first minimum.  For `s=4,5`, the first row agrees with the exact
rank-one minima already certified in the all-rank small-`s` audit.  No such
optimality is asserted for `s>=6`.

## 4. Interpretation

Two naive endpoint-escape scenarios are ruled out by the data through
`s=10`:

1. all readily visible exponentially short dual vectors have phase zero;
2. their nonzero phases are automatically negligible relative to their
   norms.

The first is false exactly: the phase-zero count is zero among all reported
rows.  The second is false for the best reported row because (1.5) is already
exponentially greater than one on the tested scale.

What remains open is asymptotic.  A proof of a quadratic endpoint lower bound
would require an explicit family `xi_s` with

```text
liminf (1/s^2) log(
  dist(<xi_s,c_0>,Z)/||xi_s||_2
) >0.                                                (4.1)
```

Conversely, a proof of subcritical endpoint height must explain why every
such apparent obstruction eventually disappears or can coexist with a
short anchor-one certificate.  The next useful computation is to identify
the algebraic pattern of the best LLL rows and attempt to replace LLL by a
closed dual-vector construction.

## 5. Reproduction

Run

```powershell
python computations/check_t4_h3_endpoint_short_dual_phase_scan.py
```

The checker processes one `s` at a time and retains no cross-`s` matrices.
It verifies saturation, exact endpoint solvability, dual membership, exact
nonzero phases, the denominator cancellation, deterministic rounded
summaries, and the report status markers.
