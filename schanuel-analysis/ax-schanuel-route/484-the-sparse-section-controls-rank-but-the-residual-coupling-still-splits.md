# The sparse section controls rank but the residual coupling still splits

## Status

`REDUCTION` of uniform target nonvanishing to a Tate-cusp identity.
`BARRIER` showing that the natural Poincare/Kronecker coupling is invisible
on the ordinary determinant line.  No finite arithmetic surplus is claimed.

## 1. The sparse determinant is a modular section

On the labelled torsion cover, the step-six determinant

\[
 D_{Q,n,K}(\lambda)
 =\det(E_{K+6i,v_j}(\lambda))_{0\leq i,j<n}                         \tag{1.1}
\]

is an algebraic modular section.  Torsion monodromy permutes its columns, so
it carries only the determinant sign character of the primitive component
lattice.  Its square or norm descends to the Legendre/cofactor base.  The
Hodge weight is

\[
 W=\sum_{i=0}^{n-1}(K+6i)=nK+3n(n-1),                              \tag{1.2}
\]

and hence its horizontal zero degree is `O(n^2)`, not the degree of a full
level cover.  This is compatible with the Ax-neutral reservoir ledger.

After passing to the even quotient, (1.1) is a generalized alternant for
degrees

\[
 K/2,K/2+3,\ldots,K/2+3(n-1).                                     \tag{1.3}
\]

It factors conceptually as a consecutive Pluecker/Vandermonde coordinate
times the elliptic Schur section isolated in Notes 481--483.  The latter is
a genuine possible horizontal zero factor, not a single Frobenius theta
factor.

## 2. A uniform nonidentity target

At a Tate cusp, the top quotient-coordinate term of (1.1) is the generalized
alternant

\[
 \prod_j x_j^{K/2}\prod_{i<j}(x_j^3-x_i^3),                        \tag{2.1}
\]

before the exact-order and lower-`q` corrections.  For prime `Q>3`, cubing
is invertible on the primitive torsion labels, so (2.1) suggests a unique
lowest-valuation proof that the modular section is not identically zero.
However, this must be carried out on the even quotient with the primitive
sheet idempotents.  The bare full-elliptic alternant is invalid by the
rank-one obstruction of Note 482, and collisions at levels divisible by two
or three require later `q`-layers.

### TARGET 2.1 (primitive Tate-leading-term lemma)

For an unbounded sequence of primes `Q>3`, prove that the exact-order,
two-sheet projection of (1.1) has a unique lowest Tate-cusp term, or otherwise
prove directly that its division-algebra determinant `C_(Q,K)` from Note 483
is nonzero.

Once Target 2.1 is known, the norm of (1.1) is a nonzero algebraic section
over the algebraic Legendre line.  Its zeros are algebraic.  The generic
selected cofactor coordinate is transcendental by the earlier circuit
argument, so it avoids all these zeros.  Thus a universal nonidentity theorem
would upgrade automatically to nonvanishing at the selected cofactor point.

## 3. Rank certificate is not finite surplus

The prime-form Vandermonde, torsion discriminant, and confluent comparison
are source/target Pluecker factors.  Saturating the evaluation lattices
cancels them.  The elliptic Schur section can certify that a sparse minor is
nonzero, but its finite and archimedean norms remain balanced by its Hodge
degree.  The failures modulo `103` and `109` for the unnormalized derivative
matrix in Note 483 cannot by themselves distinguish factorial scaling from
the intrinsic Kummer filtration.  Note 486 performs the correct first
Bockstein comparison and finds precisely the predicted Kummer volume, with
zero residual loss, at both primes.

At primes away from `6Q` and the curve discriminant, divided-power sigma
expansions have primitive leading term.  Any systematic finite gain must
therefore survive primitive saturation as a relative sparse-versus-
consecutive Fitting length.  No such positive aggregate bound has been
proved.

## 4. The natural residual coupling splits on determinants

Pulling the Poincare line back along a torsion point `t_j` and the cofactor
section gives a line `L_j` with local Kronecker frame `s_j`.  The most natural
mixed residual coordinate is

\[
 h_j=\log(y/s_j(\lambda))-x
    =h-\log s_j(\lambda),\qquad h=\log y-x.                         \tag{4.1}
\]

This is a genuine non-split torsor coordinate, but it does not give a new
ordinary determinant invariant:

1. changing the frame translates `h_j` by the logarithm of an algebraic
   transition function, so `h_j` is not a global scalar;
2. the induced jet gauge is upper triangular, and its determinant contributes
   only powers of the already-counted Kronecker/Schur/source line;
3. the selected collision `h=0` becomes
   `h_j=-log s_j(lambda)`; imposing `s_j=1` there requires a selected analytic,
   nonalgebraic trivialization.

Likewise, mixing the connection with `A(lambda)dh` is locally removed by the
gauge `exp(hA)`: nilpotent `A` has determinant one, while nonzero trace leaves
only a flat phase.  Complete Hasse jets retain the same block-triangular unit
determinant.

Therefore the Poincare torsor supplies an actual extension, but Note 461's
barrier applies: an ordinary determinant line forgets the extension class.
A surviving coupling would have to occur in a generically acyclic torsion
cone or higher differential with a nonunit algebraic scalar.  No algebraic
scalar can vanish exactly on `y=e^x`, whose graph is Zariski dense, while the
analytic logarithmic residual has no global adelic lattice.

## 5. Combined verdict

Multilevel theta components plus the sparse interpolation determinant now
give a plausible, Ax-neutral full-rank reservoir and exact finite-level
certificates.  Their unresolved tasks are independent:

1. prove uniform sparse rank by Target 2.1;
2. bound the saturated exceptional-prime Smith content; and
3. replace the determinant-split Poincare coupling by a genuine higher
   residual-sensitive arithmetic differential.

The first two can strengthen the interpolation block.  Neither by itself
closes the selected logarithmic relation required for Schanuel.
