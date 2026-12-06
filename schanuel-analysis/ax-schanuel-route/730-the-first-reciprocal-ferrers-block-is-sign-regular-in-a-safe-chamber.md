# 730. The first reciprocal Ferrers block is sign-regular in a safe chamber

Note 729 reduces the endpoint problem to interpolation on the reciprocal
kernel

```text
K_(i,j)(r)=2^(i r) 3^(j/r)=exp(a i r+b j/r),
a=log 2, b=log 3.
```

Global total positivity is false, but the first nontrivial triangular
Ferrers block is strictly sign regular on an explicit rational chamber
containing the selected point `r=1`.

## 1. The triangular block

Order the degree-at-most-two lower set as

```text
Lambda_2=((0,0),(0,1),(1,0),(0,2),(1,1),(2,0)).      (1.1)
```

Let `f_(i,j)(r)=exp(a i r+b j/r)`.  For `1<=m<=6`, let `W_m`
be the Wronskian of the first `m` functions in (1.1).  Removing the common
positive exponential factor gives the following signs and factors:

```text
W_1:   +1,
W_2:   -b/r^2,
W_3:   -a b (a r^2+b+2r)/r^4,
W_4:   +2 a b^3 P_4/r^10,
W_5:   -2 a^2 b^4 P_5/r^16,
W_6:   -8 a^4 b^4 (a r^2-b)(a r^2+b+2r) P_6/r^22.   (1.2)
```

Here `P_4` and `P_6` have strictly positive coefficients, while

```text
P_5 = a^4 r^8+3a^3b r^6+6a^3 r^7+a^2b^2 r^4
      +12a^2b r^5+12a^2 r^6
      -3ab^3 r^2-2b^4-6b^3 r.                       (1.3)
```

The symbolic identities are checked by
`tools/check_reciprocal_ferrers.py`.  The polynomial identity controlling
`P_5(r)-P_5(1)` is also kernel-checked in Lean.

## 2. A rational safe chamber

Use the elementary certified bounds

```text
69/100 < a < 7/10,
109/100 < b < 11/10.                                 (2.1)
```

For `1<=r<=6/5`,

```text
a r^2 <= (7/10)(36/25)=126/125 < 109/100 < b,        (2.2)
```

so the unique sign-changing factor displayed in `W_6` is negative.

At `r=1`, bounding positive and negative monomials separately in (1.3)
gives

```text
P_5(1) > 41377841/20000000 > 0.                      (2.3)
```

Moreover

```text
P_5(r)-P_5(1)=(r-1)Q_5(r),                           (2.4)
```

where all terms of `Q_5` are positive except

```text
-3ab^3(r+1)-6b^3.
```

The six terms `12a^2(1+r+...+r^5)` alone dominate this negative part:

```text
72(69/100)^2
  -3(7/10)(11/10)^3(11/5)
  -6(11/10)^3
>0.                                                   (2.5)
```

Thus `P_5(r)>0` throughout the chamber.  Every prefix Wronskian in
(1.2) is nonzero there, with sign sequence

```text
(+,-,-,+,-,+).                                        (2.6)
```

## 3. Hermite and evaluation determinants

The nonvanishing of all initial Wronskians makes the ordered family (1.1)
an extended complete Chebyshev system on `[1,6/5]`.  Consequently every
Hermite interpolation determinant with ordered nodes in this interval and
total multiplicity six is nonzero.  In particular, for

```text
1<=r_1<...<r_6<=6/5,
```

```text
det(K_(i,j)(r_l))_(l,(i,j) in Lambda_2) > 0           (3.1)
```

for the column order (1.1).  Confluent node limits retain the sign after the
standard positive factorial and Vandermonde normalization.

This supplies the first reciprocal RTAI endpoint determinant, including the
column-order sign requested by the terminal interpolation route.

## 4. The global obstruction is exact

The polynomial `P_6` and every other displayed factor are positive for
`r>0`.  Therefore the full Wronskian has its only positive zero at

```text
r_0=sqrt(b/a)=sqrt(log 3/log 2).                      (4.1)
```

It changes sign there.  Hence no column permutation can make this family
globally sign regular on all positive nodes.  Numerical scans of larger
triangles and rectangles likewise show chamber changes, so future claims
must state their node interval.

The chosen chamber is genuinely below the turning point by (2.2), and it
contains arbitrarily many rational nodes.  Thus the global obstruction does
not prevent the rational-time packet needed in Note 729.

## 5. What remains

The block proves endpoint nonvanishing at total multiplicity six.  RTAI
requires a uniform theorem for growing Ferrers lower sets, together with
height/content estimates sharp enough at the square-exponent wall.  The next
mathematical target is therefore:

```text
uniform chamber theorem on [1,6/5]
+ exact denominator/content of the rational-node determinant
+ a strict constant gain in the Philippon ledger.                    (5.1)
```

The present result removes the first possible failure mode: the smallest
nonlinear reciprocal Ferrers block does not lose rank or sign near the
selected branch.

## Status

- `THEOREM`: the `Lambda_2` reciprocal Wronskian factors as (1.2).
- `THEOREM`: all prefix Wronskians are nonzero on `[1,6/5]`.
- `THEOREM`: ordered Hermite/evaluation determinants of total multiplicity
  six are nonzero with fixed sign on that chamber.
- `NO-GO`: global sign regularity fails at (4.1).
- `TARGET`: extend the chamber theorem uniformly to growing Ferrers shapes
  and control arithmetic content.
