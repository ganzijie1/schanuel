# The double Kummer torsor is missing orbit propagation

## The period point

Put

\[
T=2\pi i,\qquad x=\log 2,\qquad y=\log 3.
\]

The Kummer 1-motive attached to an algebraic number \(a\) has, after
choices of Betti and de Rham bases, a triangular period matrix whose
nontrivial entries are \(T\) and \(\log a\).  For the direct sum of the
Kummer motives of \(2\) and \(3\), the unipotent period coordinates are
therefore \(x,y\).  Since \(2\) and \(3\) are multiplicatively
independent, the expected unipotent radical has two independent
directions.

The corresponding Betti monodromy translations are

\[
(x,y)\longmapsto(x+mT,y+nT),
\qquad m,n\in\mathbb Z.
\]

This is the finite-dimensional period-torsor version of the logarithmic
monodromy used in the artificial-cusp construction.

## One translated relation would suffice

Assume hypothetically that

\[
xy=q\in\mathbb Q.
\]

The hypersurface \(XY-q=0\) is not invariant under either unipotent
direction.  Indeed, if the same relation held after just one nontrivial
translation in the first coordinate, then

\[
(x+T)y=q=xy
\]

would imply \(Ty=0\), which is impossible.  Likewise, propagation in
the second direction gives \(Tx=0\).

Thus the arithmetic target has been reduced to an exact missing
statement:

**ORBIT-PROPAGATION TARGET.**  If an algebraic-coefficient polynomial
relation holds at the comparison point of the double Kummer motive,
then some nontrivial unipotent translate of that relation also holds, or
there is an equivalent tensor relation stable under that translation.

Even one translated copy, not the full orbit, would prove the
irrationality of \(\log2\log3\).

## Why the known 1-motive theorem does not supply it

Huber--Wustholz determine all \(\overline{\mathbb Q}\)-linear relations
among 1-periods.  This controls expressions linear in

\[
1,T,x,y,
\]

and recovers the relevant Baker-type linear independence.  The equation
\(xy-q=0\), however, is quadratic in period coordinates.  It is not a
linear relation among periods of the original 1-motive, and tensoring
the realization does not automatically make the value relation into a
monodromy-invariant de Rham--Betti class.

The full Grothendieck period conjecture would assert that the comparison
point is generic in its period torsor and would therefore exclude the
noninvariant hypersurface \(XY-q=0\).  The known theorem for 1-periods is
the linear, not this genericity, statement.

## Comparison with the abelian-CM argument

Krisman's abelian-CM theorem starts with a Galois-stable lattice of
character relations.  Multiplicity-freeness of the odd rational group
algebra and the \(\{0,\pm1\}\) lemma then force a difference of two
weights, which full faithfulness on \(H^1\) excludes.

Its period formulation explicitly assumes that every Galois translate
of the relevant CM-period monomial is algebraic up to the same Tate
power.  A single monomial relation remains open.  For the Kummer points
\(2,3\in\mathbb Q^\times\), coefficient Galois action does not generate
the Betti translations

\[
x\mapsto x+T,\qquad y\mapsto y+T.
\]

Consequently the decisive first input of the CM proof, a nonzero stable
relation lattice, is absent here.  The finite group-ring lemma has
nothing on which to act.

## Consequence for the main route

**REDUCTION.**  Irrationality of \(\log2\log3\) follows from one-step
unipotent orbit propagation for the double Kummer period point.

**BARRIER.**  Full faithfulness and all known linear period theorems see
only stable tensor relations; they do not propagate an accidental
quadratic equation at a single comparison point.  Assuming such
propagation is already a special case of the period-genericity problem
we are trying to prove.

**TARGET.**  The useful analogue of the CM-type enlargement would be an
arithmetic construction that packages the principal logarithms and at
least one Betti translate into a single Galois-stable algebraic object.
The artificial-cusp method was an analytic attempt to build exactly
this package; Notes 337--343 show why its rank-one unipotent realization
is too expensive.  The remaining opening is to realize the same orbit
inside a semisimple higher-rank family, where several translates share
one denominator layer.

## Sources

* A. Huber and G. Wustholz, *Transcendence and linear relations of
  1-periods*, arXiv:1805.10104.
* S. Krisman, *De Rham--Betti groups of abelian varieties with abelian
  complex multiplication*, hexagon:2611.01273v1, especially the period
  formulation stating the all-Galois-translates hypothesis.
