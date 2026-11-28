# Simultaneous transverse J-control from Waldschmidt's box construction

## 1. Vector-valued auxiliary constraint

Let

```text
D=partial_Z+J,   J=W partial_W,
P(Z,W)=sum p_(i,j) Z^i W^j.
```

For each `b>=0`, the exponential polynomial associated with `J^bP` is

```text
f_b(z)=(J^bP)(z,exp z)
      =sum p_(i,j) j^b z^i exp(jz).               (1)
```

In Waldschmidt's proof, require the small derivative inequalities not only
for `f_0` but simultaneously for `f_0,...,f_H`.  This multiplies the number
of complex linear forms in Lemma 3.3 by `H+1`.  The factors `j^b` add at most
`H log(B+1)` to the elementary coefficient bound.  Consequently the same
proof gives a nonzero integer `P` satisfying

```text
deg_Z P<=A, deg_W P<=B, H(P)<=exp(Delta+O(1)),
sup_(|z|<=r)|f_b(z)|<=exp(-U+O(1)), 0<=b<=H,       (2)
```

provided the ordinary size condition is strengthened to

```text
C (H+1) U^2 <= Delta (A+1)(B+1)                  (3)
```

for an absolute constant `C`, and

```text
H log(B+1)=o(U).                                  (4)
```

This is a direct vector-valued repetition of Lemma 3.3 plus Lemma 3.4, not
an assertion that a generic Waldschmidt polynomial already has property
`(2)`.

### Exact independence of the added constraints

At the origin, the row indexed by `(k,b)` and column indexed by the monomial
`Z^iW^j` is

```text
(D^kJ^b Z^iW^j)(0,1)=(k)_i j^(k-i+b).             (3a)
```

If `K<=A+1` and `H<=B`, the rows with `0<=k<K`, `0<=b<=H` have exact rank

```text
K(H+1).                                           (3b)
```

To prove this, suppose a linear combination of the rows is zero.  Test it
first on `Z^(K-1)W^j`: only the rows with `k=K-1` survive, giving a polynomial
of degree at most `H` that vanishes at the `B+1` integers `j=0,...,B`.
All its coefficients vanish.  Descend successively through
`i=K-2,...,0`.  Thus every row coefficient is zero.

The exact computations in `computations/transverse_j_origin_rank.py` recover
this rank in every tested case.  For example, `(A,B,K,H)=(4,3,4,2)` gives a
`12` by `20` matrix of rank `12`, with Smith factors

```text
1,1,1,1,2,2,2,2,2,6,6,6.
```

Hence the linear factor `H+1` in `(3)` is a real constraint cost, not an
artifact of a coarse proof.

## 2. Conversion from D-jets to ordinary jets

The operators `D` and `J` commute.  Hence

```text
partial_Z^r D^k P=(D-J)^r D^kP
 =sum_(b=0)^r (-1)^b binom(r,b) D^(k+r-b)J^bP.     (5)
```

Cauchy's estimate applied to every `f_b` in `(2)` therefore controls the
right side of `(5)`.  As long as the factorial, binomial, and grid-shift
costs satisfy

```text
(k+r)log(k+r)+r log 2+O(r log M)=o(U),             (6)
```

all ordinary `Z`-jets through order `r<=H` remain
`exp(-U+o(U))`-small at the Roy grid and at the signed near-return packet.

For

```text
q_(m,n,k)(X,Y)=D^kP(mX+nY,2^m3^n),
```

this gives small ordinary partial derivatives

```text
partial_X^a partial_Y^b q_(m,n,k)(x,y)
 =m^a n^b partial_Z^(a+b)D^kP(zeta,exp zeta)       (7)
```

for `a+b<=H`, after the already-audited denominator cost.

Thus the construction converts one small evaluation functional into `H+1`
small ordinary Taylor functionals, exactly the kind missing from the earlier
simultaneous-resultant attempt.

## 3. Roy exponent budget

The largest power-scale value allowed by `(3)` is

```text
H=N^h,  h<1+t0+t1-2u.                             (8)
```

For the standard parameters this gives

```text
h<1+1.2+0.5-2(1.3)=0.1.                           (9)
```

Condition `(4)` and the error terms in `(6)` are then subcritical.  We obtain
`N^(0.1-o(1))` genuinely small ordinary Taylor columns, rather than only the
rank-one evaluation column.

## 4. Exact limitation

This improvement alone does not close the determinant.  The curve section
rank is of order

```text
N^t0=N^1.2,
```

so `N^0.1` columns are still a vanishing fraction.  More decisively, the
multivector Waldschmidt short space has exceptional codimension

```text
C_exception=O(U^2/Delta)=O(N^(2u-1))=O(N^1.6),    (10)
```

which is larger than the rank `N^t0` of the target curve quotient.  Pure
dimension theory therefore cannot force even one of the short directions to
survive in that quotient.

The next required input is structured: the curve quotient or its tangent-
jet map must be shown to interact with the disjoint `W`-mode blocks from
`MULTIVECTOR-WALDSCHMIDT-BLOCKS.md`.  An unfiltered successive-minima theorem
cannot bridge `(10)`.

Moreover, `ROY-TRANSVERSE-PARAMETER-OPTIMIZATION.md` proves uniformly over
the entire admissible parameter region that the available exponent satisfies
`h<t1` and `h<t0`.  Hence neither the full `J`-spectrum nor a full curve-jet
basis can be recovered by this vector-valued constraint alone.
