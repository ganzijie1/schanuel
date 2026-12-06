# Note 2118. Algebraic torus base change cannot see the logarithm divisor

## 1. Density forced by Note 2117

Let \(V=Z(F)\subset\mathbf A^n\) be the irreducible algebraic logarithm
divisor through \(a\), where \(e^a=\beta\in
(\overline{\mathbf Q}^{\,*})^n\) has full toric rank.  Assume \(F\) is the
least-arity nonlinear relation under consideration.

Note 2117 proves that no nonzero Laurent polynomial \(G\) satisfies

\[
 G(e^{X_1},\ldots,e^{X_n})=0\quad\text{on }V.        \tag{1.1}
\]

Equivalently,

\[
\boxed{\overline{\exp(V)}^{\,\mathrm{Zar}}=\mathbf G_m^n.} \tag{1.2}
\]

This turns the vague descent problem into an exact obstruction.

## 2. Algebraic base correspondences cannot isolate \(V\)

Let \(S\) be any algebraic variety and let

\[
 R\subset\mathbf G_m^n\times S                      \tag{2.1}
\]

be an algebraic correspondence.  Suppose an algebraic section
\(\sigma:\mathbf G_m^n\dashrightarrow S\) is defined on a dense open and

\[
 (\exp X,\sigma(\exp X))\in R
 \quad\text{for every }X\text{ in a dense open of }V. \tag{2.2}
\]

The graph of \(\sigma\) is algebraic, and (1.2) says that the points in
(2.2) are Zariski dense in that graph.  Hence

\[
 \operatorname{Graph}(\sigma)\subset R.             \tag{2.3}
\]

Thus the relation holds generically on the whole torus base.  It does not
single out the logarithm divisor and cannot be the second conormal sharing
only \(F=0\).

The same conclusion holds for a generically finite algebraic
correspondence after passing to an irreducible branch: a branch containing
the lift of a Zariski-dense subset dominates the torus.  Finite isogenies,
Hecke correspondences, algebraic theta-level structures, and algebraic
base changes therefore do not turn \(V\) into an algebraic base divisor.

## 3. The Kummer trilemma

An algebraic auxiliary construction coupled to the Kummer point has three
elementary possibilities.

1. **It uses only orbit invariants.**  Then its equations are algebraic in
   \(Y=e^X\), and Note 2117 excludes a return along \(V\).
2. **It uses a logarithm or iterated-integral coordinate.**  Then its
   conormal detects the unipotent weak orbit and pays \(w\ge1\); Notes 2114
   and 2116 show the loss persists at depths two and three.
3. **It is pulled back algebraically from the torus base.**  Then (2.3)
   makes any relation holding along \(V\) generic on the base, so it supplies
   no new conormal supported specifically on \(F=0\).

An independent direct product is the degenerate overlap of cases 1 and 3
and was already excluded in Note 2107.

## 4. What remains logically possible

The trilemma does not exclude a period equation involving a genuinely
non-split pure variation.  Such an equation is not an algebraic section of
the auxiliary variety: its value is itself a period.  It could, in
principle, define an incidence in the enlarged period torsor whose
pullback contains \(V\).

But the selected numerical equality \(F(a)=0\) supplies that incidence
only at one point.  To apply Bakker--Tsimerman Proposition 5.5 one still
needs propagation to a dense open of \(V\).  Algebraic torus base change
cannot perform this propagation by (1.2)--(2.3).

The remaining bridge can therefore be stated without geometric decoration:

> **Non-split transverse period propagation (NTPP).**  
> From the selected relation \(F(a)=0\), construct two algebraically
> independent equations on an enlarged period torsor whose pullbacks are
> divisible by \(F\), whose conormals annihilate the restricted weak orbit,
> and whose auxiliary period quotient is Hodge generic.

NTPP implies TAGPRE.  Conversely, after the internal, invariant, and
base-change cases above are removed, any TAGPRE construction must contain
an NTPP mechanism.

This identifies the current proof gap more sharply: it is not the absence
of a sufficiently deep path torsor, theta level, or isogeny.  It is the
absence of a theorem propagating one numerical logarithm relation into two
transverse period equations along its entire algebraic divisor.

Run: python tools/check-note2118-torus-base-density.py
