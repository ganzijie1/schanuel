# Restricted invertibility and the numerical-rank barrier

## 1. Candidate tool

The Bourgain--Tzafriri and Spielman--Srivastava restricted-invertibility
theorems select a well-conditioned column submatrix whose size is controlled
by the stable rank.  This is precisely the sort of non-coordinate minor
selection left open after the confluent Chebyshev determinant audit.

The relevant operator has columns

```text
f_(i,j)(z)=z^i exp(jz),
0<=i<=A, 0<=j<=B,
```

and rows given by derivatives through order `K` at Roy grid points in
`0<=z<=X`, with

```text
A=N^(t0+o(1)),
B=N^(t1+o(1)),
K=N^(s0+o(1)),
X=N^(s1+o(1)).
```

## 2. Low-degree approximation at Roy precision

Normalize each column by a bound for all its selected derivative values.
These normalization factors have logarithms

```text
O(N^g polylog N),
g=max(t0,s0,s1+t1)<u,                          (1)
```

and are therefore subcritical relative to the Roy smallness `exp(-N^u)`.

Fix any

```text
0<epsilon<u-1
```

and truncate every exponential series at

```text
T=N^(u+epsilon).
```

Since

```text
jz<=BX=N^(s1+t1+o(1))=o(T),
k<=K=N^(s0+o(1))=o(T),
```

the explicit Taylor remainder, after any of the selected derivatives, is
smaller than

```text
exp(-N^(u+epsilon-o(1))).                       (2)
```

The truncated columns are ordinary polynomials of degree at most `A+T`.
Consequently the normalized collocation matrix differs, by an error far
below `exp(-N^u)` in Frobenius and operator norm, from a matrix of rank at
most

```text
R_num=A+T+1=N^(u+epsilon+o(1)).                 (3)
```

Polynomially many rows and columns do not affect `(2)`.

## 3. Comparison with the exceptional codimension

For the near-full Waldschmidt short lattice with coefficient height
`exp(N)`, the exceptional codimension is

```text
C_exception=N^(2u-1+o(1)).                     (4)
```

Because `u>1`, choose for example

```text
epsilon=(u-1)/2.
```

Then

```text
u+epsilon=(3u-1)/2 < 2u-1.                     (5)
```

Thus the number of singular directions that remain quantitatively visible
at Roy precision is asymptotically smaller than the exceptional codimension.
Restricted invertibility can select a well-conditioned family only from
this visible numerical rank; it cannot by itself force that family to meet
the near-full short space in a prescribed nonzero affine direction.

The conclusion is unchanged if a Schatten-4 stable rank or the sharper
Naor--Youssef tail-singular-value form is used: `(2)` places every singular
value past index `R_num` below the scale at which the small-value
contradiction operates.

## 4. Meaning of the obstruction

The algebraic rank of the exponential collocation matrix is `L`, but its
effective rank on the short interval and derivative range is only
`N^(u+o(1))` at the required accuracy.  The gap is another formulation of
the same confluent/sub-Rayleigh phenomenon seen in the HCIZ determinant.

Therefore restricted invertibility does not supply the missing
primitive-Plucker minor unless additional arithmetic structure proves that
the Waldschmidt exceptional space avoids the numerically visible singular
subspace.  Such avoidance is not a consequence of stable rank.

## 5. Sources

- J. Bourgain and L. Tzafriri, *Invertibility of large submatrices with
  applications to the geometry of Banach spaces and harmonic analysis*,
  Israel J. Math. 57 (1987), 137--224.
- D. A. Spielman and N. Srivastava, *An elementary proof of the restricted
  invertibility theorem*, Israel J. Math. 190 (2012), 83--91.
- A. Naor and P. Youssef, *Restricted invertibility revisited*, in
  *A Journey Through Discrete Mathematics*, Springer, 2017, 657--691.

