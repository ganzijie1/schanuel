# Non-coordinate primitive-Plucker sketch

## 1. A bounded integral non-coordinate selection

Let

```text
A in Z^(r+1 by n),   B in Z^(r by n)
```

have full row rank, with `B` obtained by deleting the constant row of `A`.
There is a sign matrix

```text
S in {+1,-1}^(n by r+1)
```

such that `det(A S)` is nonzero.

Indeed, `det(A S)` is a multilinear polynomial in the entries of `S`.
It is not the zero polynomial because Cauchy--Binet contains a nonzero
maximal minor of `A`.  A multilinear polynomial that vanishes on the whole
Boolean cube is zero, so some sign specialization is nonzero.

This gives an integral non-coordinate `(r+1)`-column sketch.  Each sketched
source column is a signed sum of all original source columns; therefore a
Roy-small evaluation remains small up to the harmless factor `n`.

## 2. Primitive quotient after sketching

For `A_S=A S` and `B_S=B S`, the top primitive Plucker vector of the square
matrix `A_S` has norm one: it has a single coordinate `det(A_S)`, divided by
its own content.  The adjacent primitive vector is the vector of the `r+1`
cofactors of `B_S`, divided by their gcd.  Hence

```text
covol(Q_S)
 = ||cof(B_S)/gcd(cof(B_S))||_2
 <= ||cof(B_S)||_2.                            (1)
```

If `M=max |(B_S)_(i,j)|`, Hadamard gives the explicit bound

```text
log covol(Q_S)
 <= r log M + (r/2) log r + (1/2) log(r+1).    (2)
```

Since every entry of `B_S` is a sum of `n` original entries,

```text
M <= n ||B||_infinity.                         (3)
```

Equations (1)--(3) are a constructive primitive-Plucker bound with no
coordinate-subbox conditioning loss.

## 3. Roy-scale cost

For the curve Macaulay map,

```text
r                = N^(t_0+o(1)),
log ||B||_infinity = N^(h+o(1)),
h=max(1,t_0,2t_1),
log n            = N^o(1).
```

Thus (2) gives

```text
log covol(Q_S) <= N^(t_0+h+o(1)).              (4)
```

The non-coordinate selection removes the catastrophic confluent-coordinate
determinant loss, but it does not remove multiplication by the curve rank.
Roy admissibility gives

```text
t_0+h >= (1+t_0+t_1)/2 > u,
```

so (4) is still supercritical.

## 4. Why random Gram preservation is insufficient

For independent centered unit-variance entries of `S`, Cauchy--Binet/Wishart
moments give

```text
E det(A S)^2 = (r+1)! det(A A^T)
```

and the analogous formula for the sum of squared maximal minors of `B S`.
This shows that a non-coordinate sketch can preserve real Gram volume up to
rank-dependent factors.  It does not preserve the primitive content of the
two exterior vectors.  After the square projection the entire determinant
of `A S` is divided out as content, while the primitive cofactor vector of
`B S` still carries `r`-fold coefficient-height growth.

The distinction is exactly the finite-versus-archimedean issue already seen
in the certificate quotient: good singular values do not imply a short
primitive affine lift.

## 5. Remaining strengthened selection problem

The generic sign sketch is the strongest selection available without using
the Roy relations: the example `x-M,x^d` shows that a universal replacement
of `rH` by `r+H` is impossible.  The required next lemma must therefore be a
structured content theorem.  It should prove that, for the two-flow
origin-filtered Roy matrix, the cofactors in (1) have a common divisor or an
exterior cancellation of logarithmic size

```text
N^(t_0+h)-O(N^h+N^t_0 polylog N).
```

Equivalently, one must show that the primitive, not merely real, adjacent
exterior ratio is subcritical.  This is now the precise obstacle left after
non-coordinate selection.

