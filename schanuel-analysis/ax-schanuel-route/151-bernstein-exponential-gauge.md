# Bernstein exponential gauge for the terminal kernel

## 1. Exact removal of the tanh powers

Put `N=2L` and

```text
X=a(R)U,       Y=a(R)V,       E=exp(X),       F=exp(Y).
```

The global hyperbola normal form of note 129 contains

```text
tanh(X/2)^k tanh(Y/2)^ell,       0<=k,ell<=N.   (1.1)
```

Since

```text
tanh(X/2)=(E-1)/(E+1),
```

multiplication by the common unit `(E+1)^N` changes the first packet to

```text
(E-1)^k(E+1)^(N-k),       0<=k<=N.             (1.2)
```

These are the homogeneous Bernstein basis pulled back by the two linear
forms `E-1,E+1`.  Hence (1.2) is a basis of the polynomials in `E` of
degree at most `N`.  Its change-of-basis determinant is nonzero (indeed a
power of `2`).  Applying the same argument to `F` gives an invertible
tensor source change from (1.1) to

```text
E^k F^ell=exp(kX+ell Y),       0<=k,ell<=N.      (1.3)
```

### THEOREM 1.1 -- BERNSTEIN-EXPONENTIAL-GAUGE

Finite-source saturation is equivalent to nonsingularity on the selected
central and terminal rows of the columns

```text
U^e R^r exp(k a(R)U+ell a(R)V),       e>=0,
V^(-e)R^r exp(k a(R)U+ell a(R)V),     e<=0,      (1.4)
```

with the usual amplitude triangle and `0<=k,ell<=2L`.

### Proof

Multiply every output by

```text
G=(E+1)^N(F+1)^N.                              (1.5)
```

It is a formal unit with constant term `2^(2N)`.  Multiplication by `G`
is lower triangular in radial order with nonzero scalar diagonal.  Before
the terminal crossing all lower rows are already spanned by the selected
central interval rows.  The same radial induction as in Section 3 of note
120 therefore shows that (1.5) preserves the terminal quotient and its
quota-comb determinant.  The two Bernstein changes are invertible source
changes, proving the claim.

This argument is characteristic zero.  It is not a reduction modulo `3`,
so the factors `2` are units throughout.

## 2. Insert the exact amplitude rectangle

By Theorem 2.1 of note 150, the amplitude triangle in (1.4) is integrally
equivalent to

```text
U^iV^j,       0<=i,j<=L.                       (2.1)
```

Consequently the complete terminal source is exactly equivalent to

```text
K_(i,j,k,ell)=U^iV^j exp(kX+ell Y),
0<=i,j<=L,       0<=k,ell<=2L.                 (2.2)
```

The number of columns is

```text
(L+1)^2(2L+1)^2,                               (2.3)
```

which is the selected-row count.  Thus the former tanh-amplitude
convolution is a rectangular exponential-polynomial interpolation problem.

## 3. The ramified Appell coordinate

The exponential coordinates are especially simple in the original chart:

```text
X=tz,       Y=t/z,       XY=t^2.                (3.1)
```

However the hyperbola coordinates satisfy

```text
U=z(1+t),       V=(1+t)/z.                     (3.2)
```

Thus passage from `(U,V,R)` to `(X,Y)` is ramified at `R=0`: recovering
`t` from `(X,Y)` requires the double cover

```text
t^2=XY.                                        (3.3)
```

On this cover, (2.2) becomes

```text
z^(i-j)(1+t)^(i+j) exp(k tz+ell t/z).           (3.4)
```

The spectral part is now the ordinary two-variable Appell kernel.  All
remaining coupling is carried by the finite amplitude factor in (3.4)
and by descent across the ramification (3.3).  In particular, no further
identity for the coefficients of `tanh` is needed.

## 4. Consequences for the four-state complex

For fixed `(i,j)`, differentiation in `X,Y` gives

```text
partial_X^p partial_Y^q exp(kX+ell Y)
 =k^p ell^q exp(kX+ell Y).                     (4.1)
```

Hence every unramified spectral block is a tensor product of ordinary
confluent Vandermonde matrices on the integer nodes `0,...,2L`.  The local
Ferrers determinants of note 126 are the collision-ordered form of these
Vandermonde blocks.

The repeated natural rows found by
`tools/analyze-collision-row-allocation.py` are therefore not failures of
spectral interpolation.  They measure the failure of the ramified
amplitude descent to split globally.  The four residue states and the A3
Koszul complex of notes 127 and 143 encode precisely that descent.

### REDUCTION 4.1 -- RAMIFIED-APPELL-DESCENT

It remains to construct a filtered comparison from the selected
`(t,z)`-coefficient quotient to the standard Appell divided-power rows in
`(X,Y)` such that:

1. its diagonal spectral blocks are the Vandermonde isomorphisms (4.1);
2. its amplitude descent is the rectangle Koszul complex of note 150;
3. its ramification boundary map is the four-state A3 map of note 143;
4. the terminal parity comb is the Gorenstein-dual boundary basis.

Items 1 and 2 are now exact.  Notes 144--148 prove item 3 locally on every
boundary component.  The remaining all-degree issue is the global filtered
compatibility and item 4.

## 5. Collision-support diagnostic

The natural `d=0` Ferrers rows have total multiplicity equal to (2.3), but
for every computed `L>=2` their union has only

```text
28L^2+2                                         (5.1)
```

distinct rows; the largest multiplicity is

```text
(L+1)(L+2)/2.                                   (5.2)
```

These identities have been checked through `L=20` by
`tools/analyze-natural-row-support.py`.  They are diagnostics rather than
all-degree theorems here.  Their quadratic support versus quartic total
multiplicity makes clear why a direct block-diagonal assembly of the local
Ferrers minors cannot work: the nonzero A3 residue arrows are essential.
