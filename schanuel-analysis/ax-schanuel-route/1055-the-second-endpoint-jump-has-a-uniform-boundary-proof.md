# The second endpoint jump has a uniform boundary proof

Status: the second clean endpoint page contributes all eight expected rows,
four at each endpoint, for every `L>=2`.  This is the second all-degree
coupled-page theorem in the filtration.  It does **not** prove the later clean
pages.

## 1. The complete old row set

Put

```text
B=2L+1,                 q*=B+2,
T=exp(t)-1,             t=xy,             w=1/y.
```

At `q*` the positive endpoint rows have deficits

```text
d=2,3,4,5.                                             (1.1)
```

It is essential to quotient by every earlier row.  In normalized coordinates
the old conditions are

```text
q<B:       every deficit d;
q=B:       every d>=2;
q=B+1:     every actual d>=2.                          (1.2)
```

Here the word `actual` means that the removed unit `(1+t w)^L` has been
restored.
In particular the `q=B+1,d=2` row contains the correction
`L[q=B,d=1]`; retaining only the first two endpoint pivots or only the Smith
profile would not impose (1.2).

## 2. The saturated eighteen-family state

Note 1052 identifies the twenty shallow source families

```text
(a,r,v),       0<=r<=a,       a+r+2v<=5,
```

and their normalized generators

```text
g_(a,r,v)=t^r w^(a+r)(2+tw)^r(1+tw)^(-a)
           (exp(tw^2)-1)^v.                          (2.1)
```

Two exact relations have unit pivots over `Q[[t]]`.  Deleting the families
`(1,1,0)` and `(2,1,0)` therefore gives a saturated eighteen-family chart,
not merely a basis over `Q(t)`.  Its intrinsic Smith valuations are

```text
0^6, 2^2, 3, 4, 5^2, 6, 7^2, 9^2, 11.              (2.2)
```

The largest valuation is eleven.  For `L>=5`, so `B>=11`, division by
`T^(B-11)` identifies the long old kernel with one fixed eleven-jet state.
The rows `q<B` have rank

```text
18*11-70=128                                           (2.3)
```

on this model.

## 3. High deficits do not leak through the two omitted rows

Let `G` be the first eighteen `w`-rows of the saturated chart and let `h_d`
be its `w^d` row.  For `18<=d<=29`, exact rational calculation of

```text
c_d=h_d G^(-1)                                        (3.1)
```

shows that every coefficient is in `Q[[t]]`; moreover its coefficients on
the old rows `d=0,1` vanish identically.  The minimum valuations of all the
other coefficients, in order `d=18,...,29`, are

```text
1,1,2,2,3,3,4,4,5,5,6,6.                             (3.2)
```

There is also a uniform tail bound.  In a term of (2.1), let `h_1,h_2,s`
be the contributions from `(2+tw)^r`, `(1+tw)^(-a)`, and the exponential
factor.  If its `w`-degree and `t`-degree are `d,k`, then

```text
d=a+r+h_1+h_2+2s,       k=r+h_1+h_2+s=d-a-s.
```

Since `a<=5` and `s<=(d-a-r)/2`, every entry of `h_d` has valuation at least

```text
ceil((d-5)/2).                                         (3.3)
```

By (2.2), entries of `G^(-1)` have poles of order at most eleven.  Hence for
`d>=30` every coefficient of `c_d` has valuation at least two.  At degrees
`B` and `B+1`, any occurrence of `d=0,1` therefore falls back to degree at
most `B-1`, where all rows are old.  Equations (3.1)--(3.3), together with
the direct finite audit through `d=31`, prove that no unlisted high-deficit
row shrinks the boundary state.

## 4. The complete boundary minor

After the eleven-jet shift, adjoining the `q=B,d>=2` rows raises the rank
from `128` to

```text
144.                                                   (4.1)
```

Restore `(1+t w)^L` exactly, with `t=log(1+T)`.  All sixteen old rows
`q=B+1,d=2,...,17` are independent on the remaining state; they raise the
rank to

```text
160.                                                   (4.2)
```

The four current rows (1.1) raise it to

```text
164.                                                   (4.3)
```

This is certified without specializing `L`.  In the exact rational kernel
basis used by the checker, take all twenty boundary rows (the sixteen rows
in (4.2), followed by the four rows in (4.3)) and state columns

```text
0,1,...,17,22,24.
```

Their determinant is the positive constant

```text
1687485654277588083732497
------------------------------------------------------ . (4.4)
327005215081298928609734701620581959525308825600000000
```

In particular it is nonzero for every integer `L>=5`; there is no generic-
parameter exception.  The checker also includes actual high rows through
deficit `31`, confirming directly that (4.4) is computed after the complete
finite old boundary, rather than after only the first-jump pivots.

## 5. Reflection and the coupled small degrees

For the second page, Note 1054's support-separation criterion is

```text
L>=2*2+1=5.                                           (5.1)
```

Thus for `L>=5` the positive fan vanishes on the four negative endpoints,
and its reflection vanishes on the four positive endpoints.  Two copies of
(4.3) form a block diagonal rank-eight boundary map.

The overlapping degrees `L=2,3,4` are checked on the full coupled matrix,
using all old rows through `q=B+1` and all eight current endpoint rows.  The
old/augmented ranks are

```text
L=2:  69 / 77,
L=3: 127 / 135,
L=4: 201 / 209.                                      (5.2)
```

The same direct audit gives `291/299` at `L=5`.  These are full row ranks
modulo the prime `1000003`; hence they exhibit a nonzero integer minor and
prove the characteristic-zero ranks, rather than supplying only numerical
evidence.

Combining (4.3), (5.1), and (5.2) gives

```text
rank(the eight second-page endpoint rows modulo every old row)=8
for every L>=2.                                      (5.3)
```

## 6. Verification

Run

```text
python tools/check-second-endpoint-transpose-smith.py
python tools/check-second-endpoint-boundary-rank.py
```

The first checker proves the saturated chart, Smith memory eleven, pointed
high-deficit recurrence, and uniform tail valuation.  The second constructs
the exact actual boundary functionals, verifies (4.1)--(4.4), and checks the
coupled small degrees in (5.2).
