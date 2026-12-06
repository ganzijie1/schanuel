# Naive amplification of the S-unit regulator has unit cofactor

## The fixed determinant line

In the bases (2,3) of the (S)-unit lattice and (v_2,v_3) of the
finite-place quotient, the regulator map is represented metrically by

\[
A=\begin{pmatrix}
x&0\\
0&y
\end{pmatrix},
\qquad x=\log2,\quad y=\log3.
\]

The underlying valuation map is the integral identity matrix.  Therefore
the primitive finite lattice has index one.  The entire determinant

\[
\det A=xy
\]

is archimedean metric data; there is no nontrivial finite cofactor at this
fixed rank.

## Symmetric powers

On the monomial basis of \(\operatorname{Sym}^N\), the eigenvalues are

\[
x^{N-k}y^k,qquad 0\leq k\leq N.
\]

Consequently

\[
\det(\operatorname{Sym}^N A)
=\prod_{k=0}^N x^{N-k}y^k
=(xy)^{N(N+1)/2}.
\]

The finite-place symmetric-power matrix is again integral with primitive
diagonal monomial basis.  Its cofactor is one.  Because the columns are
orthogonal in the diagonal metric, the Hadamard defect is zero.

## Tensor powers

Likewise,

\[
\det(A^{\otimes N})
=(\det A)^{N2^{N-1}}
=(xy)^{N2^{N-1}}.
\]

No new mixed minor appears.  This is the determinant-line version of the
pure-Tate rectangular branch determinant in Note 326.

## Consequence for the ERH transfer

The recent RH/ERH proofs do not win merely by taking many copies of one
period.  Their theta-lift chain supplies three extra structures absent
here:

1. a nontrivial integral map between different lattices at successive
   weights;
2. forced prime divisibility of its primitive determinant;
3. an archimedean norm identity whose leading term matches that finite
   divisibility exactly.

Pure symmetric or tensor amplification of the (S)-regulator supplies
none of them.  Assuming (xy\in\overline{\mathbb Q}) simply makes every
displayed determinant algebraic; it creates no small nonzero algebraic
integer and no slope contradiction.

**BARRIER.**  The canonical (S)-regulator encoding repairs branch
invariance but not amplification.  A viable ERH-style proof needs a
genuinely coupled mixed-Tate operator, not a Schur functor of the rank-two
logarithm matrix.

**REFINED TARGET.**  Search for a weight-changing map on the mixed-Tate
category over (\mathbb Z[1/6]), plausibly built from polylogarithm or
Eisenstein-symbol classes, whose determinant has both Kummer/Frobenius
divisibility and an exact regulator norm formula.  It must be non-diagonal
already on the associated graded; otherwise the calculation above applies.

The determinant identities are checked by
`check-s-regulator-amplification.py`.
