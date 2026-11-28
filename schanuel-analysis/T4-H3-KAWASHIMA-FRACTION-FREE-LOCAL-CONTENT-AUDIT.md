# Kawashima `k=1` fraction-free cross-layer content audit

Date: 2026-11-28

## 0. Verdict

There is an exact all-`s` simplification that was hidden by the full boundary
elimination: every Kawashima row with newest-root multiplicity `k=1` is
already anchored.  Its only degree-`s` boundary coordinate is

```text
b_(s,q)=1/(q!)^s.                                   (0.1)
```

Normalize this rational row to endpoint one and clear all denominators only
once.  Write `g_(s,q)` for the resulting primitive integral endpoint.  Exact
calculation gives

```text
gcd_(q0<=q<s) g_(s,q)=1,       3<=s<=20,            (0.2)
q0=ceil((floor(s^2/2)-s)/(s-1)).                     (0.3)
```

The same calculation was explored through `s=22`; the checked-in routine uses
`s<=20` to keep routine verification below a minute and memory bounded by one
row.  Equation (0.2) was first found as a finite exact fact.  The subsequent
prime-full divided-derivative argument in
`T4-H3-KAWASHIMA-PRIMEFULL-RECURRENCE-BEZOUT-AUDIT.md` proves it for every
`s>=3`.

This result completely removes the *ideal-theoretic* endpoint content in this
subfamily.  It does **not** produce a short integral row.  The smallest
single-row value of `log_2 g_(s,q)` is already of quadratic scale in the
computed range, and a fixed sequential extended-Euclid construction is also
quadratic-scale.  Hence the data do not support obtaining `o(s^2)` merely by
selecting one locally favourable layer.  Any gain must be a simultaneous,
height-controlled cross-layer Bezout cancellation.

```text
K1_ROWS_AUTOMATICALLY_ANCHORED:                    PROVED
K1_RAW_ENDPOINT_ONE_OVER_Q_FACTORIAL_TO_S:         PROVED
PRIMITIVE_ENDPOINT_GCD_ONE_S_LE_20:                VERIFIED_EXACT
PRIMITIVE_ENDPOINT_GCD_ONE_ALL_S:                  PROVED
SINGLE_LAYER_LOG_GRADE_LITTLE_O_S2:                NOT_SUPPORTED
EARLY_BOUND_VP_G_LE_2S_OVER_PMINUS1:               FALSE
IDEAL_THEORETIC_LOCAL_OBSTRUCTION:                 ZERO_IN_TESTED_RANGE
SHORT_ARCHIMEDEAN_BEZOUT_FROM_GCD_ONE:             DOES_NOT_FOLLOW
SIMULTANEOUS_LOCAL_BEZOUT_LOG_HEIGHT_LITTLE_O_S2:  OPEN
SCHANUEL_PROVED:                                   FALSE
```

## 1. The all-`s` local identity

For `1<=q<s`, the `k=1` source rational function is

```text
F_(s,q)(x)=1/[(x-q) product_(h=0)^(q-1)(x-h)^s].    (1.1)
```

At the newest root `x=q` there is only a simple pole.  Therefore all partial
fraction coefficients belonging to `(x-q)^(-j-1)`, `j>=1`, vanish, while its
simple-pole residue is

```text
Res_(x=q) F_(s,q)(x)
 =1/product_(h=0)^(q-1)(q-h)^s
 =1/(q!)^s.                                         (1.2)
```

In the logarithmic Pade row, the degree-`q` leading coefficient in channel
`j` is precisely the corresponding newest-root coefficient divided by `j!`.
Multiplication by `t^(s-q)` moves degree `q` to the marked degree-`s`
boundary.  Thus (1.2) becomes its channel-zero boundary coordinate, and every
other degree-`s` channel is zero.  This proves (0.1) and automatic anchoring
without a boundary-matrix inverse.

The remainder order is exactly

```text
q(s-1)+s.                                           (1.3)
```

Solving (1.3) against the target `floor(s^2/2)` gives (0.3).

## 2. Fraction-free normalization and the prime ledger

Let `r_(s,q)` be the rational anchored row, including its marked endpoint
`b_(s,q)`.  Define

```text
u_(s,q)=r_(s,q)/b_(s,q),
g_(s,q)=lcm of the denominators of all coordinates of u_(s,q),
z_(s,q)=g_(s,q) u_(s,q).                            (2.1)
```

Then `z_(s,q)` is a primitive integral row and its endpoint is exactly
`g_(s,q)`.  This is fraction-free in the relevant sense: no full transition
matrix is cleared, and content is recorded before rows from different layers
are combined.

For a partial set of layers put

```text
G_(s,Q)=gcd_(q0<=q<=Q) g_(s,q).                     (2.2)
```

Its exact prime ledger is the tautological but useful identity

```text
v_p(G_(s,Q))=min_(q0<=q<=Q) v_p(g_(s,q)).           (2.3)
```

For `s=20`, the nonzero entries of that ledger are:

```text
Q=10: 2^35 3^37 7^18 11 13 17 19
Q=11: 2^35 3^37 7^18    13 17 19
Q=12: 2^15 3^18 7^18    13 17 19
Q=13: 2^15 3^18 7^18       17 19
Q=14: 2^15 3^18             17 19
Q=15: 2^15 3^18             17 19
Q=16:      3^18             17 19
Q=17:      3^18                19
Q=18:                           19
Q=19: 1.
```

Large prime `p` is removed when the layer reaches `q=p`; high powers in `q`
also sharply reduce the corresponding small-prime content (`q=12,16,18` in
the table).  This is evidence for a `p`-ordering style recurrence, but the
table alone does not identify or prove that recurrence.

## 3. What the exact computation does and does not say

For every `3<=s<=20`, the running gcd in (2.2) reaches one.  The numbers of
successive layers needed are

```text
s:       3 4 5 6 7 8 9 10 11 12 13 14 15 16 17 18 19 20
layers:  2 2 2 3 3 4 4  4  4  6  6  7  7  7  7  9  9 10.
```

The exact data motivated the all-`s` statement

```text
gcd_(q0<=q<s) g_(s,q)=1.                            (3.1)
```

It is now proved by the prime-full local lemma: for every prime `p`, a layer
`q` in the cutoff interval is chosen that is divisible by the largest power
of `p` not exceeding `q`; every endpoint-normalized divided derivative at
that layer is `p`-integral.

An initially tempting estimate was

```text
v_p(g_(s,q0)) <= 2s/(p-1).                          (3.2)
```

It is false.  Already

```text
v_5(g_(12,6))=11 > 6.                               (3.3)
```

Thus the desired theorem cannot be obtained from that pointwise bound.

The minimum single-row endpoint bit lengths show the remaining scale:

```text
s       10  12  14  16  18  20
bits    28  39  74 103 141 160
bits/s2 .28 .27 .38 .40 .44 .40
```

These are finite diagnostics only, but they do not trend toward a visible
`o(s^2)` single-row bound.  A deterministic sequential extended-Euclid
combination has maximum-coordinate bit lengths

```text
s:       3  4  5  6  7   8   9
bits:    5 14 19 48 61 124 137.
```

This particular Bezout algorithm is not optimal; its size is evidence of the
missing Archimedean control, not a lower bound.

## 4. Status of `sum_p lambda_p log p=o(s^2)`

There are three inequivalent readings, which must not be conflated.

1. If `lambda_p=v_p(g_(s,q))` for one selected base row, then the sum is
   `log g_(s,q)`.  The exact data are quadratic-scale, so this route is not
   presently plausible as the source of `o(s^2)`.
2. If `lambda_p=v_p(gcd_q g_(s,q))`, then the sum is exactly zero for every
   `s>=3`.  This is an ideal statement and has no automatic bound
   on the coefficients of a Bezout representation.
3. The useful statement would bound a *simultaneous short* integral
   combination `sum_q a_q z_(s,q)` with endpoint one.  Neither gcd one nor
   (2.3) bounds `max |a_q|` or the non-endpoint coordinates.  This remains
   open.

Thus local content cancellation is real and stronger than separately clearing
the adjacent transitions, but it has not yet crossed the height barrier.

## 5. Candidate recurrence and precise obstacle

The next local theorem to seek is a formula, or sharp upper envelope, for

```text
v_p(g_(s,q))                                        (5.1)
```

in terms of the `p`-adic divisibility of the distances `q-h`, the divided
derivative order, and `v_p(j!)`.  The `s=20` ledger suggests that increasing
`max_(q0<=r<=Q) v_p(r)` forces a drop in (2.3), while the layer `q=p` removes
the isolated large-prime factor.  This is a candidate pattern, not a proved
recurrence.

The obstacle is explicit.  After endpoint normalization, the other
coordinates contain divided powers `1/j!` and derivatives of reciprocal
distance products.  Rowwise their denominator valuations can be quadratic
in `s`.  The proved statement (3.1) removes their common local ideal, but a
height theorem additionally needs a cross-`q`, `p`-adically unimodular relation whose
coefficient degree and Archimedean norm are both controlled.  That second
requirement is exactly what the current prime ledger does not provide.

## 6. Reproducibility

Run

```text
python computations/check_t4_h3_kawashima_fraction_free_local_content.py
```

The checker keeps only one rational row at a time, verifies automatic
anchoring and (0.1), computes all primitive grades for `3<=s<=20`, checks the
`s=20` prime ledger, verifies the counterexample (3.3), and reconstructs the
small sequential-Bezout diagnostic.
