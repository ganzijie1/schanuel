# 732. The degree-four reciprocal triangle stays in the Bernstein cone

> **RETRACTED (2026-12-01).**  This note inherits the incorrect `i x+j y`
> Euler weight from Note 731.  Its exact algebra is for the wrong formal
> kernel, not `exp(a i r+b j/r)`.  See Note 739.

Note 731 certified the ten-column ordered triangle through total degree three.
Append the degree-four diagonal in its natural order:

```text
Lambda_4^ord = (Lambda_3^ord,
                (0,4),(1,3),(2,2),(3,1),(4,0)).                  (1.1)
```

This note proves that all five new prefix Wronskians are nonzero on the same
fixed chamber.  Together with Notes 730--731, this gives an extended complete
Chebyshev system of fifteen reciprocal exponentials.

## 1. Exact factors

Keep the Euler variables and derivation

```text
x=a r,  y=b/r,  delta=x partial_x-y partial_y,
p_(n+1)=(x partial_x-y partial_y)p_n+(i x+j y)p_n.                (1.2)
```

For the first `m` columns of (1.1), fraction-free determinant elimination in
`Z[x,y]` gives

```text
Delta_11 =       110592 x^10 y^14             P_11,
Delta_12 =      -663552 x^11 y^17             P_12,
Delta_13 =     21233664 x^13 y^19             P_13,
Delta_14 =    254803968 x^16 y^20 (x+y)       P_14,
Delta_15 =  24461180928 x^20 y^20 (x+y)^3     P_15.              (1.3)
```

The mixed factors have the following exact sizes:

```text
              P_11  P_12  P_13  P_14  P_15
total degree    31    38    46    54    62
terms           396   550   729  1053  1476.                    (1.4)
```

Their power-basis coefficients have mixed signs, so no coefficientwise
power-basis argument proves the required signs.

## 2. One-box rational Bernstein certificates

Use exactly the rectangle from Note 731,

```text
R=[69/100,21/25] x [109/120,11/10].                              (2.1)
```

After the affine map from the unit square to `R`, expand each `P_m` in its
full tensor Bernstein basis.  Exact rational computation proves

```text
P_11<0,  P_12<0,  P_13>0,  P_14>0,  P_15>0                       (2.2)
```

on all of `R`.  No subdivision is needed.  Coarse strict lower bounds for the
signed Bernstein coefficients are

```text
min(-beta_11) > 10^15,
min(-beta_12) > 10^19,
min( beta_13) > 10^22,
min( beta_14) > 10^27,
min( beta_15) > 1.                                                (2.3)
```

The checker applies the affine substitution directly to exact rational
coefficient tables, converts power coefficients to tensor Bernstein
coefficients one axis at a time, and then reverses both transformations.  It
checks equality with the original mixed factor coefficient by coefficient.
Thus (2.2) is an exact finite certificate, not a grid experiment.

## 3. Prefix and Hermite signs

Because `x`, `y`, and `x+y` are positive on `R`, equations (1.3)--(2.2) give

```text
sign(Delta_11,...,Delta_15)=(-,+,+,+,+).                          (3.1)
```

Combining this with Notes 730--731, all fifteen prefix signs are

```text
(+,-,-,+,-,+,+,-,-,-,-,+,+,+,+).                                (3.2)
```

Hence the ordered family (1.1) is an extended complete Chebyshev system on
`[1,6/5]`.  Every ordered Hermite interpolation determinant with total
multiplicity fifteen is nonzero.  In particular, the ordinary evaluation
determinant at fifteen strictly increasing nodes has positive sign in the
column order (1.1), after the standard positive Vandermonde and factorial
normalization.

## 4. Structural consequence and remaining gap

The same rational rectangle works through four complete diagonals.  Moreover,
the degree-three diagonal needs a cyclically shifted order whereas the
degree-four diagonal accepts the natural order.  This confirms that column
ordering is structural and cannot be replaced by a fixed lexicographic
convention.

The result still does not prove a uniform all-degree theorem.  The next target
is to identify the diagonal-order rule and a determinant recurrence that
keeps the new mixed factors in a signed Bernstein cone without expanding an
ever larger determinant.  Even such a uniform nonvanishing theorem must then
be supplemented by denominator/content estimates strong enough to improve the
critical `D^2` ledger in Note 729.

## Machine checks

- `tools/check_reciprocal_ferrers_lambda4.py` rebuilds each determinant from
  the Euler recurrence, checks (1.3)--(1.4), proves (2.2)--(2.3), and reverses
  the Bernstein conversion coefficientwise over `Q`.
- `lean_checks/ReciprocalFerrersLambda4Check.lean` checks the ordered-field
  sign deductions from (1.3) and (2.2).

## Status

- `THEOREM`: the ordered degree-four reciprocal triangle has all prefix signs
  (3.2) on `[1,6/5]`.
- `THEOREM`: every ordered Hermite determinant of total multiplicity fifteen
  is nonzero there; the ordinary fifteen-node evaluation determinant is
  positive.
- `CERTIFICATE`: all five new mixed-factor signs have exact rational,
  one-box Bernstein certificates.
- `TARGET`: prove a uniform diagonal-ordering/Bernstein-cone theorem and an
  arithmetic content bound with a strict gain at the Philippon square wall.
