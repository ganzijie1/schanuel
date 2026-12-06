# Note 1602. Every algebraic lift of the isolated point pays one more parameter than branch dimension

## 1. Statement

Let

\[
 G_n=\mathbb G_a^n\times\mathbb G_m^n,
 \qquad \Gamma_n=\{(z,e^z):z\in\mathbb C^n\}.
\]

Assume Schanuel in arities below \(n\).  Let
\(P=(a,e^a)\) be a minimal-arity counterexample, so the coordinates of
\(a\) are rationally independent, and let

\[
 V=\operatorname {Zcl}_{\overline{\mathbf Q}}(P),
 \qquad \dim V\le n-1.
\]

Let \(S/\overline{\mathbf Q}\) be irreducible of dimension \(r\), and let
\(\mathcal V\subset S\times G_n\) be algebraic with fibres of dimension at
most \(n-1\).  Suppose an irreducible analytic germ

\[
 B\subset \mathcal V^{\rm an}\cap(S^{\rm an}\times\Gamma_n)
\]

passes through some \((s_0,P)\), and let \(A\subset\Gamma_n\) be the germ of
its image in \(G_n\).  Put \(d=\dim A\), and assume \(d>0\).

Then

\[
                         \boxed{r\ge d+1}.                  \tag{1.1}
\]

This is the **one-extra-parameter theorem**.  It applies to translation
families, Hilbert-scheme deformations, algebraic jet families, and universal
incidence constructions.  A one-parameter algebraic deformation cannot turn
the selected isolated point into a positive-dimensional exponential-graph
germ.

## 2. Proof

Let

\[
 U=\overline{\operatorname {pr}_{G_n}(\mathcal V)}^{\,\rm Zar}
 \subseteq G_n.
\]

The fibre-dimension theorem gives

\[
                         \dim U\le n-1+r.                   \tag{2.1}
\]

Every homogeneous rational relation among the additive coordinate functions
on \(A\) specializes at \(P\) to the same relation among the coordinates of
\(a\).  Minimality therefore makes their homogeneous rational rank equal to
\(n\).

Note 1579 applies to the positive-dimensional germ \(A\).  Its lower-arity
constant-field induction together with differential Ax--Schanuel gives

\[
 \dim\operatorname {Zcl}_{\overline{\mathbf Q}}(A)\ge n+d. \tag{2.2}
\]

But \(A\subset U\), hence (2.1)--(2.2) imply

\[
                         n+d\le n-1+r,
\]

which is (1.1).  No generic smoothness, transversality, or compactification
is needed.  \(\square\)

## 3. Consequences for proposed lifts

### 3.1. One-parameter deformation

For \(r=1\), (1.1) says \(d\le0\).  Thus a pencil of translates, a curve in
the Hilbert scheme, or a single deformation-to-the-normal-cone parameter
cannot produce a moving exponential point through \(P\).  Any apparent
analytic motion must either have constant image in \(G_n\), lose the standard
exponential anchor, or violate the fibre bound.

### 3.2. Two parameters

The first allowed case is \((r,d)=(2,1)\).  Here

\[
 \dim U\le n+1,
 \qquad
 \dim\operatorname {Zcl}(A)\ge n+1.                         \tag{3.1}
\]

Both inequalities can be equalities.  Consequently ordinary Ax--Schanuel
has no remaining dimensional surplus: a two-parameter lift of a curve is
not yet an exceptional-intersection contradiction.  It merely converts the
isolated defect into parameter dimension.

### 3.3. General parameter tax

For a \(d\)-dimensional lifted graph germ, at least \(d+1\) algebraic
parameters are necessary.  The extra parameter is exactly the original
defect-one shortage \(\dim V=n-1<n\).  Adding more Cartesian factors or jet
levels does not remove the shortage unless some independent theorem cuts the
effective parameter locus back to dimension at most \(d\).

## 4. What would make a lift useful

An algebraic lifting construction can still close the proof if it supplies
more than existence of \(B\).  One of the following would suffice:

1. a \(d\)-dimensional algebraic parameter locus carrying the lifted
   \(d\)-dimensional graph germ, contradicting (1.1);
2. a family with \(r=d+1\) together with one algebraic relation among the
   parameters that holds because the selected leaf is the standard anchored
   leaf;
3. a height or Galois theorem forcing the selected parameter values into a
   proper \(\overline{\mathbf Q}\)-subvariety of the parameter space; or
4. a weakly-special theorem showing that equality in (3.1) forces a rational
   relation among the original coordinates.

Items 2--4 are arithmetic or equality-case inputs.  They are not consequences
of ordinary differential Ax--Schanuel.

## 5. Scope

The theorem does not say that Hilbert schemes, jets, or multipoint spaces are
useless.  It gives a mandatory audit: count the dimension of the *effective
algebraic parameter image*, not the number of formal equations or the order
of the jet.  If a proposed lift uses at least \(d+1\) parameters, its positive
branch is dimensionally compatible with Ax--Schanuel.  The proposal must then
identify an additional anchored relation or a strict equality-case theorem.

The checker `tools/check-algebraic-lift-parameter-tax.py` verifies the complete
dimension ledger and the sharp threshold for all audited finite ranks.
