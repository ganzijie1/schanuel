# 740. The corrected degree-three reciprocal block

After the derivative-sign correction in Note 739, reconsider the actual
reciprocal kernel

```text
f_(i,j)(r)=exp(a i r+b j/r),  a=log 2, b=log 3.
```

Keep the valid six-column order from Note 730 and append

```text
(1,2),(2,1),(3,0),(0,3).                                        (0.1)
```

This note gives fresh exact determinants and certificates generated with the
correct Euler weight `i x-j y`.

## 1. Correct determinant factors

Put `x=a r`, `y=b/r`.  Fraction-free determinants from the corrected column
recurrence give

```text
Delta_7  =    16 x^5  y^6             P_7,
Delta_8  =   -32 x^7  y^7 (x-y)(x+y) P_8,
Delta_9  =  -384 x^10 y^7             P_9,
Delta_10 =  4608 x^10 y^10     (x-y) P_10.                       (1.1)
```

The mixed factors have the same degree and term counts as in the retracted
formal computation,

```text
             P_7   P_8   P_9   P_10
degree        10    12    19     24
terms         38    51   130    246,                              (1.2)
```

but their coefficients and several low-degree factors are different.

## 2. Exact Bernstein signs

On the rational rectangle

```text
69/100 <= x <= 21/25,
109/120 <= y <= 11/10,                                           (2.1)
```

the corrected mixed factors have one-box exact Bernstein certificates with

```text
P_7>0,  P_8>0,  P_9<0,  P_10>0.                                 (2.2)
```

No subdivision is required.  Exact inverse conversion recovers every
affinely transformed power coefficient.  The approximate strict Bernstein
margins are respectively

```text
2975.43, 303277, 7.46523*10^8, 6.65239*10^13.                    (2.3)
```

These decimals only summarize exact positive rationals; they are not used in
the certificate decision.

Since `x-y<0` on (2.1), equations (1.1)--(2.2) give corrected prefix signs

```text
sign Delta_7=+, sign Delta_8=+,
sign Delta_9=+, sign Delta_10=-.                                 (2.4)
```

Together with Note 730, all ten prefix Wronskians are nonzero on `[1,6/5]`.
Thus the corrected ten-function order is an extended complete Chebyshev
system for the actual reciprocal kernel.  Every associated ordered Hermite
determinant of total multiplicity at most ten is nonzero; the ordinary
ten-node evaluation determinant has negative sign in this column order.

## Machine checks

- `tools/check_log_derivative_kernel_consistency.py` ties the corrected Euler
  recurrence to direct actual-kernel Wronskians through size six.
- `tools/search_reciprocal_ferrers_order.py 3` finds (0.1) among ten stable
  orders on both curve and rectangle discovery grids.
- `tools/check_reciprocal_ferrers_lambda3.py` recomputes (1.1)--(1.2), proves
  the four exact Bernstein signs, reverses the transform, and assembles
  (2.4).

## Status

- `THEOREM`: the corrected degree-three order is an ECT system on `[1,6/5]`.
- `THEOREM`: every associated ordered Hermite determinant of total
  multiplicity at most ten is nonzero.
- `TARGET`: recompute degree four from the corrected kernel and only then
  restore the covariant adjacent-minor induction.
