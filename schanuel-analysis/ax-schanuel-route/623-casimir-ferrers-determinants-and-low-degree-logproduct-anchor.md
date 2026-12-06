# Casimir Ferrers determinants and low-degree log-product anchor

## 1. A strict spectral determinant lemma

Let

`lambda_i=i(i+1)` and `mu_j=j(j+1)`.

For a finite lower (Ferrers) set `D` in `N^2`, consider the evaluation matrix
whose rows are indexed by `(i,j) in D` and whose columns are the monomials
`X^p Y^q`, `(p,q) in D`, evaluated at `(lambda_i,mu_j)`.

Define the product Newton basis

`N_(p,q)(X,Y)=prod_{r<p}(X-lambda_r) prod_{s<q}(Y-mu_s)`.

After ordering `D` by the product partial order, the evaluation matrix in
this basis is lower triangular.  Its diagonal entry at `(i,j)` is

`prod_{r<i}(lambda_i-lambda_r) prod_{s<j}(mu_j-mu_s)`,

which is nonzero and positive in the natural order.  Hence every Ferrers
block has a nonzero determinant (and a strictly positive determinant after
the corresponding row/column orientation).

For the triangular set `D_d={(i,j):i+j<=d}`,

`prod_{r<p}(lambda_p-lambda_r)=(2p)!`,

so the determinant is explicitly

`prod_{p=1}^d ((2p)!)^(2(d-p+1))`.

The first cases are `4` for `d=1` and `9216` for `d=2`.

This proves the pure associated-graded Casimir terminal nondegeneracy for
every Ferrers collision block, not merely for a finite numerical scan.

## 2. Relation to the Hahn terminal matrix

The centered-Hahn jet matrix has the joint difference spectrum
`(lambda_i,mu_j)`.  If the amplitude-to-jet filtration admits a filtered lift
whose associated graded change of basis is unitriangular with nonzero
diagonal, the lemma transfers the spectral determinant to the pure Hahn-unit
part of each collision block.

The transfer is conditional: direct conjugation of the raw matrix by the
Hahn/Casimir operator does not preserve the radial filtration.  The actual
matrix also contains the column-dependent amplitude factor
`(1+t)^|e|(2+t)^r`; this gives a lower-triangular convolution whose possible
interaction with the spectral determinant remains the global terminal gap.

## 3. Exact low-degree anchor checks

The existing exact rational boundary calculation was rerun:

`degree=1, jets=5`: 35 rows, 36 columns, kernel dimension 9, lowest-weight
projection rank 7, and Groebner basis `[1]`.

The same calculation at

`degree=2, jets=14`: 252 rows, 225 columns, rank 208, kernel dimension 17,
lowest-weight projection rank 16, and Groebner basis `[1]`.

Thus the lowest-weight projection kernel is base-point-free in these two
nontrivial cases, uniformly for affine frequency anchors including `(2,3)`.
For degree one an explicit Bezout certificate is available in the projected
ideal.  These are exact characteristic-zero calculations, not modular or
floating-point evidence.

## 4. What remains for the logarithm-product test

The spectral lemma closes only the pure Casimir associated graded.  To turn
it into the boundary-Pade normality needed under the hypothetical relation
`log(2)log(3) in Qbar`, one must still prove that the amplitude convolution
preserves a nonzero terminal pivot (or construct a filtered mapping-cone
comparison with bounded shifts).  The all-degree version is equivalent to
strict total positivity of the reversed Hahn even-jet matrix together with
the amplitude Ferrers unitriangularity.

## Status

`THEOREM`: strict nondegeneracy of the Casimir Ferrers evaluation matrices;
exact low-degree base-point-free anchor checks for degrees one and two.

`REDUCTION`: the pure Hahn-unit terminal block reduces to this spectral
determinant under a filtered associated-graded lift.

`TARGET`: prove amplitude-convolution preservation for all degrees, which
would give the boundary-Pade normality and advance the `log(2)log(3)` test.
