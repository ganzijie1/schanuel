# 741. The corrected degree-four reciprocal triangle

Note 740 restores the actual reciprocal kernel through total degree three.
The natural degree-four order from the retracted Note 732 is not stable after
the Euler-sign correction.  A fresh exhaustive search over all `5!` orders,
followed by exact certification, gives the order

```text
(2,2),(1,3),(4,0),(3,1),(0,4).                                  (0.1)
```

All claims below use the corrected weight `i x-j y` and the isolated corrected
cache directory introduced in Note 739.

## 1. Exhaustive order discovery

Using the certified ten-column base from Note 740, evaluate all 120 diagonal
orders on both 31 points of the actual reciprocal curve and a `7*7` grid in
the independent rational rectangle.  Respectively 52 and 48 orders have no
sampled prefix sign change.  Order (0.1) belongs to both lists and has all five
new numerical prefix signs positive.

This search only chooses a candidate.  The proof is exact below.

## 2. Correct exact factors

The five corrected normalized Euler determinants factor as

```text
Delta_11 =    -36864 x^12 y^12 (x-y)^3 P_11,
Delta_12 =     221184 x^13 y^15 (x-y)   P_12,
Delta_13 =   21233664 x^17 y^15         P_13,
Delta_14 =  254803968 x^20 y^16 (x-y)   P_14,
Delta_15 = 24461180928 x^20 y^20 (x-y)^3 P_15.                   (2.1)
```

The mixed-factor data are

```text
             P_11 P_12 P_13 P_14 P_15
degree         28   37   46   54   62
terms         300  477  742 1053 1476.                           (2.2)
```

The appearances of `x-y`, rather than the `x+y` factors in the retracted
formal computation, provide another visible check of the corrected kernel.

## 3. Exact Bernstein certificates

On

```text
69/100 <= x <= 21/25,
109/120 <= y <= 11/10,                                           (3.1)
```

FLINT exact arithmetic proves in one box, with no subdivision,

```text
P_11>0, P_12<0, P_13>0, P_14<0, P_15<0.                         (3.2)
```

For every factor, the checker applies the rational affine substitution,
performs the complete tensor power-to-Bernstein transform, and verifies the
explicit inverse matrix identity over `Q`.

Since `x-y<0` on (3.1), equations (2.1)--(3.2) make every new full Wronskian
strictly positive.  Combining this with Notes 730 and 740 proves that the
fifteen functions through (0.1) form an extended complete Chebyshev system on
`[1,6/5]`.  Every associated ordered Hermite determinant of total
multiplicity at most fifteen is nonzero, and the fifteen-node ordinary
evaluation determinant is positive.

## Machine checks

- `tools/search_reciprocal_ferrers_order.py 4` exhausts all degree-four
  orders on the two discovery grids.
- `tools/derive_corrected_reciprocal_lambda4.py` computes and hash-caches the
  five corrected determinants and their factorizations.
- `tools/check_corrected_reciprocal_lambda4_fast.py` proves (3.2) and exact
  inverse-transform recovery.
- `lean_checks/ReciprocalFerrersLambda4Check.lean` checks the final ordered
  field sign implications, including the odd powers of `x-y`.

## Status

- `THEOREM`: the corrected degree-four order gives an ECT system of size
  fifteen on `[1,6/5]`.
- `THEOREM`: every associated ordered Hermite determinant of total
  multiplicity at most fifteen is nonzero.
- `TARGET`: certify the corrected degree-five fan and then formulate the
  uniform covariant Sylvester induction using the correct gauge weight.
