# Syntomic functoriality does not stabilize the endpoint ideal

## The local evaluation ideal is not differential

Work near the target point

\[
b=-\frac12
\]

in the affine (\lambda)-line.  Its evaluation ideal is

\[
\mathfrak m_b=(\lambda-b).
\]

In the theta normalization of Note 385, the modular vector field is

\[
V=\frac12\lambda(1-\lambda)\frac d{d\lambda}.
\]

But

\[
V(\lambda-b)\big|_b
=\frac12b(1-b)=-\frac38\ne0.
\]

Therefore

\[
V(\mathfrak m_b)\not\subset\mathfrak m_b.
\]

This is the local-algebra reason that a value relation at an ordinary
point does not propagate to its derivative.  The same calculation is
visible in the exact identity

\[
\mathcal D_6(QH)(b)=\frac58\log864\ne0
\]

under the hypothetical relation (H(b)=0).

## What comparison theorems actually preserve

Syntomic, de Rham, etale, and Betti comparison maps are functorial for
cohomology classes and compatible with their connections.  Thus a
motivic relation which is zero as a class has compatible zero images in
every realization.

The assertion

\[
H(b)=0
\]

is weaker and of a different kind.  It says that one scalar coordinate of
one complex period matrix vanishes after evaluation at one algebraic
point.  It does not say that the underlying ordered Eisenstein/Kummer
extension class is zero.  In particular:

1. the six deck-conjugate coordinates need not vanish;
2. the de Rham section need not vanish in a neighbourhood of (b);
3. no p-adic or syntomic coordinate is forced to vanish;
4. compatibility with the connection cannot turn point evaluation into a
   horizontal functional.

Hence the syntomic Eisenstein and Rankin--Eisenstein results cited in
Notes 375--377 do not imply the single-point stability assertion
(\mathrm{SDS}_{Q,H}) from Note 385.  Importing such an implication would
amount to assuming an injective numerical period map strong enough to
settle the problem already.

**THEOREM.** The target evaluation ideal is transverse to the modular
Gauss--Manin vector field.  General connection functoriality cannot make
it differential.

**BARRIER.** A categorical comparison square can transport a motivic
relation, but it cannot promote an accidental isolated zero of one period
coordinate into a motivic relation.

## The viable use of the Serre identity

The identity from Note 385 is still useful without any false stability
assumption.  Under (H(b)=0), the section

\[
L=QH
\]

has a simple zero with the explicitly nonzero covariant derivative

\[
\mathcal D_6L(b)=\frac58\log864.
\]

Consequently (L^n) has exact order (n), and its first nonzero iterated
covariant derivative is

\[
\mathcal D^{(n)}_{6n}(L^n)(b)
=n!\left(\frac58\log864\right)^n,
\]

where the successive Serre weights are increased by two at each step.
Only the principal derivative term contributes at order (n), so this
formula is independent of the lower connection terms.

This supplies a canonical terminal pivot for a multiplicity determinant.
It does not assert that the pivot is algebraic; rather, it identifies the
exact nonzero period factor which must cancel or be isolated in a product-
formula argument.  The multilevel theta cycle controls the integral
carrier, while the powers (L^n) create the required high multiplicity
without postulating differential stability of a point-value ideal.

**REVISED LIVE TARGET.** Build a Hermite--Pade or Bost determinant from
the sections

\[
1,L,L^2,\ldots,L^n
\]

and their multilevel Eisenstein lifts, divide out the universal terminal
factor

\[
\prod_{r=1}^n r!\left(\frac58\log864\right)^r,
\]

and test whether the remaining integral theta determinant has a positive
adelic defect.  This is a genuine multiplicity method; unlike
(\mathrm{SDS}_{Q,H}), it does not assume the desired isolated-point
relation transport.
