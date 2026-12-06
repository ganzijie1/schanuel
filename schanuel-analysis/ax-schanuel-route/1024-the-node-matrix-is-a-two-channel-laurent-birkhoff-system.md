# The node matrix is a two-channel Laurent--Birkhoff system

Status: exact structural reformulation, plus a small obstruction to the most
naive total-positivity proof.  This note does **not** prove the central-band
minor of Note 1022.

## 1. The double-cover coordinates

For a node column `(i,j,u,v)`, Note 1023 gives

```text
y^(i-j) (1+x)^(i+j) exp(xuy+xv/y).                 (1.1)
```

Put

```text
X=xy,  Y=x/y,  Z=XY=x^2.                          (1.2)
```

The row lattice splits according to the parity of `q+n`.  Write `m=i+j` and
define the two Laurent--Pascal symbols

```text
E_m(Z)=sum_(h>=0) binom(m,2h)   Z^(-h),
O_m(Z)=sum_(h>=0) binom(m,2h+1) Z^(-h).            (1.3)
```

Then the even rows are coefficients of

```text
X^i Y^j E_(i+j)(XY) exp(uX+vY),                    (1.4)
```

and, after shifting both bidegrees by one half, the odd rows are coefficients
of

```text
X^i Y^j O_(i+j)(XY) exp(uX+vY).                    (1.5)
```

More explicitly, if `q+n` is even and
`P=(q+n)/2, S=(q-n)/2`, the entry is

```text
q! sum_h binom(i+j,2h)
       u^(P-i+h) v^(S-j+h)/((P-i+h)!(S-j+h)!).     (1.6)
```

If `q+n` is odd, put
`P=(q+n+1)/2, S=(q-n+1)/2`; the entry is

```text
q! sum_h binom(i+j,2h+1)
       u^(P-i+h) v^(S-j+h)/((P-i+h)!(S-j+h)!).     (1.7)
```

Terms with a negative factorial argument are zero.  Equations (1.6)--(1.7)
are obtained by writing the amplitude exponent as
`k=i+j-2h` or `k=i+j-(2h+1)`.  Thus they are identities over the integers,
not asymptotic highest-weight formulas.

This identifies the remaining matrix as a two-channel bivariate Birkhoff--
Hermite interpolation problem on the Cartesian node grid
`(u,v) in {0,...,2L}^2`.  The defects in the single leading matrix of Note
1023 are exactly what is lost by replacing `E_m,O_m` with their constant
terms.

## 2. A rank-two Pascal transfer matrix

Pascal's identity gives

```text
E_(m+1)=E_m+Z^(-1) O_m,
O_(m+1)=O_m+E_m,                                   (2.1)
```

or

```text
[E_(m+1)]   [1 Z^(-1)] [E_m]
[O_(m+1)] = [1    1   ] [O_m].                    (2.2)
```

Over a quadratic extension these are the even and odd parts of
`(1+Z^(-1/2))^m`.  The transfer determinant is `1-Z^(-1)`.  Consequently a
promising filtered proof should retain the full two-channel transfer rather
than add the lambda corrections one at a time.  A precise possible target is
to construct a staircase for which multiplication by (2.2), followed by the
standard Cartesian confluent-Vandermonde elimination, is block triangular.
No such uniform staircase is proved here.

## 3. The two diagonal symbols are Pólya-frequency sequences

There is nevertheless genuine total positivity inside each parity channel.
With `w=Z^(-1)` and `t^2=w`,

```text
E_m(w)=((1+t)^m+(1-t)^m)/2,
O_m(w)=((1+t)^m-(1-t)^m)/(2t).                    (3.1)
```

The zeros are explicit:

```text
zeros(E_m) = {-tan^2((2a+1) pi/(2m))},
zeros(O_m) = {-tan^2(a pi/m)},                     (3.2)
```

with one representative for each zero and the ranges truncated to the
respective degrees.  They are distinct negative real numbers.  Therefore
each polynomial is a positive constant times a product

```text
prod_a (1+rho_a w),  rho_a>0.                     (3.3)
```

The lower-triangular Toeplitz convolution matrix of its coefficients is a
product of nonnegative bidiagonal matrices, and is consequently totally
nonnegative.  Thus every *individual* even or odd diagonal-correction tower
has sign-coherent minors.  This is useful information for a future
Cauchy--Binet proof: the sign obstruction does not originate inside the
Pascal corrections, but in their coupling to the two-dimensional central
truncation.

## 4. Why ordinary total positivity does not apply directly

All entries in (1.6)--(1.7) are nonnegative at the integer nodes, but the
matrix is not totally nonnegative in the natural row and lexicographic
column orders.  Already for `L=1`, rows

```text
(q,n)=(0,-1),(1,-2)
```

and columns

```text
(0,1,0,1),(0,1,0,2)
```

give the positive minor

```text
det [[1,1],[1,2]]=1,
```

whereas columns

```text
(0,1,0,2),(0,1,1,1)
```

give

```text
det [[1,1],[2,1]]=-1.                              (4.1)
```

Hence a direct appeal to the usual one-dimensional Chebyshev/strict-total-
positivity theorem cannot prove the desired determinant.  This does not rule
out a specially ordered planar-network minor or sign-coherent Cauchy--Binet
expansion; it says that such extra structure must be exhibited.

## 5. Geometry and theta/modular interpretations

The change `(x,y)->(X,Y)` is a twofold torus cover, and in logarithmic
coordinates it rescales the standard log-symplectic form.  That observation
explains the parity split but supplies no nondegenerate pairing on the finite
central row set.  Likewise, the finite sums over `u,v` are exponential-node
sums, not theta series: Poisson completion would introduce rows and nodes
absent from the determinant.  At present neither symplectic geometry nor a
modular transformation yields a rank bound.  The exact usable geometric
content is the Cartesian-grid Birkhoff formulation (1.4)--(1.5).

## 6. Verification

Run

```text
python tools/check-parity-laurent-birkhoff.py
```

The checker compares the literal node coefficient with (1.6)--(1.7) in more
than a million low-degree cases, verifies (2.1) through amplitude degree 100,
and checks both signed minors in (4.1).  These finite tests audit the formulas;
the binomial reindexing above proves them in every degree.
