# Blowup interpretation of the exponential terminal system

## 1. Normalized spectral derivatives

Recall

```text
X=a(R)U,       Y=a(R)V,       a(R)=t/(1+t).
```

For the exponential columns of note 151,

```text
partial_k^i partial_ell^j exp(kX+ell Y)
 =X^iY^j exp(kX+ell Y).
```

Therefore

```text
U^iV^j exp(kX+ell Y)
 =a(R)^(-i-j) partial_k^i partial_ell^j
    exp(kX+ell Y).                              (1.1)
```

### THEOREM 1.1 -- NORMALIZED-CONFLUENT-VANDERMONDE FORM

The terminal source is the Cartesian confluent exponential system on the
node square

```text
(k,ell) in {0,...,2L}^2,                       (1.2)
```

with rectangular derivative multiplicities `0<=i,j<=L`, normalized by
the exceptional orders `a^(-i-j)`.

This is an identity of formal functions, not only an associated-graded
description.

## 2. Why the normalization is a blowup

In the original chart,

```text
X=tz,       Y=t/z,       XY=t^2,
a=t/(1+t).                                      (2.1)
```

Hence

```text
U=X/a=z(1+t),       V=Y/a=(1+t)/z.             (2.2)
```

At `t=0`, the pair `(X,Y)` collapses to the origin, while `(U,V)` retains
the tangent direction and satisfies `UV=1`.  Equations (2.1)--(2.2) are
the two-chart coordinates of the blowup of the `(X,Y)` origin, followed
by the harmless unit rescaling `t -> a=t/(1+t)`.  The amplitude square
`0<=i,j<=L` is thus a finite rectangle of exceptional-direction jets.

The double-cover equation `t^2=XY` explains the parity splitting of the
coefficient rows.  The later four-state splitting is its ramified
mixed-characteristic refinement after the `3`-adic scaling used in notes
126--145.

## 3. The untwisted comparison system

Without the factors `a^(-i-j)`, the columns

```text
X^iY^j exp(kX+ell Y)                            (3.1)
```

are the tensor product of two ordinary confluent Vandermonde systems.
For each coordinate, nodes `0,...,2L` with multiplicity `L+1` are
unisolvent on polynomials of degree less than

```text
D=(2L+1)(L+1).                                  (3.2)
```

Thus the coefficient rows `X^A Y^B`, `0<=A,B<D`, give an explicit square
minor of (3.1) whose determinant is a product of nonzero node differences
and factorials.

The full problem is not this standard theorem: the exceptional
normalizations in (1.1) shift radial order by an amount depending on the
derivative label `(i,j)`.  They turn the rectangular monomial minor into
the selected staircase plus terminal parity comb.

## 4. Geometric form of the remaining target

Let `Bl_0 A^2` be the blowup of the spectral plane at the origin and let
`E` be its exceptional divisor.  Formula (1.1) places the `(i,j)` source
component in an exceptional twist of total order `i+j`.  The amplitude
Koszul resolution of note 150 resolves the finite rectangle of these
twists.

### TARGET BLOWUP-JET-EVALUATION-ACYCLICITY

Construct the finite sheaf complex on the truncated formal neighbourhood
of `E` whose local sections are (1.1), and prove:

1. its restriction off `E` is the standard confluent Vandermonde
   isomorphism of Section 3;
2. its restriction to `E` is the coordinate-edge Jacobi complex of notes
   146--148;
3. its Cech overlap is the A3 matrix factorization of notes 143--145;
4. it has no higher cohomology, and its global-section basis is exactly the
   selected terminal staircase and parity comb.

The desired all-`L` determinant follows immediately from this target.
This is now a concrete algebraic-geometric vanishing problem on a rational
surface.  Symplectic geometry may reinterpret the blowup and its moment
polytope, while toric localization may compute the boundary characters,
but neither replaces item 4: the necessary statement is exact acyclicity
of this finite jet complex.

## 5. Relation to the projective moment triangle

The barycentric amplitude triangle of note 149 and the rectangle basis of
note 150 are two toric presentations of the exceptional-direction lattice.
The current formulation supplies the missing spectral meaning: their
lattice points label normalized derivatives of the exponential kernel.

Accordingly, a viable geometric proof should compare two bases of the same
equivariant Euler characteristic:

```text
terminal staircase coefficients
    <-> normalized confluent jets on the blowup. (5.1)
```

The local fixed-point contributions are already nonzero by notes 147--148.
What remains is to show that the localization comparison is represented by
a filtered isomorphism over the integral lattice, rather than merely an
equality of dimensions or characters.
