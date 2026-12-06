# Presaturation Birkhoff--Hermite rank on an oblique grid

## 1. The two-dimensional universal matrix

Let `n=2V+1`. Let `(x,y)` be any invertible linear coordinate system on
the Cartesian grid

```text
Gamma={-V,...,V}^2.                                       (1.1)
```

At each transformed grid point take a curvilinear jet of length `U+1` in
the `x` direction. The interpolation matrix has rows

```text
x^q y^k,       0<=q<T,       0<=k<n,                       (1.2)
```

and columns indexed by a point of `Gamma` and a divided `x`-derivative
order `0<=b<=U`. Its entries are exactly the `m=2` specialization of
(1.2) in note 255.

### TARGET 1.1 -- UNIVERSAL PRESATURATION RANK

For every invertible frame and every

```text
T<(U+1)n,                                                   (1.3)
```

the matrix (1.2) has row rank `Tn`.

At equality, extra exceptional factors are allowed; the target concerns
the strict presaturation range needed when `T=o(UV)`.

## 2. Equivalent vanishing statement

Target 1.1 is equivalent to the following Birkhoff--Hermite uniqueness
claim: if

```text
P(x,y)=sum_(q<T,k<n)c_(qk)x^q y^k                          (2.1)
```

satisfies

```text
partial_x^[b] P(x_nu,y_nu)=0
for every nu in Gamma and 0<=b<=U,                         (2.2)
```

then `P=0`.

This is not ordinary total-multiplicity interpolation. Conditions (2.2)
give only derivatives in one oblique direction, so Bezout with ordinary
fat points is insufficient.

## 3. Exact evidence and the saturation exception

The case `U=0` is now a theorem: note 258 proves Target 1.1 for every
`T<n` and every invertible frame in characteristic zero.  Its coefficient-
gap proof also identifies why the argument fails by exactly one coefficient
at terminal saturation.

For `n=3,U=0,T=3`, symbolic calculation gives the square determinant

```text
64 det(a,v)^5
 (A^2D^2+ABCD+B^2C^2)
 (A^2D^2+4ABCD+B^2C^2).                                   (3.1)
```

Thus extra exceptional frames really occur at saturation. For example,
one real algebraic root of the last factor has rank profile

```text
T=1:3,       T=2:6,       T=3:8,       T=4:9.              (3.2)
```

The defect is a one-step delay, not persistent loss.

For the strict presaturation case `n=3,U=0,T=2`, the gcd of all 84
nonzero maximal minors is

```text
4 det(a,v)^2.                                               (3.3)
```

Hence the rank is six for every invertible frame.

For `n=3,U=1`, exhaustive enumeration over `F_7` gives full rank for
every invertible frame at `T=3,4,5`; defects first appear at the saturation
order `T=6`. These checks are finite-model diagnostics only.

## 4. Higher-dimensional form

Let `Gamma={-V,...,V}^m`, let `a,v_1,...,v_(m-1)` be an invertible
frequency frame, and let `E_V` be a tangent polynomial lower set of
dimension asymptotic to `(2V+1)^(m-1)`. Form the rows

```text
(a dot nu)^(q-b) product_j(v_j dot nu)^(kappa_j),
0<=q<T,       kappa in E_V,       0<=b<=U.                 (4.1)
```

### TARGET 4.1 -- UNIFORM PRESATURATION BLOCK RANK

There is a constant `c_m>0` such that, for every invertible frame,

```text
T<=c_m(U+1)(2V+1)                                          (4.2)
```

implies maximal row rank in (4.1), after replacing `E_V` by an intrinsic
Okounkov/Noether tangent lower set of comparable size if necessary.

The minimal-envelope regime has `U,V asymp L` and
`T=L^(3/2-o(1))`, so (4.2) has a power margin.

## 5. Consequence for the Gauss exception

Target 4.1 would make the persistent exceptional locus in note 255 empty
throughout the required presaturation range. The characteristic condition
`dh(a)=0` remains separate and is already reduced to the additive cylinder
in note 246.

The rank part of the collision route would then no longer require a new
classification of logarithmic Gauss images. The remaining arithmetic task
would be to exhibit a maximal minor whose primitive height, after the
known tensor contents are removed, is `O(DT^2)` rather than
`O(DT^2 log V)`.

## 6. Possible proof mechanisms

The exact vanishing form (2.1)--(2.2) suggests three routes:

1. a multiplicity version of the Cartesian-grid footprint theorem for a
   single oblique derivative;
2. subresultant control of the transformed grid ideal, showing that its
   block Krylov indices can deviate from the balanced value `(U+1)n`
   only near the terminal layers; or
3. self-dual splitting of the block Hankel pencil, combining a regularity
   upper bound with the Frobenius pairing of the curvilinear grid algebra.

General Birkhoff interpolation on rectangular nodes does not currently
supply Target 1.1 as a black box; the directional and strict-
presaturation hypotheses are the additional structure to exploit.
