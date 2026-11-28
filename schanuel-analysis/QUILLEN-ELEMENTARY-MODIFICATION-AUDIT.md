# Quillen elementary-modification audit for DLA

## 1. Matching asymptotic scale from analytic torsion

Bismut--Vasserot study the Ray--Singer analytic torsion of increasing powers
`L^p` of a positive Hermitian line bundle on a compact complex manifold.  In
complex dimension one, the leading torsion scale is `O(p log p)`.  With
`p` identified with the curve section degree `A`, this is

```text
O_G(A log A),
```

which is strictly below the Roy exponent `u`.

Primary reference: J.-M. Bismut and E. Vasserot, *The asymptotics of the
Ray-Singer analytic torsion associated with high powers of a positive line
bundle*, Communications in Mathematical Physics 125 (1989), 355--367,
DOI `10.1007/BF01217912`.

Gillet--Soulé arithmetic Riemann--Roch computes the arithmetic degree of a
determinant of cohomology equipped with its Quillen metric from arithmetic
intersection classes and bad-fiber terms.  This is the correct formalism for
combining the archimedean Gram factor and finite primitive contents.

## 2. Algebraic elementary modification

Let `Phi:S->T` be the curve Macaulay map, let `ell:T->Z` be the constant-
coordinate functional, and put

```text
K=ker Phi,
Lambda=Phi^(-1)(Z e_0).
```

The certificate line is

```text
Q=Lambda/K.                                    (1)
```

In the Grothendieck group, the two kernel complexes differ by exactly the
rank-one class `[Q]`.  Thus every bulk term proportional to the common source,
target, or syzygy rank should cancel in their determinant-line ratio.  This
is the K-theoretic reason an `O(A log A)` boundary term is plausible even
though the individual determinants have rank `O_G(A)` or larger.

## 3. The missing metrized quasi-isomorphism

The algebraic cancellation in (1) is already encoded by the exact
certificate-quotient lattice.  It is not enough for `(DLA)`.  The metrics on
`K` and `Lambda` are induced from the coefficient Euclidean metric through a
`P`-dependent Macaulay map.  To invoke analytic torsion one must construct a
metrized derived identification of their determinant quotient with a fixed
rank-one or skyscraper complex on a regular projective model of `G`.

The comparison produces a Bott--Chern or anomaly term.  Its archimedean value
is precisely the Schur-complement angle

```text
distance(c(P),row B(P)),
```

while its finite part is the adjacent determinantal divisor.  Bounding this
secondary term is therefore not automatic from arithmetic Riemann--Roch; in
an arbitrary presentation it is equivalent to `(DLA)`.

## 4. A valid theorem interface

The analytic-torsion route closes the proof only after establishing an
elementary-modification comparison with anomaly

```text
||Bott--Chern anomaly||
 <= O_G(h_entry+A log A).                      (EM)
```

Then:

1. arithmetic Riemann--Roch cancels the common bulk intersection terms;
2. Bismut--Vasserot bounds the remaining rank-one high-power torsion by
   `O_G(A log A)`;
3. fixed bad fibers contribute only `O_G(log A)` plus the structural entry
   height;
4. `(EM)` gives `(DLA)`, hence the subcritical certificate upper bound.

The next proof task is not to reprove general analytic torsion.  It is to
construct the metrized elementary modification and prove `(EM)` using the
Krylov/orbit structure.  Without `(EM)`, Bismut--Vasserot and arithmetic
Riemann--Roch do not by themselves prove the desired inequality.

The exact Smith calculations in `FULL-INVERSE-FACTORIAL-TORSION-BARRIER.md`
also show why this comparison must remain rank one.  Full Hermite inversion
retains bulk factorial torsion of apparent size `Theta(A^2 log A)`, whereas
the adjacent determinant-line quotient can plausibly retain only one
boundary factorial of size `O(A log A)`.
