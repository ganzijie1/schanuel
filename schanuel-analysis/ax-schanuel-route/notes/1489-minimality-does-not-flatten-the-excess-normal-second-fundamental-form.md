# Minimality does not flatten the excess-normal second fundamental form

## 1. The question and the answer

Let

\[
 G=\mathbf G_a^n\times\mathbf G_m^n,
 \qquad
 D_i=\partial_{x_i}+y_i\partial_{y_i},
\]

and let \(V\subset G\) be the smooth \((n-1)\)-dimensional locus attached
to a hypothetical minimal-arity counterexample.  Notes 1366 and 1368 give

\[
 T_V\cap\mathcal D=0,
 \qquad \mathcal D=\langle D_1,\ldots,D_n\rangle,
\]

at its generic point.  Note 1487 shows that the ambient-degree filtered
principal parts depend on the excess-normal two-jet.  The natural hope is
that minimality or exceptional-intersection geometry forces this curvature
to vanish or become special.

The answer supplied here is negative at the level of all presently proved
geometric consequences of minimality:

* full excess curvature is exactly generic finiteness of the cofactor
  logarithmic Gauss map, and causes no dimension reduction;
* deficient curvature gives relative nullity, but without descent to a
  fixed rational subgroup it causes no minimality contradiction;
* a concrete algebraic family satisfies transversality, isolation, every
  proper-rank projection inequality, additive and multiplicative freeness,
  finite stabilizer, and generically finite deletion projections, while
  its excess-normal curvature at a common clean intersection point is an
  arbitrary scalar.

The example is not claimed to be a Schanuel counterexample: its displayed
intersection point is algebraic and hence is not \(\overline{\mathbf Q}\)-
generic on the curve.  Producing a generic point of such a curve on the
distinguished leaf \(y=e^x\) would itself produce forbidden
transcendence data.  The rigorous conclusion is that **minimality's known
algebraic projection ledger and clean excess intersection do not impose a
second-order identity**.  Any stronger rigidity must use new arithmetic
information from the distinguished exponential leaf.

## 2. The logarithmic Gauss and curvature equations

Put

\[
 \omega_i={dy_i\over y_i}-dx_i.
\]

The \(\omega_i\) annihilate \(\mathcal D\).  In local parameters
\(u_1,\ldots,u_{n-1}\) on \(V\), define

\[
 A_{ia}=\omega_i(\partial_{u_a})
 ={\partial_a y_i\over y_i}-\partial_a x_i.             \tag{2.1}
\]

Transversality says \(\operatorname{rank}A=n-1\).  Choose a nonzero row
\(\lambda=(\lambda_1,\ldots,\lambda_n)\) with

\[
                         \lambda^tA=0.                  \tag{2.2}
\]

Then

\[
 \eta=\sum_i\lambda_i\omega_i                         \tag{2.3}
\]

annihilates both \(T_V\) and \(\mathcal D\), so it generates the excess
conormal line.  The projective class

\[
 \kappa_V=[\lambda]:V\dashrightarrow\mathbf P^{n-1}    \tag{2.4}
\]

is the intrinsic cofactor logarithmic Gauss map of Notes 1453 and 1457.

Use the invariant flat logarithmic coordinates \((x_i,\log y_i)\).  The
excess-normal second fundamental form is

\[
 \boxed{
 \mathrm {II}_{ab}
 =\sum_i\lambda_i\left(
 {\partial_a\partial_b y_i\over y_i}
 -{\partial_a y_i\partial_b y_i\over y_i^2}
 -\partial_a\partial_bx_i\right).}                    \tag{2.5}
\]

Equivalently, formally put \(h_i=\log y_i-x_i\).  Then

\[
 A_{ia}=\partial_a h_i,
 \qquad
 \mathrm {II}_{ab}=\sum_i\lambda_i\partial_a\partial_bh_i. \tag{2.6}
\]

This is algebraic despite the notation \(h_i\): formula (2.5) contains
only regular/rational functions on \(V\).  It is the usual second
fundamental form of the residual immersion \(h:V\to\mathbf C^n\), or,
equivalently, the second fundamental form of \(V\subset G\) projected to

\[
                 T_G/(T_V+\mathcal D),                 \tag{2.7}
\]

which is a line.

Differentiating (2.2) gives the exact logarithmic Weingarten equation

\[
 \boxed{
 \sum_i(\partial_a\lambda_i)A_{ib}+\mathrm {II}_{ab}=0.} \tag{2.8}
\]

Since \(A:T_V\to\ker\lambda\) is an isomorphism, restriction to
\(\ker\lambda\) identifies a cotangent vector to
\(\mathbf P^{n-1}\) at \([\lambda]\) with a row modulo \(\lambda\).
Equation (2.8) therefore proves:

### Proposition 2.1 -- curvature is the differential of the cofactor map

\[
 \operatorname{rank}(d\kappa_V)
 =\operatorname{rank}\bigl(v\mapsto\mathrm {II}(v,-)\bigr),
 \qquad
 \ker(d\kappa_V)=\operatorname{rad}(\mathrm {II}).      \tag{2.9}
\]

This is an equality, not merely an implication.

## 3. Why general curvature does not lower dimension

If \(\mathrm {II}\) is generically nondegenerate, (2.9) says that
\(\kappa_V\) has rank \(n-1\).  Since both its source and target have
dimension \(n-1\), the cofactor map is generically finite.  No projection
of \(V\) has become smaller.  In particular, this does not contradict the
minimality inequalities

\[
 \dim [M]V\geq\operatorname{rank}M
 \quad(0<\operatorname{rank}M<n),                      \tag{3.1}
\]

for integer matrices \(M\).  It is the potentially positive branch of
Note 1453's canonical-map program, but boundary poles and adelic metrics
still prevent it from being an arithmetic contradiction.

If \(\mathrm {II}\) is deficient, (2.9) gives a relative-nullity
distribution.  Note 1457 shows the exact limitation: its directions may
move with the Gauss parameter.  Minimality is contradicted only after one
proves that a nonzero part descends to a fixed rational subgroup (or to a
fixed direction meeting \(\mathcal D\)).  Rank deficiency alone proves no
such descent.

Thus the curvature dichotomy is

\[
\begin{array}{ccl}
\mathrm {II}\text{ full rank}
&\Longleftrightarrow&\kappa_V\text{ generically finite},\\
\mathrm {II}\text{ deficient}
&\Longleftrightarrow&\text{moving logarithmic relative nullity},
\end{array}                                             \tag{3.2}
\]

and neither line is presently a contradiction.

## 4. A free, rotund curve family with arbitrary excess curvature

For \(\kappa\in\mathbf Q\), let \(V_\kappa\subset G_2\) be the open part
of the rational curve

\[
 x_1=u,\qquad x_2=u^2,\qquad
 y_1=1+2u,\qquad y_2=1+u+\kappa u^2,                   \tag{4.1}
\]

on which \(y_1y_2\ne0\).  All members pass through

\[
                         p=(0,0,1,1)\in\Gamma_2.       \tag{4.2}
\]

Their tangent vector at \(p\) is

\[
                         (1,0,2,1),                    \tag{4.3}
\]

independent of \(\kappa\).  It does not lie in
\(\mathcal D_p=\langle(1,0,1,0),(0,1,0,1)\rangle\), so
\(T_pV_\kappa\cap\mathcal D_p=0\).  Moreover

\[
 y_1-e^{x_1}=1+2u-e^u=u+O(u^2),                       \tag{4.4}
\]

so \(V_\kappa\cap\Gamma_2\) is an isolated reduced point at \(p\).

At \(u=0\), (2.1) gives

\[
 A=(1,1)^t,
 \qquad \lambda=(-1,1),                               \tag{4.5}
\]

for every \(\kappa\).  The logarithmic second derivatives are

\[
 h_1''(0)=-4,
 \qquad h_2''(0)=2\kappa-3,
\]

and hence

\[
 \boxed{\mathrm {II}_{V_\kappa,p}=2\kappa+1.}          \tag{4.6}
\]

Thus every rational scalar occurs after choosing
\(\kappa=(c-1)/2\), while the point, tangent, distribution-conormal map,
and excess line remain fixed.  In particular, \(V_{-1/2}\) has zero
curvature at \(p\), whereas \(V_0\) has full curvature.

The family also satisfies the standard algebraic minimality ledger.

1. For every nonzero \(m=(m_1,m_2)\in\mathbf Z^2\), the additive
   coordinate of the rank-one quotient is
   \(m_1u+m_2u^2\), which is nonconstant.  Hence
   \(\dim[m]V_\kappa=1\), proving every proper-rank rotundity inequality
   and additive freeness.
2. For \(\kappa=0\) and \(\kappa=-1/2\), the zero divisors of
   \(y_1\) and \(y_2\) are disjoint.  Valuations therefore show that
   \(y_1^{m_1}y_2^{m_2}\) is constant only for \(m_1=m_2=0\); these two
   curves are multiplicatively free.
3. Deleting the second coordinate leaves \((x_1,y_1)=(u,1+2u)\), so that
   projection is birational.  Deleting the first leaves a map containing
   \(x_2=u^2\), hence it is generically finite.  These are the geometric
   counterparts of the deletion equalities in the defect-one reduction.
4. The mixed-group stabilizer is finite.  In invariant tangent
   coordinates the tangent line is spanned by
   \[
   \left(1,2u,{2\over1+2u},
   {1+2\kappa u\over1+u+\kappa u^2}\right).            \tag{4.7}
   \]
   A fixed vector lying in this line for all \(u\) has a constant first
   component.  Its second component would then equal \(2u\) times that
   constant, forcing both to vanish, and consequently the whole vector to
   vanish.  A positive-dimensional stabilizer would supply such a fixed
   invariant tangent vector, so none exists.

These properties hold generically on the curve, not only at (4.2).
Consequently full excess curvature is compatible with every currently
available projection/stabilizer consequence of minimal arity.

## 5. The exact scope of the counterexample

The point (4.2) is not generic on \(V_\kappa\).  Therefore the example does
not contradict the genericity theorem of Note 1368 and is not advertised
as an actual minimal Schanuel locus.  There are two rigorous uses of it.

First, take the function-field generic point of \(V_\kappa\).  Its
intersection with the local \(\mathcal D\)-leaf through that point is
isolated, and it has all the generic projection and stabilizer properties
above together with general curvature.  Thus **generic clean excess
intersection itself** imposes no curvature identity.  What is absent is
that this leaf be the distinguished arithmetic leaf with invariants
\(y_ie^{-x_i}=1\).

Second, at the distinguished leaf point (4.2), all first-order and
minimality-ledger properties coexist with arbitrary two-jet curvature.
Thus any theorem forcing special curvature for the actual minimal locus
must use the simultaneous facts

\[
 p\text{ is }\overline{\mathbf Q}\text{-generic on }V,
 \qquad p\in\Gamma_n,                                  \tag{5.1}
\]

in a genuinely arithmetic way.  Neither formal Frobenius, the derived
excess line, rotundity, deletion finiteness, nor stabilizer finiteness is
enough.

## 6. Consequence for the transport program

Note 1487's curvature obstruction cannot be removed by citing minimality.
The finite-order flattening audit in Note 1491 shows that a natural curved
family costs degree linear in the contact order, so merely allowing the
formal flattening does not repair the quadratic-contact transport ledger.
The next valid alternatives are narrower:

1. use the full-rank branch to obtain a quantitative, boundary-charged
   theorem for the generically finite cofactor canonical map; or
2. in the deficient branch, prove arithmetic descent of the moving
   relative-nullity distribution to a fixed rational quotient; or
3. construct filtered principal-parts packets whose degree/height bounds
   are uniform in \(\mathrm {II}\), rather than trying to flatten it.

The statement “general curvature forces a lower-dimensional
counterexample” is false under the known hypotheses.  A new theorem would
have to exploit (5.1), not merely the local exceptional-intersection type.

`tools/check-excess-normal-curvature-minimality.py` verifies the
logarithmic Weingarten equation, formula (4.6), common first-order data,
transversality, the isolated intersection, the quotient nonconstancy, the
two multiplicative-freeness cases, and the fixed-stabilizer tangent test.
