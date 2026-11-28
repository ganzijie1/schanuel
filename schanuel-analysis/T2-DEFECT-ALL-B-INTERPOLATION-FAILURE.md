# T2 all-B defect-minor interpolation failure certificate

Date: 2026-11-26

## 1. Question and verdict

The all-`B` reduction theorem leaves three fixed-chart minors in each parity.
This audit tried to prove their nonvanishing by rational interpolation in

```text
B=2j-1  (odd),        B=2j  (even),        j>=3.                    (1.1)
```

No all-`B` minor identity is certified here.  One odd candidate was found,
but the exact degree budget is much larger than the number of completed
evaluations.  The other five minors did not yield stable candidates within
the low-memory/time budget.  This is an exact certificate of the present
verification gap, not evidence that a fixed chart fails mathematically.

## 2. Conservative degree budget

After substituting affine modes and colours, every selected-mode-block entry
has polynomial degree at most nine.  The explicit two-mode determinant
factorization gives degree exactly 52 for each completed regular solve used
by the odd defect, even defect and even recovery.  Cramer's rule therefore
gives the safe entry budget

```text
completed solve: numerator degree <=180, denominator degree <=52.       (2.1)
```

The invariant section has numerator degree at most seven and denominator
degree at most four.  Applying adjugate bounds to its `10 x 10` numerator
matrix gives

```text
inverse target frame: numerator degree <=67, denominator degree <=70.   (2.2)
```

Including the diagonal colour gauges yields the following safe common
budgets:

```text
                         numerator     denominator
K compatibility rows        191             59
odd target rows              262            130
even recovered target rows   442            182.                     (2.3)
```

Consequently the fixed-chart minor bounds are

```text
                         numerator     denominator
odd  4 x 4 minor             906            378
odd  6 x 6 minor            1430            638
even 4 x 4 minor            1266            482
even 6 x 6 minor            2150            846.                     (2.4)
```

These are rigorous circuit bounds, not observed degrees.  They are loose,
but they show exactly how many evaluations a bare interpolation proof must
dominate unless tropical Cramer bounds or structural cancellation sharpen
them.

## 3. The sole stable candidate

For the odd chart `(0,1,6,7)` of `[K;A]`, exact interpolation and holdout on
the 32 points `3<=j<=34` produced

```text
-64 (8j^2-4j+1) (84j^2-84j+17)
    (48j^6-144j^5+186j^4-132j^3+54j^2-12j+1)
------------------------------------------------------------------ .  (3.1)
 9 j^3 (j-1)^2 (8j^2-12j+5)
    (18j^4-36j^3+18j^2-1)
```

Its numerator and denominator degrees are `(10,11)`.  If (3.1) were proved,
all its displayed factors are positive after writing `j=t+3`, `t>=0`, so
the minor would be strictly negative for every admissible `j`.  In
particular the sextic and quartic shifted coefficient lists are

```text
(48,720,4506,15060,28350,28500,11953),
(18,180,666,1080,647).                                                (3.2)
```

However, comparing (3.1) to a rational function with the first bound in
(2.4) gives a cross-multiplied polynomial of degree at most

```text
max(906+11,378+10)=917.                                               (3.3)
```

Thus 918 distinct exact regular evaluations would be sufficient by the
root bound, whereas only 32 completed.  The candidate is therefore not a
theorem.  Agreement modulo a few primes would not repair this without an
independent coefficient-height bound or a characteristic-zero recurrence.

## 4. Reproducible computational boundary

An attempt to evaluate all six fixed minors at 73 exact points and perform
rational interpolation exceeded 300 seconds without returning a candidate
set and was terminated.  It did not form a symbolic `10 x 10` transfer.
Earlier direct symbolic attempts had already exceeded 120 seconds for the
full transfer and 300 seconds for only four target rows.

The legitimate next step is not more unstructured sampling.  It is either

1. tropical assignment bounds for each replaced-column determinant, which
   should sharply reduce (2.1), or
2. a fraction-free/Ore recurrence for the three stack minors themselves.

Until then no fixed odd/even chart, orientation sign or all-`B` terminal
nonvanishing has been proved.  Gates E and H remain open.
