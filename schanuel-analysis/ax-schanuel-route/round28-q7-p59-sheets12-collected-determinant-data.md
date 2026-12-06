# Round 28: collected `Q=7, p=59, sheets12, K=4` determinant

Checker: `check-q7-p59-sheets12-collected-determinant.py`.

## Object computed

Use the Legendre parameter `lambda` and the short model

```text
y^2 = x^3 + A(lambda)x + B(lambda),
A=-(lambda^2-lambda+1)/3,
B=-(lambda+1)(2lambda-1)(lambda-2)/27.
```

Sheets `1,2` are the packets over

```text
T1=(2-lambda)/3,   T2=(2lambda-1)/3.
```

The checker constructs both degree-24 packet polynomials from the `Q=7`
division polynomials, their degree-48 product, all 48 remainders of
`R_(1+3i)` (`0 <= i < 48`), and only then performs DVR elimination.  Thus
all contributions of a given order have already been collected.

In characteristic 59 the raw rows satisfy the universal Hasse relation.
Writing `H(lambda)` for the coefficient of `x^58` in
`(x^3+A*x+B)^29`, replace the final 19 rows by

```text
(R_(1+3(i+29)) - H(lambda)^3 R_(1+3i))/59,  0 <= i < 19.
```

This divides out the unavoidable raw determinant content `59^19`.  At the
fixed fibre `lambda=-1/2`, `H=-4 (mod 59)`, hence `H^3=-64 (mod 59)`, exactly
matching the Round 27 Bockstein comparison.

## Stable output

Independent runs at absolute lambda-precisions 32 and 64 give

```text
pivot valuations = [0, ..., 0, 24]  (47 zeros)
v_lambda(det_sat) = 24
[lambda^24] det_sat = 40 mod 59
```

For the standard cusp parameter `t=q^(1/14)`,
`lambda=16*t^7+O(t^14)`.  Therefore

```text
v_t(det_sat) = 168
[t^168] det_sat = 40*16^24 = 52 mod 59.
```

Equivalently, for the raw determinant,

```text
det_raw = 59^19 * (40*lambda^24 + O(lambda^25))  (mod 59^20),
        = 59^19 * (52*t^168 + O(t^175))           (mod 59^20).
```

Thus the saturated leading coefficient is a 59-adic unit.  The unsaturated
coefficient is, of course, divisible by exactly the 19 forced factors of 59.

This cusp calculation is a global nonvanishing/content certificate.  It is
not the local opening order of the residual at the fixed fibre
`lambda=-1/2`.

## Fixed-fibre local opening

Put `u=lambda+1/2`.  Running the same collected and 59-saturated determinant
at this centre, at precisions 8, 16, and 32, gives

```text
pivot valuations = [0, ..., 0, 1]  (47 zeros)
v_u(det_sat) = 1
[u] det_sat = 11 mod 59.
```

Thus the actual residual direction at the `p^2` fibre opens simply, with
unit 11.  This is distinct from the order 24 measured at the cusp.

## Interpretation of the local `p^2` block

The Round 27 fixed-fibre Smith profile remains genuine: at
`lambda=-1/2`, the once-divided Bockstein matrix has one residual factor of
59, corresponding to the unique `p^2` elementary divisor of the raw matrix.
The collected cusp calculation does not remove that local block.  The
fixed-centre computation shows that its residual direction opens to first
order in `u`, with unit 11.  Separately, the cusp order 24 proves that the
global saturated determinant is nonzero and has no additional global factor
of 59.  These two intersection multiplicities must not be identified.
