# Uniform-rank kernel-bundle lemma on the relation curve

## 1. Uniform Macaulay surjectivity

Let `X` be the fixed smooth projective normalization of the hypothetical
relation curve, let `L` be a fixed ample line bundle, and suppose that for
every nonzero coefficient vector `P` the Roy packet

```text
q_1(P),...,q_s(P) in H^0(X,L^D)                         (1)
```

has no common projective zero. The sections depend linearly on `P`.

For a fixed `P`, choose a nonzero section `q` in their span. Its zero divisor
is finite. Basepoint-freeness implies that a generic second linear
combination `q'` is nonzero at every zero of `q`; hence `q,q'` have no common
zero. Their Koszul sequence is

```text
0 -> L^(-D) -> O_X^2 -> L^D -> 0.                      (2)
```

After tensoring by `L^E` and taking global sections, the multiplication map

```text
H^0(X,L^E)^s -> H^0(X,L^(E+D))                         (3)
```

is surjective whenever

```text
H^1(X,L^(E-D))=0.                                      (4)
```

By Serre duality, it is enough that

```text
(E-D) deg L > 2g(X)-2.                                 (5)
```

Thus one fixed cutoff `E=D+O_X(1)` works simultaneously for every `P`. The
two selected combinations may depend on `P`; this causes no problem because
their multiplication map factors through the full packet map (3).

## 2. Constant ranks and the kernel bundle

Choose a fixed basis of the target in (3), with one distinguished constant
coordinate, and write its matrix as

```text
M(P)=[B(P);c(P)].
```

If the target rank is `R`, surjectivity gives

```text
rank M(P)=R,       rank B(P)=R-1                       (6)
```

for every projective coefficient point. Hence the kernels of `M` and `B`
are vector bundles on coefficient projective space. There are no rank-jump
fibres and no vertical kernel torsion of the kind exhibited by a general
homogeneous matrix.

This conclusion is conditional only on projective basepoint-freeness of (1),
including the points at infinity of the chosen compactification. Affine
basepoint-freeness alone is insufficient.

## 3. Global cofactor syzygy cover

For every set `J` of `R` source columns, let `x_J(P)` be the signed
`(R-1)`-minor vector of `B_J(P)`, extended by zero outside `J`. Since `B` has
exactly `R-1` rows,

```text
B(P)x_J(P)=0                                           (7)
```

as a polynomial identity, and

```text
E_J(P)=c(P)x_J(P)=det M_J(P).                          (8)
```

The vectors have coefficient degree `R-1`; the constants have degree `R`.
By (6), the maximal minors `E_J` have no common projective zero. Therefore
the cofactor family is a genuine global projective syzygy cover and satisfies
the exact degree-one cancellation required by the projective syzygy-ratio
lemma.

This proves existence of the cover in every degree. The earlier low-degree
syzygies are compressed representatives, not prerequisites for existence.

## 4. Remaining quantitative invariant

Cauchy--Binet gives the exact identities

```text
sum_J |E_J(P)|^2 = det(M(P)M(P)^T),
sum_J ||x_J(P)||^2 = (n-R+1) det(B(P)B(P)^T),           (9)
```

where `n` is the number of source columns. Consequently some `J` satisfies

```text
||x_J(P)||/|E_J(P)|
 <= sqrt(n-R+1)/distance(c(P),row B(P)).                (10)
```

The existence and flatness questions are closed by (5)--(8). The remaining
theorem is purely quantitative: bound the arithmetic and archimedean height
of the adjacent Plucker morphisms, or equivalently their determinant-line
anomaly, by

```text
O_G(h_entry+A polylog N)                               (11)
```

rather than the generic rank-times-height estimate.

## 5. Applicability audit

The hypothesis is not currently established for the fixed maximal-degree
compactification and in its naive form is false: a polynomial of actual
degree below `A` acquires a common boundary zero when homogenized to degree
`A`. Exact model matrices consequently change rank with `deg_Z P`. The rank
jumps are highly structured and preserve `rank M-rank B=1`; they are recorded
in `DEGREE-FILTRATION-RANK-STRATA.md`.

Thus Sections 1--4 give a valid theorem on any fixed basepoint-free degree
stratum, but they do not by themselves globalize over all coefficient
vectors of degree at most `A`. The missing globalization is a filtered
mapping-cone comparison between successive actual-degree strata.
