# The first endpoint functional is a four-moment map

Status: exact all-`L` compression of the positive endpoint functionals on
the old coupled boundary.  This is not yet the missing right inverse: it
identifies the small moment quotient on which that right inverse must be
constructed.

## 1. Setup

Put

```text
q = 2L+2,                    M_k(x)=sum_u x_u u! S(k,u),
```

where `S(k,u)` is a Stirling number of the second kind.  Write `x_c` for
the coefficient of a Newton column `c` in an old boundary vector
`x in B_(q-1)`.  Note 1039 proves

```text
x_(L,0,u,0)=0                (0 <= u <= 2L).        (1.1)
```

Thus the whole outer positive `Z` edge vanishes before the boundary jump.

For a displayed column family, for example

```text
a_u=x_(L,0,u,1),
```

coefficients of columns absent from the staircase are understood to be
zero.

## 2. The highest endpoint uses only four moments

Define

```text
a_u = x_(L,0,u,1),           b_u = x_(L-1,0,u,0),
c_u = x_(L-2,0,u,0),         d_u = x_(L,1,u,0).
```

Then for every `L>=2`, the transformed row at the new endpoint is

```text
A_(q,3L)(x)
 = M_q(c) + q M_(q-1)(a+(L-1)b+2d).               (2.1)
```

In particular the apparent large old-boundary kernel reaches the highest
positive endpoint through only four one-variable coefficient sequences,
and through only two consecutive Stirling moments.

Here is the direct support calculation.  For a column with positive
frequency `e=L-d`, amplitude depth `r`, amplitude index `h`, and negative
Newton exponent `s`, the endpoint equation is

```text
2s = 2-d-r-h.                                      (2.2)
```

The nonnegative solutions are

```text
(r,d,h,s)=(0,0,0,1),(0,0,2,0),(0,1,1,0),
            (0,2,0,0),(1,1,0,0).                  (2.3)
```

The first solution contributes only when `v=1`, because `S(1,0)=0`;
the second is killed by (1.1).  The remaining amplitude coefficients are
`L-1`, `1`, and `2`.  Substitution in the exact coefficient formula gives
(2.1).

## 3. The next endpoint uses seven overlapping moments

For `L>=3`, also put

```text
e_u = x_(L-1,0,u,1),         f_u = x_(L-3,0,u,0),
g_u = x_(L-1,1,u,0).
```

Then

```text
A_(q,3L-1)(x)
 = q(q-1)L M_(q-2)(a)
   + q M_(q-1)(e)
   + q(q-1) binom(L-1,2) M_(q-2)(b)
   + q(L-2) M_(q-1)(c)
   + M_q(f)
   + q(q-1)(2L-1) M_(q-2)(d)
   + 2q M_(q-1)(g).                               (3.1)
```

Indeed now

```text
2s = 3-d-r-h,
```

and the eight possible quadruples are

```text
(0,0,1,1),(0,0,3,0),(0,1,0,1),(0,1,2,0),
(0,2,1,0),(0,3,0,0),(1,1,1,0),(1,2,0,0).
```

The `(0,0,3,0)` term again lies on the killed outer edge.  The other seven
give (3.1).  Reflection gives the two negative endpoint formulas.

## 4. What remains

The first four-row defect has therefore been reduced to a pair of reflected
finite moment quotients.  A proof still has to show that the restrictions
imposed by all earlier central rows leave two independent positive endpoint
classes (and, by reflection, two negative ones), with a nonzero `4 x 4`
endpoint block.  Equations (2.1) and (3.1) make that target precise: one
must construct old-boundary circuits whose seven displayed Stirling moments
have the required values.  They also explain why a single invisible column
could never have worked.

Run

```text
python tools/check-first-endpoint-four-moment-map.py
```

The checker verifies (2.1) and (3.1) column by column from the original
coefficient formula for `2<=L<=12`; it uses no rank computation and no
interpolated identity.
