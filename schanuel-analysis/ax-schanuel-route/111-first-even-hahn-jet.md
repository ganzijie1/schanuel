# The first separating jet of the Hahn even units

## 1. Taylor recurrence from the bispectral equation

Let

```text
Phi_k(x)=sum_(a=-L)^L p_k(a)exp(ax)
        =x^k(c_(k,0)+c_(k,1)x^2+...).            (1.1)
```

Write `N=2L` and normalize

```text
Phi_k(x)/(c_(k,0)x^k)=1+A_(N,k)x^2+O(x^4).      (1.2)
```

### THEOREM 1.1 -- FIRST-EVEN-HAHN-JET

For `0<=k<=N`,

```text
A_(N,k)=[3N(N+2)-k(k+3)]/[24(2k+3)].            (1.3)
```

For fixed `N`, these numbers are positive and strictly decreasing in `k`.

### Proof

Use the differential equation of note 109,

```text
H_(L,x)Phi_k=k(k+1)Phi_k,
H_(L,x)=2(cosh(x)-1)(partial_x^2-L(L+1))
        +2sinh(x)partial_x.                      (1.4)
```

Substitute `x^k(1+Ax^2+O(x^4))`.  The coefficient of `x^k` is
`k(k+1)`.  At order `x^(k+2)` one obtains

```text
A[(k+2)(k+3)-k(k+1)]
 =L(L+1)-k(k+3)/12.                              (1.5)
```

Since `N=2L`, equation (1.5) is (1.3).

For monotonicity, extend the right side of (1.3) to a real variable `x`.
Its derivative has numerator

```text
-[2x^2+6x+6N(N+2)+9],                            (1.6)
```

up to a positive common denominator, and is therefore negative.  Positivity
at the largest index follows from

```text
A_(N,N)=N/24>0.                                  (1.7)
```

## 2. Separation inside a leading collision

By note 110, a column `(e,r,k,l)` has leading label

```text
(w,m)=(r+k+l, e+k-l).                            (2.1)
```

Inside a fixed collision class `(w,m)`, the pair `(k,l)` determines

```text
r=w-k-l,       e=m-k+l.                          (2.2)
```

Hence distinct columns have distinct pairs `(k,l)`.  The pair of first even
jets

```text
(A_(N,k), A_(N,l))                               (2.3)
```

therefore separates every column in the collision class.

This does not yet prove that the available higher rows give a unisolvent
jet scheme: point separation alone is weaker than multivariate interpolation
regularity.  It does show that no hidden spectral multiplicity remains after
the leading-monomial collision.

### TARGET COLLISION-JET-CHEBYSHEV

Prove that, for every collision polygon defined by

```text
r=w-k-l>=0,       r+|m-k+l|<=L,                  (2.4)
```

the available even row shifts form a regular interpolation lower set on the
nodes `(A_(N,k),A_(N,l))`.  Equivalently, prove that the required bivariate
jet determinant of the exact units `E_(N,k)(x)E_(N,l)(y)` is nonzero.

The strict ordering in (1.3) supplies the one-variable Vandermonde input;
the remaining issue is the Ferrers geometry of (2.4) and the amplitude-unit
convolution.

Note 112 proves the Ferrers geometry and its Cartesian Newton unisolvence.
It replaces the raw-jet formulation by the sharper
`COLLISION-CASIMIR-LIFT`, using the exact Hahn eigenvalues `k(k+1)`.
