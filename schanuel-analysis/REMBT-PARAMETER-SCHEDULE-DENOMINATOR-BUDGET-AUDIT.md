# REMBT parameter schedule and denominator-budget audit

## 0. Outcome

The present `52/15` model-height budget does not rule out a REMBT on
factorial or lcm grounds.  There is a concrete half-rank schedule compatible
with the already active node and cutoff scales:

```text
B_N=N^(3/5+o(1)),
T_N=N^(27/20+o(1)),
q_N=2 ceil(T_N/B_N)=N^(3/4+o(1)).                    (0.1)
```

The half-rank inequality is saturated.  A single Newton factorial, a Mahler
lcm, and even the conservative full Mahler or confluent-Vandermonde
determinant costs remain below `52/15`.

This is only a denominator-feasibility result.  It does not construct the
rational edge correspondence, strict mark, bivariate Roy attachment, or
framed Green reciprocity required by REMBT.

## 1. Exponent variables and half rank

Write

```text
q_N=N^(alpha+o(1)),
B_N=N^(beta+o(1)),
T_N=N^(tau+o(1)),                                    (1.1)
```

with nonnegative exponents.  The T4 half-rank condition

```text
q_N >= 2 ceil(T_N/B_N)                               (1.2)
```

requires

```text
tau<=alpha+beta.                                     (1.3)
```

When equality holds, choosing the leading constant in `q_N` to be at least
twice that of `T_N/B_N` proves (1.2) for all sufficiently large `N`; the
explicit ceiling choice in (0.1) proves it identically.

For (0.1),

```text
alpha=3/4, beta=3/5, tau=27/20,
alpha+beta=tau.                                      (1.4)
```

Thus this schedule does not waste interpolation dimensions beyond the
half-rank requirement.

## 2. Three different denominator ledgers

These costs must not be identified.

### 2.1 Rank-one Newton/Mahler exponent

For the Newton basis on consecutive integers through degree `T`, the largest
individual denominator divides `T!`.  The logarithmic cost is

```text
log(T!)=T log T+O(T)=N^(tau+o(1)).                   (2.1)
```

The cleared logarithm/antidifference denominator

```text
L_T=lcm(1,...,T)                                     (2.2)
```

has `log L_T=O(T log T)` elementarily, and in fact `Theta(T)`.  Either way
its `N`-power exponent is `tau`.

Formula (2.1) is the relevant upper bound only after a rank-one constant or
terminal owner has been constructed.  It cannot be substituted for a full
determinant cost without a largest-Smith-factor theorem.

### 2.2 Full Mahler change-of-basis determinant

The triangular change from monomials to
`binom(x,k)`, `0<=k<=T`, has diagonal `1/k!`.  Hence its determinant
denominator is

```text
product_(k=0)^T k!,
log product_(k=0)^T k! = (1/2)T^2 log T+O(T^2).       (2.3)
```

The `N`-power exponent is `2 tau`.

### 2.3 Full confluent Newton determinant

For nodes `0,...,B` with ordinary derivative orders `0,...,q-1`, the square
confluent Vandermonde determinant has absolute value

```text
product_(r=0)^(q-1) (r!)^(B+1)
 * product_(0<=i<j<=B) (j-i)^(q^2).                  (2.4)
```

Its logarithm is

```text
O(B q^2 log q + q^2 B^2 log B)                       (2.5)
 =N^(max(beta+2alpha,2alpha+2beta)+o(1)).
```

For nonnegative `alpha,beta`, the conservative exponent is
`2(alpha+beta)`.  This is a safe full-determinant charge.  It is not a lower
bound on the largest denominator of a selected rank-one inverse row; Smith
cancellation can make that much smaller.

## 3. Feasible region

Requiring both half rank and the conservative full interpolation determinant
to stay on the existing model-height scale gives

```text
tau<=alpha+beta<=26/15,                               (3.1)
```

because `2(26/15)=52/15`.  This is a nonempty polyhedral region.  If only a
proved rank-one Newton owner is consumed, the weaker denominator condition
is `tau<=52/15`; however that version remains conditional on a uniform Smith
and saturation theorem.

The active schedule (1.4) lies strictly inside (3.1):

```text
2 tau=27/10 < 52/15,
52/15-27/10=23/30.                                   (3.2)
```

The remaining repetition estimates are also subcritical:

```text
B_N copies of a rank-one T! owner: exponent tau+beta=39/20;
q_N copies:                           tau+alpha=21/10;
ordinary-derivative node factorials: beta+2alpha=21/10. (3.3)
```

All are below `27/10`, hence below `52/15`.

Therefore

```text
REMBT_ACTIVE_SCHEDULE_HALFRANK: FEASIBLE
FULL_MAHLER_DETERMINANT_EXPONENT: 27/10
FACTORIAL_OR_LCM_EXCEEDS_52_OVER_15: FALSE            (3.4)
```

for this declared schedule and these standard consecutive-node transfers.

## 4. Conditional full-determinant no-go boundary

If REMBT literally retains the complete confluent interpolation determinant
as an uncancelled same-object owner, its cost exponent is
`2(alpha+beta)`.  The budget regimes are then

```text
alpha+beta<=26/15:
  denominator does not change the 52/15 height exponent;

26/15<alpha+beta<27/15:
  denominator consumes part of the 2/15 margin;

alpha+beta>=27/15:
  denominator reaches the 54/15 Roy scale and the strict margin dies.     (4.1)
```

This is a strict no-go for a **literal full determinant/covolume ledger** in
the last regime.  It is not a no-go for a selected terminal line: determinant
size alone does not lower-bound its largest Smith denominator.

Likewise, using `product k!` in a determinant ledger gives the analogous
boundaries `tau<=26/15` for preserving the full margin and `tau>=27/15` for
destroying it.

## 5. Truncation and balance

Choosing `alpha+beta` much larger than `tau` makes the full confluent square
more expensive without helping half rank.  A denominator-efficient REMBT
should therefore remain balanced:

```text
alpha+beta=tau+o(1),                                  (5.1)
```

or interpolate only the actual `T_N+1` coefficient directions instead of
forming the entire `q_N(B_N+1)` square.  Any truncated construction must
emit its chosen minor or Smith exponent; the full formula (2.4) is then only
an upper bound.

The active equality schedule (0.1) is optimal in this limited sense.  It
does not settle whether a rational edge correspondence at adjacent
`(q_N,T_N,B_N)` levels exists or whether its denominators compose rather
than share one owner.

## 6. Small-prime qualification

The standard factorial/lcm estimates control explicit interpolation
denominators.  They do not prove that the endpoint Hasse saturation has no
additional small-prime content.  Existing work proves the large-prime
origin-content increment subcritical, while the weighted small-prime
increment remains open.

Accordingly, the complete REMBT denominator owner has the conditional form

```text
log D_N^cons
 <= O(T_N log T_N)
    + O(q_N^2 B_N^2 log(q_N B_N))
    + SmallPrimeSaturation_N,                         (6.1)
```

depending on whether the consumer is rank one or the full determinant.  The
first two displayed terms fit (3.1).  A proof that
`SmallPrimeSaturation_N<=N^(52/15+o(1))`, with no duplicate charge, is still
required.

Thus factorial/lcm growth is not the current denominator blocker; uniform
small-prime saturation ownership and construction of the rational transfer
are.

## 7. Status

```text
REMBT_ACTIVE_SCHEDULE_HALFRANK: FEASIBLE
ACTIVE_EXPONENTS: alpha=3/4, beta=3/5, tau=27/20
SAFE_FULL_INTERPOLATION_REGION: tau<=alpha+beta<=26/15
FULL_MAHLER_DETERMINANT_EXPONENT: 27/10
FACTORIAL_OR_LCM_EXCEEDS_52_OVER_15: FALSE
LITERAL_FULL_DETERMINANT_MARGIN_DIES_AT: alpha+beta>=27/15
RANK_ONE_NEWTON_DENOMINATOR_UNIFORM_CONTROL: CONDITIONAL
SMALL_PRIME_SATURATION_OWNER_SUBCRITICAL: OPEN
RATIONAL_EDGE_CORRESPONDENCE_RE1_RE5: OPEN
REMBT_RE1_RE8_CONSTRUCTED: FALSE
SCHANUEL_PROVED: FALSE
```

## 8. Reproduction

Run:

```powershell
python computations/check_rembt_parameter_denominator_budget.py
```

The checker verifies the exact confluent determinant formula in small
instances, the factorial/lcm divisibility relations, and every rational
exponent inequality above.
