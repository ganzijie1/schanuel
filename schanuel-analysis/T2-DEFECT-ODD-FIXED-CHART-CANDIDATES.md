# T2 odd fixed-chart minor candidates

> Superseded for the odd branch by `T2-DEFECT-ODD-ORE-THEOREM.md`, which
> proves all three displayed candidates by sparse fraction-free bordered
> determinants and supplies their order-one Ore certificates.

Date: 2026-11-26

## 1. Status

This note records exact interpolation evidence for the three odd central
defect stacks.  It does **not** prove an all-`B` identity or terminal
nonvanishing theorem.

Put `B=2j-1`, `j>=3`.  For the fixed charts

```text
[K;A]   : (0,1,6,7),
[K;C]   : (0,1,8,9),
[K;A;C] : (0,1,6,7,8,9),                              (1.1)
```

exact rational interpolation on `3<=j<=45`, followed by exact holdout on
`46<=j<=55`, gives the candidates below.

## 2. Three candidates

Define

```text
S(j)=48j^6-144j^5+186j^4-132j^3+54j^2-12j+1,
H(j)=18j^4-36j^3+18j^2-1,
E(j)=84j^2-84j+17.                                  (2.1)
```

The candidate for `[K;A]_(0,1,6,7)` is

```text
-64 (8j^2-4j+1) E(j) S(j)
----------------------------------------------- .     (2.2)
 9 j^3 (j-1)^2 (8j^2-12j+5) H(j)
```

Its numerator/denominator degrees are `(10,11)`.

The candidate for `[K;C]_(0,1,8,9)` is

```text
-64 (4j-1) (6j^2-3j+1) E(j) S(j)
---------------------------------------------------------- .          (2.3)
 9 j^4 (j-1) (4j-3) (6j^2-9j+4) H(j)
```

Its degrees are `(11,12)`.

The candidate for `[K;A;C]_(0,1,6,7,8,9)` is

```text
-64 (4j-1) (6j^2-3j+1) (8j^2-4j+1) E(j) S(j)
--------------------------------------------------------------------- . (2.4)
 9 j^2 (j-1)^3 (4j-3) (6j^2-9j+4)
   (8j^2-12j+5) H(j)
```

Its degrees are `(13,14)`.

Every displayed factor is positive for `j>=3`, except the common leading
minus sign.  In particular, after `j=t+3`, the coefficient lists of the only
less immediate factors are

```text
S(t+3): (48,720,4506,15060,28350,28500,11953),
H(t+3): (18,180,666,1080,647).                       (2.5)
```

Thus each candidate would be strictly negative on the admissible range if
its rational identity were proved.

## 3. Strict degree budget

The moving frame has the exact identity

```text
det[section, kernel flag]=4.                          (3.1)
```

Moreover, its four inverse rows belonging to `C_1,C_3` are constant; the
two row pairs have only six and five nonzero entries.  Hence the generic
`10 x 10` adjugate budget is unnecessary.

For each completed solve, the known two-mode determinant has degree 52.
Applying a replaced-column tropical assignment to every Cramer numerator,
then a second assignment to the fixed minors, gives

```text
minor       numerator degree <=    denominator degree <=
[K;A]                293                     238
[K;C]                293                     238
[K;A;C]              441                     358.       (3.2)
```

These are rigorous upper bounds, but still not sharp enough.  Cross
multiplication with (2.2)--(2.4) gives polynomial degree bounds

```text
[K;A]   : 304,
[K;C]   : 305,
[K;A;C] : 455.                                      (3.3)
```

Therefore bare exact evaluation would require respectively 305, 306 and
456 distinct regular points.  The 53 completed points, including ten
holdouts not used to fit the candidates, do not prove the identities.

The tropical numerator degree matrices also have a row-minus-column affine
pattern.  All maximum assignments tie, so leading-degree cancellation is
expected and explains why the observed degrees are much smaller than (3.2).
Proving that cancellation, rather than collecting more samples, is the
remaining algebraic task.

## 4. Minimum open recurrence

The smallest missing certificate is a characteristic-zero first-order
identity for each minor `m(j)`:

```text
q(j+1) p(j) m(j+1) - p(j+1) q(j) m(j) = 0,          (4.1)
```

where `p/q` is the corresponding candidate, together with one nonzero
initial value.  Equivalently, a fraction-free determinant computation must
show that the cross-products in (3.3) vanish identically.  No such Ore
identity has yet been derived from the local solve.

No even-branch candidates were completed in this round.  Consequently
there is no strict all-parameter terminal nonvanishing result, and Gates E
and H remain open.

## 5. Lightweight checker

Run

```text
python computations/t2_defect_odd_candidate_ledger.py
```

It verifies the candidate degrees and positivity after `j=t+3`, records the
exact interpolation/holdout window and the strict degree gap, and explicitly
reports `all_B_identity_proved=False`.  It performs no transfer construction.
