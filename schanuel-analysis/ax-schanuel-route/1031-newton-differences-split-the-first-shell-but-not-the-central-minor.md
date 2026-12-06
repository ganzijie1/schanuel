# Newton differences split the first shell but not the central minor

Status: two explicit unitriangular column changes, an exact first-shell
factorization, and a universal obstruction to the resulting naive
block-triangular/total-positive proof.  The changes preserve the explicit
staircase of Note 1027, but they do **not** prove its determinant nonzero.

## 1. The two changes are defined before elimination

Put

```text
X=xy,  Y=x/y,  e=i-j,  r=min(i,j).
```

For each fixed `(i,j,v)` replace the node columns in the `u` direction by
forward differences, and do the same in `v`.  Thus

```text
exp(uX) -> (exp(X)-1)^u,
exp(vY) -> (exp(Y)-1)^v.                          (1.1)
```

For fixed `e,u,v`, the amplitude factor is

```text
y^e (1+x)^|e| ((1+x)^2)^r.
```

Apply the ordinary Newton change in the last power:

```text
((1+x)^2)^r -> (((1+x)^2)-1)^r=x^r(2+x)^r.       (1.2)
```

The resulting column is

```text
F_(e,r,u,v)=y^e x^r(1+x)^|e|(2+x)^r
            (exp(xy)-1)^u(exp(x/y)-1)^v.          (1.3)
```

These are not pivot-discovered operations.  Each new `u` column uses only
old indices at most `u`, each new `v` column only indices at most `v`, and
each new `r` column only old indices at most `r` with `e` fixed.  Decreasing
one of these indices remains inside the total-degree lower set `Lambda_L`.
Consequently the three changes restrict to unitriangular square matrices on
`Lambda_L` for every `L`, and preserve its determinant up to sign one.

## 2. Exact transformed entries

Let `{p\brace u}` be a Stirling number of the second kind, and let `a_h` be
the coefficient of `x^h` in

```text
(1+x)^|e|(2+x)^r.
```

After multiplying row `(q,n)` by `q!`, its entry in (1.3) is

```text
q! sum_h a_h u!{p\brace u} v!{s\brace v}/(p!s!), (2.1)
```

where

```text
p+s=q-r-h,  p-s=n-e.                              (2.2)
```

Terms with nonintegral or negative `p,s`, or with `p<u,s<v`, vanish.  This
gives an integral, nonnegative matrix and proves the valuation

```text
entry(q,n;e,r,u,v)=0 whenever q<r+u+v.            (2.3)
```

The first nonzero row has

```text
q=r+u+v,  n=e+u-v,                               (2.4)
```

with a positive coefficient.  Thus Newton elimination turns the problem
into a filtered matrix, but its associated graded labels are only the pairs
`(r+u+v,e+u-v)`.

## 3. A genuine first-shell factorization

At `q=0`, (2.3) leaves exactly the columns

```text
(e,r,u,v)=(e,0,0,0),  -L<=e<=L.
```

They all belong to `Lambda_L`, and their coefficients are `y^e`.  Against
the central rows `(0,n)`, `-L<=n<=L`, this is the identity matrix.  Every
other transformed column vanishes on those rows.  Hence the selected minor
has the exact block form

```text
[ I_(2L+1)  0 ]
[     *      R ],                                (3.1)
```

and its determinant is `det R`.  This removes the first `2L+1` rows and
columns uniformly, without rank computation.

There is no analogous diagonal-block conclusion from the valuation alone.
On the tested staircases the cumulative column-minus-row slack for the
filtration `r+u+v<=q` is zero only after `q=0` and at the final cutoff.
More decisively, the leading labels collide heavily:

| `L` | size | distinct leading `(q,n)` labels | leading defect lower bound | largest collision |
|---:|---:|---:|---:|---:|
| 1 | 27 | 20 | 7 | 3 |
| 2 | 208 | 75 | 133 | 6 |
| 3 | 761 | 166 | 595 | 10 |

These are finite data, but the collision mechanism (2.4) is uniform.  In
particular the transformed determinant is not a product of its first
nonzero entries.

## 4. Total positivity still fails after both changes

The obstruction is again universal.  For every `L>=1`, take transformed
rows

```text
(1,0), (2,-1), (2,0)
```

and transformed columns, written in the original `(i,j,u,v)` labels,

```text
(0,0,1,1), (1,0,0,1), (1,1,0,0).
```

All belong to the relevant central band and `Lambda_L`; their total degrees
are two.  Formula (2.1) gives the fixed block

```text
[ 0 1 2 ]
[ 0 1 0 ]                                       (4.1)
[ 2 2 2 ]
```

Exhausting the six row and six column orders shows that none makes all its
`2x2` minors nonnegative.  Therefore even after the explicit Newton and
amplitude changes, the whole matrix cannot directly be the path matrix of
an ordinary nonnegative planar network in compatible boundary order.  This
does not exclude a determinant-specific signed cancellation, a further
nonlocal row change, or a more refined multilevel filtration.

## 5. What the experiment changes

The useful gain is exact but limited: the natural Newton operations are
compatible with the non-circular staircase and peel off the complete
`q=0` shell.  The proposed simple completion fails for two independent
reasons: the associated graded has large collisions, and a fixed residual
`3x3` block is not permutationally TN2.  Any continuation of this route must
resolve collision classes with higher coefficients, much as the Smith
chains of Note 1026 do, rather than expect ordinary triangularity or direct
LGV positivity.

## 6. Verification

Run

```text
python tools/check-newton-amplitude-central-staircase.py 1 2 3
```

The checker constructs `Lambda_L` before every matrix, verifies closure
under the three changes, evaluates (2.1), checks exact rank for `L=1,2` and
modular rank for `L=1,2,3`, records the collision data, and checks all 36
orders of (4.1).  The formulas and first-shell factorization above are
uniform; the larger rank and collision calculations are finite audits.
