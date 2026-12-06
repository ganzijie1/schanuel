# A finite period grid would prove the isolated-point bridge

## Setup

Let

\[
p=(c,e^c)\in\mathbb G_a^n\times\mathbb G_m^n,
\qquad T=2\pi i,
\]

and let

\[
W=\operatorname{Zcl}_{\overline{\mathbb Q}}\{p\}.
\]

Choose generators

\[
f_1,\ldots,f_s
\in\overline{\mathbb Q}[X_1,\ldots,X_n,
Y_1^{\pm1},\ldots,Y_n^{\pm1}]
\]

of the ideal of \(W\).  After multiplying by Laurent monomials, assume
they are ordinary polynomials in \(Y\).  Let \(B\) bound the degree of
every \(f_j\) in each individual additive variable \(X_i\).

## Finite-grid theorem

**THEOREM.**  Suppose

\[
(c+Tk,e^c)\in W
\]

for every

\[
k=(k_1,\ldots,k_n)\in\{0,1,\ldots,B\}^n.
\]

Then

\[
\mathbb A^n\times\{e^c\}\subset W(\mathbb C),
\]

and consequently \(\dim W\geq n\).

### Proof

Fix a generator \(f_j\) and specialize its multiplicative variables at
\(e^c\):

\[
h_j(X)=f_j(X,e^c)\in\mathbb C[X_1,\ldots,X_n].
\]

The degree of \(h_j\) in every \(X_i\) is at most \(B\).  By hypothesis it
vanishes on the tensor grid

\[
\prod_{i=1}^n
\{c_i,c_i+T,\ldots,c_i+BT\}.
\]

All nodes in each coordinate are distinct because \(T\ne0\).  Repeated
one-variable interpolation, one coordinate at a time, gives
\(h_j\equiv0\).  This holds for every ideal generator, so every point
\((X,e^c)\) belongs to \(W\).  The displayed affine fibre has dimension
\(n\), proving the dimension claim.  QED.

## Consequence for Schanuel

A minimal Schanuel counterexample has

\[
\dim W=n-1<n
\]

by the defect-one theorem in Note 1.  It therefore cannot satisfy the
finite-grid hypothesis.

This gives the following sufficient arithmetic bridge.

**FINITE ORBIT-PROPAGATION TARGET.**  For the Zariski locus of every
parameter-free isolated exponential-algebraic point, algebraic relations
at the principal comparison branch propagate to the finite period grid
whose side length is one more than the additive generator degree.

If this target holds, Schanuel's conjecture follows immediately.  No
infinite orbit, limiting argument, or uniform bound on \(B\) is required.

## Relation to the logarithm target

For

\[
c=(\log2,\log3),
\qquad e^c=(2,3),
\]

the hypothetical equation \(X_1X_2-q=0\) is separately linear.  The
general theorem asks for its values on the \(2\times2\) grid.  In this
special case even one adjacent point suffices:

\[
(\log2+T)\log3=q=\log2\log3
\]

implies \(T\log3=0\).  Thus Note 344 is the degree-one sharp form of the
finite-grid criterion.

## The Tate-coordinate formulation

Translation by a numerical \(T\) is not defined over
\(\overline{\mathbb Q}\).  Introduce a Tate coordinate \(Z\) and write

\[
\tau_k:(Z,X,Y)\longmapsto(Z,X+kZ,Y).
\]

This is an algebraic action defined over \(\mathbb Q\).  At the period
point \(Z=2\pi i\), it is exactly Betti branch translation.  Hence the
remaining problem is not to construct the translations geometrically;
they already form a rational unipotent action.  The problem is to prove
that the algebraic-relation ideal of the comparison point contains enough
of its \(\tau_k\)-translates.

This is precisely the distinction between:

* de Rham--Betti full faithfulness, which controls tensors already stable
  under the motivic group; and
* Grothendieck period genericity, which would make the comparison point's
  Zariski locus stable under the whole motivic action.

## Consequence

**REDUCTION.**  Schanuel follows from finite, degree-dependent stability of
the isolated comparison point's relation ideal under the rational
unipotent action \(X\mapsto X+kZ\).

**BARRIER.**  Existing Ax--Schanuel controls positive-dimensional analytic
components, while existing de Rham--Betti theorems control invariant
tensors.  Neither makes a noninvariant single-point relation ideal stable.

**TARGET.**  Prove finite stability without assuming full period
genericity, perhaps by combining the parameter-free Khovanskii system with
arithmetic monodromy: only the explicitly bounded grid required by
interpolation must be descended.
