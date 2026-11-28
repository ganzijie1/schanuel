# Why homogeneous Siegel bases do not shorten a certificate coset

## 1. Bombieri--Vaaler controls the kernel

For a full-row-rank integer matrix `A` of size `m` by `n`, Bombieri--Vaaler
gives `n-m` independent integer vectors in `ker A` whose product of sup norms
is bounded by

```text
sqrt(det(A A^t))/Delta_m(A).                       (1)
```

The right side is exactly the primitive Plucker norm of the row lattice.
This is the correct sharp homogeneous theorem.  It does not bound a solution
of `Ax=b` in a prescribed nonzero coset.

Primary reference: E. Bombieri and J. Vaaler, *On Siegel's lemma*, Invent.
Math. 73 (1983), 11--32, DOI 10.1007/BF01393823.

## 2. An exact counterexample

Let `F_n` be the Fibonacci numbers and consider

```text
A_n=[F_n, F_(n-1), 0,...,0] in Z^(1 by N).         (2)
```

The homogeneous kernel contains the `N-2` unit vectors
`e_3,...,e_N`.  Thus an arbitrarily large collection of successive minima is
equal to one.

On the other hand, Cassini's identity gives

```text
F_n F_(n-2)-F_(n-1)^2=(-1)^(n-1).                 (3)
```

Every integral solution of `A_n x=1` differs from the Bezout solution in
`(3)` by an integer multiple of `(F_(n-1),-F_n,0,...,0)`.  Its minimum sup
norm is of order `F_(n-2)`.  Hence the shortest nonzero affine-coset
representative grows linearly with the matrix coefficients even while
`N-2` independent kernel vectors have norm one.

The one remaining large kernel direction is exactly what controls the affine
covering radius.  Product or average bounds for the other minima cannot
remove it.

## 3. Translation to the curve certificate

For the curve Macaulay map, the homogeneous kernel is the syzygy lattice
`S_E`.  A nonzero constant certificate is a prescribed affine coset in
`Lambda_E/S_E`.  Its minimum is governed by

```text
covol(Q_E)=||pl_prim(B)||/||pl_prim([B;c])||,      (4)
```

not by the number of short vectors in `S_E`.

The multivector Waldschmidt construction supplies many short homogeneous
directions, but its exceptional complement may contain the analogue of the
large Fibonacci kernel direction.  Since its exceptional codimension
`N^(2u-1)` exceeds the curve rank `N^t0`, pure dimension counting cannot rule
this out.

Known inhomogeneous or additional-condition versions of Siegel's lemma do not
change `(4)`: their bounds include the height of the affine space, an
augmented determinant, or the same missing maximal minor.  Applying them here
repackages the primitive-Plucker problem rather than solving it.

## 4. Required structured escape

The remaining statement must exclude Fibonacci-type concentration using the
specific discrete-flow matrix.  A sufficient form would be a block
incoherence estimate:

```text
the bad dual/certificate direction has quantitatively nontrivial mass
on many disjoint W-spectral blocks,                              (5)
```

combined with the blockwise short spaces from
`MULTIVECTOR-WALDSCHMIDT-BLOCKS.md`.  Generic HN, homogeneous Siegel, or
covering-radius inequalities cannot prove `(5)`; it must use the translated
exponential structure and the hypothetical curve `G`.
