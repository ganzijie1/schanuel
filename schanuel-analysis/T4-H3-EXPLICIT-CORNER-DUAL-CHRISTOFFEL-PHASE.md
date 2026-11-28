# Explicit corner dual and the arithmetic Christoffel phase

Date: 2026-11-28

## 0. Verdict

Let `A=A_s` be the half-quadratic confluent jet matrix, let
`K_s=ker_Z A`, and put

```text
P_s=I-A^t(AA^t)^(-1)A.
```

The vector

```text
xi_s=P_s e_(s-1,s-1)                                (0.1)
```

is an explicit member of `K_s^*` for every `s`; no lattice reduction or
existential geometry-of-numbers step is used.  Exact computation for
`2<=s<=10` shows that from `s=4` onward it is the strongest member of the
entire coordinate-projector family `P_s e_(j,r)`.  For `5<=s<=10` it gives a
strict quadratic-scale lower bound for every integral endpoint certificate.

```text
CORNER_DUAL_MEMBERSHIP_ALL_S:                       PROVED
CORNER_IS_BEST_COORDINATE_S4_TO_S10:                EXACT_VERIFIED
CORNER_PHASE_EQUALS_WEIGHT_S4_TO_S10:               EXACT_VERIFIED
FINITE_S_CORNER_HEIGHT_LOWER_BOUND_S5_TO_S10:       PROVED
ASYMPTOTIC_POSITIVE_CORNER_GAP:                     NOT_PROVED
ANCHORED_TYPE_I_HP_LITTLE_O_S2:                     OPEN
SCHANUEL_PROVED:                                    FALSE
```

This is stronger structural evidence than the previous LLL scan because
(0.1) is a canonical all-`s` family.  It is not yet an asymptotic no-go.  The
remaining theorem is an arithmetic Christoffel separation estimate comparing
the norm of (0.1) with the fractional part of one Hermite extrapolation
weight.

## 1. Exact identities

Write `a_s` for the column of `A_s` indexed by `(j,r)=(s-1,s-1)`, and
`b_s=(s^h)_(h<N)`.  Since `P_s` is the orthogonal projector onto
`ker_R A_s`,

```text
||xi_s||_2^2=1-a_s^t(AA^t)^(-1)a_s.                 (1.1)
```

Every element of `K_s^*` is `P_s z` for an integral `z`; hence (0.1) is in
the dual lattice.  If `c` is any integral solution of `A_s c=-b_s`, its
endpoint phase against (0.1) is, up to sign,

```text
theta_s=dist(a_s^t(AA^t)^(-1)b_s,Z).                (1.2)
```

Therefore Cauchy--Schwarz gives the exact lower bound

```text
||c||_infinity >= theta_s/(s ||xi_s||_2).           (1.3)
```

If `C_s` is `A_s` with its corner column deleted, the matrix determinant
lemma rewrites (1.1) as the Gram determinant ratio

```text
||xi_s||_2^2=det(C_s C_s^t)/det(A_s A_s^t).         (1.4)
```

Thus the norm side is a complementary Christoffel/leverage quantity, while
(1.2) is the fractional part of the minimum-Euclidean-norm Hermite
extrapolation weight at the missing corner jet.

There is a sharper one-quantity formulation.  Put

```text
H_s=C_s C_s^t,
u_s=a_s^t H_s^(-1)b_s,
v_s=a_s^t H_s^(-1)a_s.
```

Sherman--Morrison gives

```text
||xi_s||_2^2=1/(1+v_s),
w_s=a_s^t(A_sA_s^t)^(-1)b_s=u_s/(1+v_s),

w_s^2/||xi_s||_2^2
 =b_s^t(H_s^(-1)-(A_sA_s^t)^(-1))b_s.              (1.5)
```

When `0<w_s<1/2`, one has `theta_s=w_s`, so the square of the exact
phase-to-norm obstruction is the Christoffel energy decrement in (1.5).
Equivalently, it is the decrease in the squared minimum coefficient norm for
exact endpoint extrapolation when the missing corner jet is restored.  This
reduces the asymptotic problem to one positive scalar rather than two
unrelated estimates.

## 2. Exact finite data

All displayed logarithms are computed from exact rational numbers and only
rounded for presentation.

| `s` | corner weight | `log ||xi_s||/s^2` | `log theta_s/s^2` | `log(theta_s/||xi_s||)/s^2` | lower exponent after `/s` |
|---:|---:|---:|---:|---:|---:|
| 2 | 0.600000 | -0.063853 | -0.229073 | -0.165219 | -0.338506 |
| 3 | 0.686217 | -0.058022 | -0.128784 | -0.070762 | -0.192830 |
| 4 | 0.435864 | -0.114868 | -0.051901 | 0.062967 | -0.023676 |
| 5 | 0.173320 | -0.137067 | -0.070105 | 0.066962 | 0.002585 |
| 6 | 0.116872 | -0.161647 | -0.059630 | 0.102017 | 0.052246 |
| 7 | 0.052875 | -0.149440 | -0.059996 | 0.089444 | 0.049731 |
| 8 | 0.034880 | -0.160017 | -0.052435 | 0.107582 | 0.075091 |
| 9 | 0.012513 | -0.162595 | -0.054087 | 0.108509 | 0.081382 |
| 10 | 0.006537 | -0.167552 | -0.050302 | 0.117250 | 0.094224 |
| 11 | 0.002818 | -0.167998 | -0.048527 | 0.119471 | 0.099654 |
| 12 | 0.001639 | -0.169617 | -0.044540 | 0.125077 | 0.107821 |
| 13 | 0.000820 | -0.167250 | -0.042050 | 0.125199 | 0.110021 |
| 14 | 0.000499 | -0.167076 | -0.038791 | 0.128285 | 0.114820 |

Every coordinate projector has nonzero endpoint phase for `2<=s<=10`.
The corner coordinate is best among all `s^2` coordinate projectors for
`4<=s<=10`.  In particular, (1.3) is already exponentially greater than one
on the `s^2` scale for `5<=s<=10`.

The corner row alone was additionally checked through `s=14`.  These extra
rows do not assert optimality among all coordinates, but their exact positive
gap reaches `0.128285 s^2` before the harmless `/s` loss.

For `4<=s<=10`, exact rational comparison gives

```text
0<a_s^t(A_sA_s^t)^(-1)b_s<1/2.
```

Hence `theta_s` equals the corner weight itself on the full checked range;
there is no modular near-integer cancellation in these cases.  Proving this
inequality eventually for all `s` would turn the phase side into a purely
analytic minimum-norm extrapolation asymptotic.

The norm exponent is numerically compatible with a limit near
`-log(2)/4`, while the phase exponent appears substantially less negative.
Neither observation is promoted to a theorem.

## 3. New precise target

To refute the proposed anchored little-`o(s^2)` inequality it would suffice
to prove

```text
liminf_(s->infinity) (log theta_s-log ||xi_s||_2)/s^2 > 0.   (3.1)
```

The norm part can be attacked through (1.4), confluent Gram determinants,
Sobolev Christoffel functions, or the already visible two-minor asymptotics.
The first target is to prove that the corner weight stays in `(0,1/2)` for
all sufficiently large `s`.  If that holds, no modular estimate is needed:
one estimates the single Christoffel energy decrement in (1.5).
Without that sign-and-range theorem, the fallback arithmetic target is a
non-cancellation lower bound for the rational cofactor modulo the Gram
determinant; a denominator estimate alone has the wrong direction.

Conversely, any proof of a subquadratic endpoint height must explain why the
positive gap in the canonical family (0.1) eventually closes.  The endpoint
cannot be declared to avoid all short dual directions.

## 4. Reproduction

Run

```powershell
python computations/check_t4_h3_coordinate_projector_phase_scan.py
```

The checker constructs one rational Gram inverse at a time, verifies every
coordinate phase exactly, and discards it before advancing to the next `s`.
Use `--extended` to recompute the slower corner-only rows `s=11,...,14`.
