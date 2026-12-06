# Note 1689. Existential Siegel selection reduces to a short Bezout certificate

## 1. Why the quantifier can be weakened

Note 1687 shows that an additive lower bound for every low-height free
coordinate tuple is false.  The auxiliary-function argument only needs one
admissible vector.  This leaves a genuine alternative to a pointwise
transcendence measure.

Let

\[
 c^{(1)}(\Theta),\ldots,c^{(r)}(\Theta)
\]

be an explicitly constructed bounded-degree, bounded-height family in the
symbolic kernel of the initial Hermite matrix.  For the first Ferrers row
which does not annihilate the whole symbolic kernel, clear the common chart
denominator and write

\[
 G_a(\Theta)=D_{\cal B}(\Theta)\,v(\Theta)c^{(a)}(\Theta)
 \in K_0[\Theta].                                      \tag{1.1}
\]

It is enough to prove that at least one \(G_a(\theta)\) is not too small.
There is no need to control every linear combination of the \(c^{(a)}\).

## 2. The exact Bezout mechanism

First remove only a polynomial gcd which has independently been proved to
be common projective content and therefore cancels from the normalized
Ferrers ratio.  This qualification is indispensable: an arbitrary common
factor can itself be extremely small at \(\theta\).  Suppose that after this
allowed normalization the resulting family \(\widetilde G_a\) generates the
unit ideal and admits a certificate

\[
 \sum_{a=1}^r A_a(\Theta)\widetilde G_a(\Theta)=d,
 \qquad 0\ne d\in {\cal O}_{K_0}.                         \tag{2.1}
\]

At the selected embedding,

\[
 \max_a|\widetilde G_a(\theta)|_\sigma
 \ge { |d|_\sigma\over
        \sum_a|A_a(\theta)|_\sigma}.                       \tag{2.2}
\]

If \(\deg A_a\le Q\) and their logarithmic coefficient height is at most
\(H_A\), then

\[
 \log\sum_a|A_a(\theta)|_\sigma
 \le H_A+Q\log^+|\theta|+\log(r(Q+1))+O_{K_0}(1).          \tag{2.3}
\]

The product formula supplies the corresponding lower bound for the nonzero
algebraic integer \(d\) once all its other conjugate sizes are included.
Consequently a certificate with

\[
 H_A+Q+ h(d)\ll B+q^2\log(q+2)                            \tag{2.4}
\]

selects at least one good auxiliary vector at precisely the required
additive scale.  This is strictly weaker than the false assertion that every
low-height tuple is good.

If the gcd is a nonconstant \(g(\Theta)\) which does not cancel from the
projective normalization, (2.1) has right hand side \(g\), not a nonzero
algebraic constant.  Then (2.2) contains \(|g(\theta)|\), and bounding that
factor is again a transcendence-measure problem.  Merely declaring the
family `primitive' would therefore be circular.

The symbolic/evaluated distinction is essential.  The identity (2.1) is in
\(K_0[\Theta]\), before \(\Theta=\theta\).  A real linear combination chosen
only after evaluation need not have algebraic coefficients of controlled
height and is not an admissible auxiliary vector.

## 3. What generic elimination actually costs

For two coprime integer polynomials of degree at most \(q\) and logarithmic
height at most \(B\), the Sylvester matrix gives

\[
 A_1G_1+A_2G_2=\operatorname {Res}(G_1,G_2),               \tag{3.1}
\]

with \(\deg A_i<q\) and, by Hadamard's inequality,

\[
 h(A_i),\ \log|\operatorname {Res}(G_1,G_2)|
 \le O\bigl(qB+q\log(q+1)\bigr).                          \tag{3.2}
\]

The same scale follows from generic effective ideal membership for a finite
family.  In the economical packet

\[
 q\asymp\sqrt T,\qquad B\asymp T\log T,
\]

so (3.2) costs \(T^{3/2}\log T\), still too large for the
\(T\log T\) zero-removal ledger.  Ordinary gcd removal therefore does not
solve the problem.  What is needed is a **structured short Bezout theorem**
for the actual Hermite--Pluecker residual ideal, saving the generic factor
\(q\) multiplying \(B\).

## 4. Relation to sign-compatible lattice selection

Minkowski or Bombieri--Vaaler can produce short vectors in the symbolic
kernel lattice.  They do not by themselves control the angle between that
lattice and the next evaluated Ferrers row.  If all chosen short generators
have tiny values \(G_a(\theta)\), every bounded integral combination of them
does too.  The missing angle is exactly what (2.1)--(2.4) measure.

Equivalently, a sign-compatible selection theorem must prove one of the
following additional facts:

1. the low-height kernel lattice meets a residual cone whose aperture has an
   additive lower bound; or
2. the primitive residual ideal has a certificate satisfying (2.4).

The second formulation is algebraic and avoids quantifying over arbitrary
low-height tuples.  It also identifies a concrete place where the special
Ferrers/Schur structure could help: a fraction-free subresultant or a
Neville network would have to telescope the coefficient-height contribution,
not merely prove that the residual gcd is one.

## 5. Status

This note proves the existential reduction (2.2), conditional on a justified
projective-content removal and a unit residual ideal; it does not prove the
short-certificate bound (2.4), nor that the actual residual ideal is a unit
after the allowed normalization.  The latter are new, narrower targets. Generic Bezout bounds
miss it by a factor \(q\asymp\sqrt T\).  Thus sign-compatible Siegel
selection is not presently a completed escape from the family-specific
transcendence input, but it converts that input into a structured ideal-
membership question which can be attacked by fraction-free elimination.

`tools/check-existential-bezout-selection.py` checks the certificate
selection inequality on exact polynomial examples, verifies the common-gcd
normalization, and records the generic Sylvester dimensions behind (3.1).
