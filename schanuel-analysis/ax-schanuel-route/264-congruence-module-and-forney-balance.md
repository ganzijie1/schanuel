# The congruence module and the exact Forney-balance target

## 1. Vector-polynomial form of the jet conditions

Choose radial/tangent coordinates `(z,w)` so that the jet derivation is
`partial_z`.  Write the transformed grid points as

```text
(lambda_nu,mu_nu),                 nu in S^2.              (1.1)
```

For a vector polynomial

```text
p(z)=(p_0(z),...,p_(n-1)(z)),
h_p(z,w)=sum_(k=0)^(n-1) p_k(z)w^k,                       (1.2)
```

the directional jet conditions are exactly

```text
(z-lambda_nu)^(U+1) divides h_p(z,mu_nu)
for every nu.                                             (1.3)
```

Let `L_U` be the submodule of `K[z]^n` defined by (1.3).  It is the kernel
of the simultaneous Hermite evaluation map

```text
Phi_U:K[z]^n -> direct_sum_nu K[z]/(z-lambda_nu)^(U+1),
p |-> (h_p(z,mu_nu))_nu.                                  (1.4)
```

If several points have the same `lambda`, there are at most `n` of them:
a nonzero affine line meets the `n x n` Cartesian grid in at most `n`
points.  Their `mu` values are distinct, and the corresponding vectors

```text
(1,mu,...,mu^(n-1))                                       (1.5)
```

are independent.  Chinese remaindering between distinct `lambda` values
therefore shows that `Phi_U` is surjective.

## 2. Determinant degree

It follows that

```text
dim_K K[z]^n/L_U=(U+1)n^2.                                (2.1)
```

The module `L_U` is free of rank `n`.  If `B_U(z)` is any square basis
matrix, then Smith theory gives

```text
deg det B_U=(U+1)n^2.                                     (2.2)
```

For a column-reduced minimal basis let

```text
delta_1<=...<=delta_n                                     (2.3)
```

be its Forney column degrees.  Then

```text
sum_i delta_i=(U+1)n^2.                                  (2.4)
```

Thus their average is exactly

```text
N=(U+1)n.                                                  (2.5)
```

## 3. Exact equivalence with presaturation

A nonzero rectangle relation with `deg_z<T`, `deg_w<n` is precisely a
nonzero vector `p in L_U` whose component degrees are `<T`.  The predictable
degree property of a reduced minimal basis therefore gives:

### PROPOSITION 3.1

The directional Hermite matrix has full row rank for every `T<N` if and
only if

```text
delta_1>=N-1.                                              (3.1)
```

Together with (2.4), this says that the complete list of indices is
confined to a terminal-width window around `N`.  Terminal exceptional
frames correspond to `delta_1=N-1`; generic frames may have all indices
equal to `N`.

For the collision argument one can use a weaker quantitative form:

```text
delta_1>=c(U+1)n                                           (3.2)
```

for an absolute `c>0`.  Since the intended parameters have
`T=o(Un)`, even (3.2) is sufficient.  This is materially easier than the
sharp terminal statement (3.1) and should be proved first.

## 4. Uniform Jordan thickening

Let `A_0` be multiplication by the radial coordinate on the reduced grid
algebra and let `C` have rows `1,w,...,w^(n-1)`.  Then the confluent pair is

```text
A_U=A_0 tensor 1+1 tensor N_(U+1),
C_U=C tensor e_0^*.                                       (4.1)
```

The module `L_U` is the relation module of this uniformly Jordan-thickened
observable pair.  Hence the remaining algebraic theorem can be stated as:

### TARGET 4.1 -- FORNEY BALANCE UNDER CARTESIAN THICKENING

For a Cartesian grid under any invertible linear projection, uniform
Jordan thickening preserves a positive lower fraction of the average
Forney index, and in characteristic zero satisfies the sharp bound (3.1).

General observability theory identifies these indices but does not supply
this Cartesian balance automatically.  The needed extra input is the
coefficient-gap theorem of note 258 together with the grid-layer exact
sequence of note 262.

## 5. New exhaustive check

For `n=3,U=2`, all invertible `2 x 2` frames were enumerated over both
`F_5` and `F_7`.  There are respectively 480 and 2016 frames.  In every
case the ranks for

```text
T=1,...,8=N-1
```

were exactly `3T`.  This strengthens the earlier `U=1` evidence and shows
that no higher-confluence defect appears before the terminal layer in these
finite models.  It is evidence only, not a characteristic-zero proof.

## 6. Arithmetic consequence

A reduced basis `B_U` packages all maximal minors into one determinant
line.  Therefore the denominator analysis of note 263 should be performed
on `det B_U`, whose degree is fixed by (2.2), rather than coefficientwise on
the full moment matrix.  This is the precise mechanism by which repeated
Hermite denominators may be charged once per layer instead of once per
matrix entry.
