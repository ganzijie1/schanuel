# The clean endpoint-band formula is uniform in L

Status: an all-degree combinatorial theorem upgrading the finite clean-range
observation in Note 1045.  It identifies the exact target of the remaining
old-boundary right inverse, but does not prove that right inverse exists.

## 1. Statement

Let `L>=2` and let `Lambda_L` be the total-degree initial staircase of
Note 1027.  For a Newton column `c=(i,j,u,v)`, put

```text
q0(c)=min(i,j)+u+v,       n0(c)=i-j+u-v.
```

For every page in the clean range

```text
2L+2 <= q <= 4L-1,                              (1.1)
```

the central target and the labels supplied by the new shell are exactly

```text
R_q = {-(q+L-2),...,q+L-2},
D_q = {-(5L-q),...,5L-q}.                       (1.2)
```

Consequently the quotient `E_q=R_q/D_q` is the union of two endpoint
bands and

```text
dim E_q = 4(q-2L-1).                            (1.3)
```

Thus the sequence `4,8,12,...` is uniform, not a pattern inferred from
`L<=5`.

## 2. The target interval

Throughout (1.1),

```text
floor(q/(2L+1))=1.
```

The central correction in the definition of the row staircase is therefore

```text
c(q)=floor((3+1)/2)=2.
```

Substitution in the exact central bounds immediately gives

```text
[-L-q+2,L+q-2],
```

which is the first formula in (1.2).

## 3. Sharp bounds for every new-shell label

Write `r=min(i,j)`, `e=i-j`, and `s=u+v=q-r`.  The box constraints give

```text
|e|<=L-r,             0<=u,v<=2L.               (3.1)
```

If `s>=2L`, then

```text
|u-v|<=4L-s,
|n0|<=L-r+4L-(q-r)=5L-q.                        (3.2)
```

If `s<=2L`, then `r>=q-2L`, and hence

```text
|n0|<=L-r+s=L+q-2r<=5L-q.                       (3.3)
```

So no shell column has a label outside the second interval in (1.2).

Conversely put `alpha=5L-q` and `beta=alpha-L=4L-q`.  The range (1.1)
implies `beta>=1`.  Take `r=0` and `u+v=q`.  As `u,v` run through their
box, their differences run through

```text
-beta,-beta+2,...,beta.                         (3.4)
```

For each value in (3.4), adding an arbitrary frequency `e in [-L,L]`
gives an integer interval.  Their union

```text
[w-L,w+L],       w=-beta,-beta+2,...,beta
```

equal to the whole `[-alpha,alpha]`.  Equivalently, every integer in that
interval is `e+u-v` for an `r=0` shell column.  Such a representative has
total degree

```text
i+j+u+v=q+|e|<=q+L<=5L-1.                       (3.5)
```

## 4. These representatives really lie in Lambda_L

The staircase omits the final `Delta_L` columns in total-degree order,
where Note 1027 proves

```text
Delta_L <= (2L+1)^2.                            (4.1)
```

Use complementary coordinates

```text
a=L-i, b=L-j, c=2L-u, d=2L-v.
```

Every quadruple with `a+b+c+d<=L` is inside the source box and has original
total degree at least `5L`.  There are

```text
binom(L+4,4)                                    (4.2)
```

such columns.  For `L>=5`, (4.2) is at least `(2L+1)^2`; for `L=3,4`,
direct substitution in the quasipolynomial of Note 1027 gives respectively
`35>23` and `70>13`.  Hence for every `L>=3` all omitted columns can be
chosen above total degree `5L-1`, and every representative in (3.5) belongs
to `Lambda_L`.  The remaining base case `L=2` is a direct finite listing;
the same interval is present despite two omissions in the top tie layer.

This proves the second equality in (1.2) for every `L>=2`.

## 5. Consequence for the proof strategy

The diagonal shell map is explicitly invertible on `D_q` by Note 1045.
Therefore, throughout (1.1), page surjectivity is equivalent to constructing

```text
[-q-L+2,-5L+q-1] union [5L-q+1,q+L-2]
       ---> B_(q-1).                             (5.1)
```

The two intervals have equal length `2(q-2L-1)`.  Any all-degree proof can
now be judged against this exact growing target: a fixed four-state or
fixed-width boundary module cannot suffice, whereas a depth-growing Newton
moment recursion could.

Run

```text
python tools/check-uniform-clean-endpoint-bands.py
```

The checker audits the inequalities and the explicit label construction
through `L=1000`, and exhaustively verifies the exceptional base case
`L=2` against the actual staircase.
