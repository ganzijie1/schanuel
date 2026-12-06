# Note 1578. Finite coordinate deletions are étale at the minimal point

Let

\[
 p=(a,e^a),\qquad
 V=\operatorname {Zcl}_{\overline{\mathbf Q}}(p)
 \subset G_a^n\times G_m^n
\]

come from a hypothetical minimal-arity Schanuel counterexample.  Root Note 01
proves

\[
 \dim V=n-1,\qquad
 \operatorname {trdeg}_{\mathbf Q}
 \mathbf Q(a_{\widehat i},e^{a_{\widehat i}})=n-1              \tag{1.1}
\]

for every deleted coordinate \(i\).  This note determines exactly what the
resulting finite projections do and do not imply.

## 1. Every deletion is generically finite

Let

\[
 \pi_i:G_a^n\times G_m^n\longrightarrow
 G_a^{n-1}\times G_m^{n-1}
\]

delete the pair \((X_i,Y_i)\), and put
\(V_i=\overline{\pi_i(V)}\).  Equation (1.1) gives

\[
 \dim V_i=n-1=\dim V.                                          \tag{1.2}
\]

Therefore \(\pi_i|_V:V\to V_i\) is dominant and generically finite, or
equivalently

\[
 \overline{\mathbf Q}(V_i)\subset\overline{\mathbf Q}(V)
\]

is a finite extension.  Both \(X_i\) and \(Y_i\) are algebraic over the
remaining coordinate pairs.

This is an unconditional consequence of the hypothetical minimal
counterexample assumptions.

## 2. The selected point avoids every branch locus

### Proposition 2.1

For every \(i\), there are \(\overline{\mathbf Q}\)-open neighborhoods
\(p\in U_i\subset V\) and \(W_i\subset V_i\) such that

\[
                       U_i\longrightarrow W_i                  \tag{2.1}
\]

is finite étale.

### Proof

A generically finite morphism gives a finite extension of function fields.
After shrinking source and target it becomes finite.  Characteristic zero
makes the extension separable, so after a further shrink it is étale.
All removed loci are proper closed subsets defined over
\(\overline{\mathbf Q}\).

The point \(p\) is \(\overline{\mathbf Q}\)-generic on its own locus \(V\):
it belongs to every nonempty \(\overline{\mathbf Q}\)-open subset of \(V\).
It therefore belongs to the common finite-étale open.  QED.

Since there are only finitely many coordinates, one may intersect the
\(U_i\).  Thus all deletion maps are simultaneously finite étale near \(p\).
Multiple projections do not create branch at the minimal point; genericity
forces the opposite conclusion.

## 3. What trace, norm, and discriminant actually produce

Let \(L=\overline{\mathbf Q}(V)\) and
\(K_i=\overline{\mathbf Q}(V_i)\).  For \(f\in L\),

\[
 \operatorname {Tr}_{L/K_i}(f),\quad
 \operatorname {N}_{L/K_i}(f)\in K_i.                          \tag{3.1}
\]

These are rational functions on \(V_i\), not algebraic constants.  After
choosing integral models, the discriminant is a
\(\overline{\mathbf Q}\)-rational section whose zero divisor is the branch
divisor.  Proposition 2.1 gives

\[
                         \operatorname {Disc}_i(p)\ne0.         \tag{3.2}
\]

Evaluation at the generic complex point usually produces a transcendental
number.  Taking several traces, norms, resultants, or discriminants therefore
does not by itself give a nonzero element of a fixed number field to which a
product formula applies.

Nor can their branch divisors be forced to meet at \(p\): every nonzero
\(\overline{\mathbf Q}\)-rational section is nonzero at the generic point.
An identically zero discriminant would mean generic inseparability, impossible
in characteristic zero.

## 4. Minimal algebraic counterexample to a branch/monodromy forcing claim

The obstruction already occurs for \(n=2\), the first possible defect-one
dimension.  Let \(V\) be the rational curve with parameter \(t\),

\[
 (X_1,Y_1,X_2,Y_2)
 =\bigl(t^2,t^2+1,(t-1)^3,(t-1)^3+1\bigr),                    \tag{4.1}
\]

restricted to the open set where the two \(Y\)-coordinates are nonzero.
It is defined over \(\mathbf Q\) and has dimension \(1=n-1\).

Deleting the second coordinate pair gives

\[
 \mathbf Q(t^2)\subset\mathbf Q(t),\qquad [\mathbf Q(t):\mathbf Q(t^2)]=2,
\]

while deleting the first gives

\[
 \mathbf Q((t-1)^3)\subset\mathbf Q(t),\qquad
 [\mathbf Q(t):\mathbf Q((t-1)^3)]=3.                         \tag{4.2}
\]

Thus both deletion projections are finite and have nontrivial monodromy.
Their defining polynomials and discriminants are

\[
 T^2-u,\quad 4u;\qquad S^3-v,\quad-27v^2.                     \tag{4.3}
\]

Pulled back to \(V\), the branch sections are

\[
                         4t^2,\qquad-27(t-1)^6.                \tag{4.4}
\]

Their affine zero loci are disjoint.  Hence even two nontrivial finite
projection monodromies do not force a common exceptional intersection.

There is no nonzero rational affine relation among the additive coordinates:

\[
 q_1t^2+q_2(t-1)^3=c\quad\text{identically}
 \quad\Longrightarrow\quad q_1=q_2=c=0.                       \tag{4.5}
\]

The curve is also generically transverse to the exponential distribution.
Indeed, comparing its tangent with

\[
 D_i=\partial_{X_i}+Y_i\partial_{Y_i}
\]

gives the two tangency residuals

\[
 Y_1X_1'-Y_1'=2t^3,\qquad
 Y_2X_2'-Y_2'=3(t-1)^5,                                      \tag{4.6}
\]

which have no common zero.  Thus the finite projections and their monodromy
force neither a positive-dimensional exponential leaf nor a rational affine
relation.

This curve is not asserted to contain a generic point of the exponential
graph.  That would be arithmetic information of Schanuel strength.  Its role
is precise: it disproves any proposed implication using only dimension,
finite coordinate deletions, branch divisors, and monodromy.

## 5. Surviving geometric target

For the hypothetical minimal point, coordinate deletion supplies a common
finite-étale neighborhood and finite separable field extensions.  Any useful
trace/norm construction must add information involving the exponential
incidence itself.  At minimum it must do one of the following:

1. construct a symbolic trace whose value is constant in
   \(\overline{\mathbf Q}^{\times}\), not merely an element of \(K_i\);
2. show that the exponential differential distribution makes a trace section
   vanish identically, contradicting its nonzero value at the generic point;
3. build a correspondence between different deletion covers whose monodromy
   is incompatible with the full \(D\)-rank proved in Note 1368.

Without such an extra identity, branch/monodromy data are locally invisible
at \(p\).  In particular, multiple finite projections alone cannot replace
the arithmetic specialization gate.

The checker tools/check-coordinate-deletion-branch-counterexample.py verifies
(4.3)--(4.6) symbolically.
