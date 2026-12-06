# 747. The fixed reciprocal chamber fails at degree eight

The corrected degree-five theorem and the degree-six/seven searches suggested
an all-degree ECT theorem on `1<=r<=6/5`.  That statement is false.  The
failure is intrinsic to the full Wronskian and cannot be repaired by changing
the column order.

## 1. The rectangle fails before the trajectory

For the complete degree-seven triangle (36 columns), exact rational
determinants have opposite signs at

```text
(x,y)=(69/100,109/120)  and  (69/100,241/240).                   (1.1)
```

Thus the old full rational rectangle contains a zero.  This does not by
itself affect the reciprocal trajectory, whose invariant product is
`xy=log(2)log(3)`.

On the actual trajectory, a high-precision subset search still finds the
degree-seven candidate order

```text
(7,0),(5,2),(4,3),(6,1),(3,4),(2,5),(1,6),(0,7),                (1.2)
```

with stable prefix signs on a 13-point scan.  This is discovery evidence,
not a continuous certificate.

## 2. A rigorous degree-eight zero on the actual curve

For degree eight, use the natural full-triangle column order; a permutation
only multiplies the determinant by a constant sign.  The script
`tools/certify_degree8_curve_zero.py` evaluates the corrected 45-column Euler
Wronskian with 1000-decimal-digit Arb balls.  The logarithms are themselves
ball enclosures, and all row/column conditioning scalars are positive.

It proves

```text
Delta_45(47/40)>0,
Delta_45(6/5)<0.                                                 (2.1)
```

Neither output ball contains zero; their radii are over 900 decimal orders
smaller than their midpoints.  Continuity therefore gives

```text
there exists r_8 in (47/40,6/5) with Delta_45(r_8)=0.            (2.2)
```

A separate 600-digit bisection locates the zero near `1.17766`, but the
decimal location is not needed for the theorem.

## 3. Consequences for RTAI

No ordering of all degree-at-most-eight monomials can be an ECT system on the
fixed interval `[1,6/5]`, because the final Wronskian itself vanishes.  Hence
the all-degree target stated in Notes 742--744 must be replaced.

The viable options are now:

1. use a degree-dependent interval near `r=0` or `r=1` and quantify how its
   width changes the number of rational-time nodes;
2. use sparse Ferrers shapes whose complete Wronskians avoid the degree-eight
   collision; or
3. prove only the particular nonconfluent/Hermite determinants required by
   RTAI, rather than the much stronger ECT property for every configuration.

The first option is developed in Note 748.  It gives a genuine all-Ferrers
asymptotic theorem near `r=0` and leaves a quantitative radius estimate.

## Status

- `THEOREM`: the full degree-eight reciprocal Wronskian has a zero in
  `(47/40,6/5)`.
- `NO-GO`: a fixed `[1,6/5]` all-degree ECT theorem is false.
- `TARGET`: quantify a shrinking safe chamber or redesign the interpolation
  shape while preserving the critical arithmetic count.

