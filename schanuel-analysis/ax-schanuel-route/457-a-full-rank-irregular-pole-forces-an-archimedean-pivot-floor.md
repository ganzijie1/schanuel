# A full-rank irregular pole forces an archimedean pivot floor

## Status

`THEOREM` for the local permutation-pole model and for the complex
Pluecker floor.  `BARRIER` for replacing quadratic branch deletion by an
ordinary integral identity reserve.

## 1. Central spike has full residue rank

Near a simple p-adic zeta zero sampled at a central antidiagonal, the
principal negative-valuation part of the normalized Hankel block has the
form

\[
 \pi^{-d}P+O(1),
\]

where \(P\) is the reverse permutation matrix.  More generally, an
antidiagonal \(s\) gives a partial permutation of rank \(\ell_s\).

Adjoin an integral auxiliary block \(U\) with \(r\) columns.  In the
central model, every original column has one independent
\(\pi^{-d}\)-leading coordinate.  A maximal minor avoiding all negative
leading coordinates must be supported entirely on auxiliary directions.
Consequently it requires

\[
 r\ge n
\]

and an auxiliary \(n\times n\) unit minor.  With only \(r<n\), every
maximal minor contains at least \(n-r\) original columns; generically its
leading valuation is at most \(-(n-r)d\).  Integral column operations do
not change this associated-graded rank count.

Thus all irregular branches together have residue rank at most \(n\), so
a rank completion can improve the \(B_pn\) deletion bound of Note 456 to
linear width in principle, but a central spike already shows that linear
width \(r=n\) is the minimum for an ordinary integral completion.

## 2. Complex Pluecker floor

For complex matrices \(A\) and \(U\),

\[
 \|\wedge^n[A\mid U]\|_2^2
 =\det(AA^*+UU^*)
 =\sum_{|J|=n}|\Delta_J|^2.
\]

If \(U_0\) is an \(n\times n\) auxiliary minor, then its coordinate is
one term in this sum, and hence

\[
 \|\wedge^n[A\mid U]\|_2\ge|\det U_0|.
\]

Therefore an identity or bounded-height unit pivot places a fixed floor
under the entire complex Pluecker norm and destroys the checkerboard
bound of size \(\exp(-c n^2\log n)\).

If \(\det U_0\) is algebraic and is made that small at the selected
embedding, the product formula forces comparable height, other-embedding,
or finite-place cost.  Calling the minor p-adically primitive does not
remove this global charge.

## 3. Consequence

`BARRIER.` Ordinary integral rank completion offers only the following
dichotomy:

1. fewer than \(n\) auxiliary directions leave an unbounded part of a
   central irregular pole; or
2. \(n\) primitive directions remove the pole but insert an auxiliary
   full-rank Pluecker coordinate whose complex norm must itself satisfy
   the complete adelic smallness ledger.

Hence a useful linear-width compression cannot be a free identity block.
Its auxiliary pivot must be analytically as contracting as the spectral
tail while remaining integrally primitive, and it must share the circuit
collision rather than split as an external determinant.  This is the
same nonseparable arithmetic-extension requirement reached independently
in Notes 442, 447, and 451.

