# The minimal locus is a defect-one rotund circuit

## 1. Setup

Let

\[
 a=(a_1,\ldots,a_n)
\]

be a \(\mathbb Q\)-linearly independent Schanuel counterexample of minimal
arity, put \(p=(a,e^a)\), and let

\[
 W=\operatorname{Zcl}_{\overline{\mathbb Q}}(p)
 \subset G_n=\mathbb G_a^n\times\mathbb G_m^n.
\]

By the defect-one theorem in Note 1,

\[
 \dim W=n-1.                                                \tag{1.1}
\]

For an integer matrix \(M\in\operatorname{Mat}_{r\times n}(\mathbb Z)\),
write

\[
 [M](x,y)=(Mx,y^M):G_n\longrightarrow G_r.                \tag{1.2}
\]

## 2. Proper-rank rotundity

### THEOREM 2.1

If \(M\) has rank \(r<n\), then

\[
 \dim\overline{[M](W)}\ge r.                              \tag{2.1}
\]

If \(r=n-1\), equality holds and

\[
 [M]|_W:W\longrightarrow\overline{[M](W)}                \tag{2.2}
\]

is generically finite.

### Proof

The rows of \(M\) are rationally independent.  Since the coordinates of
\(a\) are rationally independent, the \(r\) coordinates of \(Ma\) are also
rationally independent.  Minimality of \(n\) gives Schanuel's inequality in
arity \(r\), hence

\[
 \operatorname{trdeg}_{\mathbb Q}
 \mathbb Q(Ma,e^{Ma})\ge r.                               \tag{2.3}
\]

The left side is the dimension of the Zariski closure of \([M](p)\), which
is exactly \(\overline{[M](W)}\) because \(p\) is the generic point of \(W\).
This proves (2.1).

When \(r=n-1\), the image dimension is at most \(\dim W=n-1\), so equality
holds.  The generic fibre dimension is therefore zero, which is equivalent to
generic finiteness. \(\square\)

### COROLLARY 2.2 (coordinate circuit)

Deleting any one additive--multiplicative coordinate pair gives a generically
finite projection

\[
 W\longrightarrow W_{\widehat i}\subset G_{n-1}.          \tag{2.4}
\]

Equivalently,

\[
 \overline{\mathbb Q}(W)
 /\overline{\mathbb Q}(W_{\widehat i})                    \tag{2.5}
\]

is a finite extension for every \(i\).  Thus the \(n\) coordinate pairs form
a block-algebraic-matroid circuit: the full rank is \(n-1\), while every
\((n-1)\)-block deletion still has rank \(n-1\).

## 3. The canonical finite branch packets

For every rank-\((n-1)\) matrix \(M\), Theorem 2.1 supplies a finite extension

\[
 K_M=\overline{\mathbb Q}([M](W))
 \subset L=\overline{\mathbb Q}(W).                       \tag{3.1}
\]

Consequently every \(f\in L\) has a canonical trace and norm

\[
 \operatorname{Tr}_{L/K_M}(f),\qquad
 \operatorname{N}_{L/K_M}(f).                             \tag{3.2}
\]

Their degrees are fixed by \(W\) and do not grow with an interpolation order.
This is the first intrinsic finite branch packet attached to an arbitrary
minimal counterexample; it does not require truncating infinitely many inverse
branches of a general exponential-polynomial map.

For a regular function represented by a polynomial of degree \(d\), the norm
has degree and coefficient height \(O_W(d)\), after clearing the fixed branch
and boundary divisors.  This is the standard determinant-of-multiplication
construction in the finite \(K_M\)-algebra \(L\).

## 4. Why the norm does not yet close specialization

The base point

\[
 [M](p)=(Ma,e^{Ma})                                      \tag{4.1}
\]

is still a generic transcendental point of
\(\overline{[M](W)}\).  Evaluating (3.2) there produces an element of the
transcendental field \(K_M\), not an algebraic number.  Moreover, the other
algebraic sheets of (2.2) need not lie on the exponential graph.  Therefore:

\[
 \text{smallness on the selected exponential sheet}
 \not\Rightarrow
 \text{smallness of its algebraic norm}.                  \tag{4.2}
\]

This is the same selected-sheet obstruction found for Galois norms in Notes
298 and 312, now expressed intrinsically on the minimal locus.  The circuit
theorem solves the *finite branching* part of `AMF-T` from Note 2, but not its
algebraic-specialization part.

## 5. Sharpened exceptional-intersection target

The remaining bridge can now be stated without arbitrary inverse branches.

### TARGET 5.1 (circuit norm specialization)

For one rank-\((n-1)\) quotient \([M]\), construct a sequence of rational or
algebraic curves

\[
 \iota_N:S_N\longrightarrow\overline{[M](W)}              \tag{5.1}
\]

and algebraic points \(s_N\in S_N(\overline{\mathbb Q})\) such that:

1. one lift of \(\iota_N(s_N)\) to \(W\) approximates the selected exponential
   sheet with the full collision order;
2. the remaining finitely many lifts have only \(O_W(N)\) total growth;
3. the norm of the residual interpolation determinant is nonzero at \(s_N\);
4. the height of the norm is smaller than the selected-sheet analytic saving.

The fixed degree of (2.2) means that clause 2 has no branch-count growth.  The
unproved content is clause 1: producing algebraic base points that retain the
selected exponential smallness.  This is a strictly sharper arithmetic
specialization problem than the former unrestricted monodromy truncation.

## 6. Relation to Ax--Schanuel

Theorem 2.1 is the algebraic geometry forced by the minimal-arity induction
around Ax--Schanuel.  It shows that a minimal isolated atypical intersection is
not an arbitrary low-dimensional variety: it is properly rotund under every
lower-rank exponential-group quotient and has a finite circuit presentation in
every codimension-one direction.

Positive-dimensional Ax--Schanuel still cannot supply clause 1 of Target 5.1.
A deformation through the finite cover has the expected functional dimension;
the negative predimension remains concentrated at the selected numerical
fibre.  Thus the exact unresolved input is now arithmetic specialization on a
fixed finite circuit cover, rather than additional generic exceptional-
intersection geometry.

Note 430 sharpens the local geometry further: the closed logarithmic forms
\(dy_i/y_i-dx_i\) have full rank \(n-1\) on a minimal circuit.  Otherwise
their common kernel integrates to a positive-dimensional leaf inside the
exponential graph.  Hence the selected intersection is simple and has a
canonical rank-one logarithmic cofactor line over
\(\overline{\mathbb Q}(W)\); the remaining obstruction is its quantitative
arithmetic specialization, not local multiplicity.
