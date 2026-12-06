# 743. The corrected fifth diagonal is certified on the full rectangle

Notes 739--741 rebuilt the reciprocal kernel through total size fifteen with
the correct Euler weight `i x-j y`.  This note completes the next diagonal
without using any retracted determinant or cache.  In contrast with the old
wrong-kernel computation, no narrow tube is needed: every new mixed factor
has a one-box exact Bernstein certificate on the full rational rectangle.

## 1. Order and domain

Keep the certified first fifteen columns and append the degree-five diagonal
in the order

```text
(2,3), (3,2), (1,4), (5,0), (4,1), (0,5).                       (1.1)
```

The certification rectangle is

```text
69/100 <= x <= 21/25,
109/120 <= y <= 11/10.                                          (1.2)
```

It contains the actual trajectory
`x=log(2)r, y=log(3)/r, 1<=r<=6/5`; in particular `0<x<y` there.

## 2. Independent sources and exact propagation

For each column in (1.1), a fresh direct 16-column determinant consisting of
the common fifteen-column base plus that column was computed and cached in
`tools/cache/reciprocal_wronskians_corrected_kernel`.  The six sources have
between 1891 and 2102 terms.  The remaining prefixes were obtained from the
correct covariant Sylvester identity of Note 742.  Every polynomial division
had exactly zero remainder.

`tools/fast_covariant_sylvester.py` implements the same divisions over
FLINT's integer multivariate-polynomial ring.  Before use on the last chain,
it was checked coefficientwise against the SymPy result for corrected prefix
17.  `tools/finish_corrected_prefix21_fast.py` then completed the five exact
divisions leading to prefix 21; their times were approximately
`1.0,1.7,1.6,2.5,4.4` seconds.

## 3. Exact factors and signs

Write `Delta_m` for the normalized corrected Euler Wronskian and `P_m` for
its sole large irreducible factor.  Exact factorization and exact tensor
Bernstein transformation give:

| `m` | exact small factorization of `Delta_m` | degree / terms of `P_m` | sign of `P_m` | sign of `Delta_m` |
|---:|---|---:|:---:|:---:|
| 16 | `587068342272 x^22 y^23 (x-y) P_16` | 74 / 1942 | `-` | `+` |
| 17 | `-14089640214528 x^25 y^25 (x-y)^3 P_17` | 83 / 2349 | `+` | `+` |
| 18 | `-1352605460594688 x^26 y^29 (x-y) P_18` | 97 / 3162 | `+` | `+` |
| 19 | `-649250621085450240 x^31 y^29 P_19` | 111 / 4158 | `-` | `+` |
| 20 | `-62328059624203223040 x^35 y^30 (x-y) P_20` | 124 / 5371 | `+` | `+` |
| 21 | `-29917468619617547059200 x^35 y^35 (x-y)^3 P_21` | 137 / 6805 | `+` | `+` |

For each row, every signed Bernstein coefficient on (1.2) is strictly
positive after multiplying by the displayed target sign.  The minimum is a
nonzero exact rational number, not a floating-point interval.  Since
`x>0`, `y>0`, and `x-y<0`, the last column follows by elementary sign
assembly.  The unified executable certificate is
`tools/check_corrected_reciprocal_lambda5_fast.py`.

The corresponding sign assemblies in
`lean_checks/ReciprocalFerrersLambda5Prefix16Check.lean` through
`ReciprocalFerrersLambda5Prefix21Check.lean` compile against Mathlib.

## 4. Consequence and boundary

Combining Notes 730, 740, 741, and the table above, every leading Wronskian
of the ordered 21-function system is nonzero on `1<=r<=6/5`.  The standard
Wronskian criterion therefore gives an extended complete Chebyshev system;
all associated ordered Hermite interpolation determinants of total
multiplicity at most 21 are nonzero.

This proves the full degree-five triangular block and its six displayed
diagonal prefixes.  It does **not** prove arbitrary Ferrers shapes or all
degrees.  The remaining uniform problem is exactly the sign-regular Crum
pivot statement (4.4) in Note 742.  Finite Bernstein certificates are strong
regressions for that statement, but cannot replace its all-degree proof.

## Status

- `THEOREM`: corrected prefixes 16--21 have the exact factors and signs in
  the table on the full rational rectangle (1.2).
- `THEOREM`: the actual reciprocal degree-five triangle is an ECT system on
  `1<=r<=6/5`, hence its ordered Hermite determinants are nonzero.
- `TARGET`: prove sign-regular Crum pivoting uniformly for every diagonal and
  every relevant Ferrers order ideal.

