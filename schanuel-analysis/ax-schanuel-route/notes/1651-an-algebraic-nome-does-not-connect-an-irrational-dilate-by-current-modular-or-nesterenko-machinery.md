# Note 1651. An algebraic nome does not connect an irrational dilate by current modular or Nesterenko machinery

## 1. The proposed change of modular parameter

Let

\[
  b\in\overline{\mathbf Q},\qquad 0<|b|<1,
  \qquad b=e^{2\pi i\tau},
  \qquad \tau={\log b\over 2\pi i},
\]

where a logarithm branch is fixed, and let
\(\alpha\in\overline{\mathbf Q}\setminus\mathbf Q\).  The anchored
exponential value is

\[
                         b^\alpha=e^{2\pi i\alpha\tau}.       \tag{1.1}
\]

This suggests using the algebraic number \(b\), rather than \(b^\alpha\),
as the modular nome.  Nesterenko's theorem is then immediately applicable
to the Ramanujan functions at \(b\).  The question is whether modular
equations, theta lifts, or an enlarged Ramanujan differential system can
transfer this information from \(\tau\) to \(\alpha\tau\) and hence to
\((\log b,b^\alpha)\).

There is a sharp answer for all presently standard interfaces:

* \(\tau\) and \(\alpha\tau\) are not in one rational Hecke orbit;
* finite-level modular and theta equations therefore do not connect them;
* the enlarged differential equations are polynomial, but their relevant
  solution is not a Taylor-series solution at the cusp;
* moving the expansion point away from the cusp makes the unknown target
  values themselves into Taylor coefficients and destroys Nesterenko's
  arithmetic input.

Thus the algebraic-nome idea does not currently prove the target.  It does,
however, identify a precise new theorem that would be sufficient.

## 2. The exact Hecke-orbit obstruction

First, \(\tau\) is transcendental.  Indeed, if it were rational, then
\(b=e^{2\pi i\tau}\) would be a root of unity, contrary to \(|b|<1\).  If
it were algebraic irrational, then

\[
             b=e^{2\pi i\tau}=(-1)^{2\tau}                 \tag{2.1}
\]

for the determination using \(\log(-1)=\pi i\), and
Gelfond--Schneider would make this value transcendental.  Both alternatives
contradict algebraicity of \(b\).

Now suppose that \(\alpha\tau\) were related to \(\tau\) by a rational
fractional-linear transformation:

\[
 \alpha\tau={a\tau+b_0\over c\tau+d},\qquad
 a,b_0,c,d\in\mathbf Q,\qquad ad-b_0c\ne0.                 \tag{2.2}
\]

The denominator cannot vanish, since that would make \(\tau=-d/c\)
rational.  Cross multiplication gives

\[
       c\alpha\tau^2+(d\alpha-a)\tau-b_0=0.               \tag{2.3}
\]

All coefficients in (2.3) are algebraic.  Since \(\tau\) is
transcendental, they must all vanish:

\[
                    c=0,\qquad b_0=0,\qquad d\alpha=a.     \tag{2.4}
\]

The nonzero determinant now forces \(a,d\ne0\), and (2.4) gives
\(\alpha=a/d\in\mathbf Q\), a contradiction.  Therefore

\[
 \boxed{\ \alpha\notin\mathbf Q\quad\Longrightarrow\quad
         \alpha\tau\notin {\rm GL}_2(\mathbf Q)\cdot\tau.\ } \tag{2.5}
\]

This proof also records all degeneracies.  If \(c\tau+d=0\), then \(\tau\)
is rational.  If \(c=b_0=0\), a valid matrix gives only rational scalings
\(\alpha=a/d\).  A zero determinant is not a modular or Hecke
transformation.  No additional case remains.

If \(\alpha\tau\notin\mathfrak H\), it is not even a modular parameter in
the upper half-plane and this proposed bridge stops immediately.  If
\(\alpha\tau\in\mathfrak H\), then over \(\mathbf C\) the elliptic curves
\(\mathbf C/(\mathbf Z+\tau\mathbf Z)\) and
\(\mathbf C/(\mathbf Z+\tau'\mathbf Z)\) are isogenous precisely when
\(\tau'\in {\rm GL}_2^+(\mathbf Q)\cdot\tau\).  Consequently (2.5) excludes
every standard modular-polynomial bridge
\(\Phi_N(j(\tau),j(\alpha\tau))=0\) arising from an isogeny.

Changing the nome convention from \(e^{2\pi i\tau}\) to
\(e^{\pi i\tau}\), changing the logarithm branch, or passing through
finitely many levels only applies rational transforms to \(\tau\); none
changes the irrational multiplier \(\alpha\) into a rational one.

## 3. Why multilevel theta identities do not cross the gap

The available theta-constant results use modular equations between
arguments such as

\[
                 \tau,\quad n\tau,\quad {a\tau+b_0\over c\tau+d},
                 \qquad n\in\mathbf Z_{>0}.                \tag{3.1}
\]

For example, Elsner--Tachiya prove algebraic independence of
\(\vartheta_3(\tau)\) and \(\vartheta_3(n\tau)\), for algebraic nome and
integer \(n\ge2\), by explicit modular polynomials.  These theorems are
strong, but their argument set remains inside the rational Hecke orbit.

A finite ramification \(q=t^N\) changes

\[
                   q^\alpha=t^{N\alpha}.                   \tag{3.2}

\]

It turns this into an ordinary integral power only if \(N\alpha\in\mathbf
Z\), hence only if \(\alpha\in\mathbf Q\).  More precisely, for irrational
\(\alpha\), \(t^{N\alpha}\) belongs neither to
\(\overline{\mathbf Q}[[t]]\) nor to the Puiseux field
\(\bigcup_M\overline{\mathbf Q}((t^{1/M}))\).  At the same time
\(\log q=N\log t\), so the logarithmic singularity also survives every
finite cover.  Equivalently, continuation around the cusp multiplies
\(q^\alpha\) by \(e^{2\pi i\alpha}\); for algebraic irrational \(\alpha\),
this monodromy has infinite order.  Thus no finite number of theta levels
or finite ramified covers removes the irrational dilation.  This is an
obstruction to the **standard**
modular-equation mechanism, not a theorem that every conceivable relation
between modular values at the two arguments is impossible.

## 4. What Nesterenko gives at the algebraic nome

Write \(P=E_2,Q=E_4,R=E_6\) in Ramanujan's nome normalization.  Nesterenko
proved, for every \(0<|q|<1\),

\[
       \operatorname {trdeg}_{\mathbf Q}
       \mathbf Q(q,P(q),Q(q),R(q))\ge3.                    \tag{4.1}

\]

When \(q=b\) is algebraic, (4.1) implies that the three numbers

\[
                         P(b),\quad Q(b),\quad R(b)          \tag{4.2}

\]

are algebraically independent.  This is a genuine packet of three
independent modular values at our parameter.

It does not select the two missing quantities

\[
                         L=\log b,\qquad Y=b^\alpha.         \tag{4.3}

\]

Knowing that the modular packet has transcendence degree three gives no
lower bound for

\[
 \operatorname {trdeg}_{\overline{\mathbf Q}(P(b),Q(b),R(b))}
 \overline{\mathbf Q}(P(b),Q(b),R(b),L,Y).                 \tag{4.4}

\]

The target needs (4.4) to be two (or another theorem that directly
eliminates a relation between \(L\) and \(Y\)).  Nesterenko's stated
theorem only supplies the already occupied modular three dimensions.

## 5. The enlarged differential system exists

With \(D=q\,d/dq\), one may formally adjoin

\[
 DL=1,\qquad DY=\alpha Y                                  \tag{5.1}

\]

to Ramanujan's equations

\[
 DP={P^2-Q\over12},\qquad
 DQ={PQ-R\over3},\qquad
 DR={PR-Q^2\over2}.                                       \tag{5.2}

\]

Together with \(Dq=q\), equations (5.1)--(5.2) define a polynomial vector
field over \(\overline{\mathbf Q}\) on the affine coordinates
\((q,L,Y,P,Q,R)\).  Hence closure under differentiation is **not** the
missing step.  It may be meaningful to seek a new D-property and a new
multiplicity estimate for this six-coordinate integral curve.

However, the conditional multiplicity lemma used in the Nesterenko method
assumes that every component of the selected solution belongs to
\(\mathbf C[[q]]\), analytic at \(q=0\).  The proposed additions violate
this hypothesis in two different ways:

1. \(L=\log q\) has a logarithmic singularity at the cusp;
2. \(Y=q^\alpha\) is not a Puiseux series on any finite cover when
   \(\alpha\notin\mathbf Q\), and has infinite cusp monodromy.

The obstruction survives every finite ramification by (3.2).  Therefore
the existing D-property/multiplicity theorem cannot simply be invoked for
the enlarged solution.  It is not enough to observe that its vector field
is polynomial.

There is a second, arithmetic obstruction.  Nesterenko's value proof uses
the integral Taylor coefficients and controlled growth of the
\(q\)-expansions of \(P,Q,R\) at the cusp to construct integer auxiliary
polynomials with controlled degree, height, and very high order.  If one
moves the expansion point to the algebraic point \(q=b\), then

\[
 \begin{aligned}
  \log q&=\log b+\sum_{n\ge1}{(-1)^{n+1}\over n}
                    \left({q-b\over b}\right)^n,\\
  q^\alpha&=b^\alpha\sum_{n\ge0}{\alpha\choose n}
                    \left({q-b\over b}\right)^n.           \tag{5.3}
 \end{aligned}

\]

The constant coefficients are precisely the unknown target values
\(\log b\) and \(b^\alpha\); the expansions of the modular functions at
\(b\) likewise involve their transcendental values.  One can normalize
them away by setting

\[
             L'=\log(q/b),\qquad Y'=(q/b)^\alpha.           \tag{5.4}
\]

Then \(L'=\log(1+u)\) and \(Y'=(1+u)^\alpha\), with
\(u=(q-b)/b\), have algebraic Taylor coefficients.  But at the target point
\(u=0\) their values are only \(0\) and \(1\): the numbers to be proved
independent have disappeared.  To retain

\[
                 L=\log b+L',\qquad Y=b^\alpha Y'          \tag{5.5}
\]

as coordinates of the formal curve, its base and initial point must contain
\(\log b\) and \(b^\alpha\) (and the translated modular coordinates still
contain \(P(b),Q(b),R(b)\)).  The resulting coefficient field is at least
\(\overline{\mathbf Q}(\log b,b^\alpha)\).  In particular, any coefficient
field containing \(\log b\) is not a number field, since \(\log b\) is
transcendental by Hermite--Lindemann.

This is exactly outside the arithmetic hypothesis in Fonseca's geometric
generalization of Nesterenko's method: Theorem 1.2 starts with a number field
\(K\), its ring of integers \(\mathcal O_K\), and an integral formal curve
\(\operatorname {Spf}\mathcal O_K[[u]]\to\mathcal X\).  The Arakelov-slope
construction of auxiliary sections uses that arithmetic model.  Replacing
\(K\) by \(\overline{\mathbf Q}(\log b,b^\alpha)\) is therefore not an
application of that theorem.  Thus local analyticity at \(b\), even after
the normalization (5.4), does not provide the arithmetic formal curve
required by the auxiliary-polynomial construction.

This distinction is important.  The enlarged system is not disproved, and
one has not shown that no D-property can hold.  What fails is the
hypothesis and arithmetic architecture of the **existing** Nesterenko
criterion.  A logarithmic/generalized-power-series version with arithmetic
coefficient control would be a genuinely new theorem.

## 6. Search for a ready-made simultaneous value theorem

The currently available theorems found in the modular and theta
literature have one of the following forms:

* Nesterenko controls at least three among \(q,P(q),Q(q),R(q)\);
* later quasi-modular-value theorems transfer independence among modular
  or quasi-modular values with algebraic Fourier coefficients;
* theta-constant theorems compare \(\tau\) with \(n\tau\), or more
  generally rational modular transforms, through modular equations.

None of these statements simultaneously controls

\[
                 \log q,\qquad q^\alpha,\qquad
                 P(q),Q(q),R(q)                            \tag{6.1}

\]

at an algebraic \(q\) for algebraic irrational \(\alpha\).  In particular,
the theta theorems do not permit replacing their integer \(n\) by an
algebraic irrational \(\alpha\).  This literature audit is evidence that
there is no ready-made bridge among the cited results; it is not a claim
that an uncatalogued theorem cannot exist.

## 7. Exact new input that would make the route work

The cleanest sufficient theorem would be an arithmetic independence
estimate for the enlarged integral curve implying

\[
 \operatorname {trdeg}_{\overline{\mathbf Q}}
 \overline{\mathbf Q}\bigl(
   \log b,b^\alpha,P(b),Q(b),R(b)\bigr)\ge5.               \tag{7.1}

\]

Since (4.2) already contributes three, (7.1) would force the required two
new independent directions.  A slightly weaker relative statement that
the extension in (4.4) has transcendence degree two would suffice.

To prove such a statement by Nesterenko's route one would need all of:

1. a multiplicity estimate for logarithmic and irrational-power germs on
   the universal cover of the punctured disc;
2. a replacement for cusp Taylor arithmetic that controls denominators
   and heights despite the non-Puiseux exponent and logarithm;
3. an algebraic-independence criterion whose small-value polynomials retain
   the two new directions rather than spending all transcendence degree on
   \(P,Q,R\).

No cited theorem provides these ingredients.  Therefore the
algebraic-nome reformulation is presently a well-defined research program,
not a completion of the anchored Schanuel case.

## 8. Primary references used in this audit

* Yu. V. Nesterenko, *Modular Functions and Transcendence Questions*,
  Sbornik: Mathematics 187 (1996), 1319--1348,
  https://www.mathnet.ru/links/14cb2e3131de83d7fbb9a1cd521d43f3/sm158_eng.pdf.
* E. Zorin, *Multiplicity Estimate for Solutions of Extended Ramanujan's
  System*, Journal de Theorie des Nombres de Bordeaux 24 (2012), 773--781,
  https://www.numdam.org/articles/10.5802/jtnb.823/.
* T. J. Fonseca, *Algebraic Independence for Values of Integral Curves*,
  Algebra & Number Theory 13 (2019), 643--694,
  https://doi.org/10.2140/ant.2019.13.643.
* C. Elsner and Y. Tachiya, *Algebraic Independence Results for Values of
  Theta-Constants, II*, Functiones et Approximatio 57 (2017), 185--201,
  https://arxiv.org/abs/1603.04528.
* C. Elsner and Y. Tachiya, *Algebraic Independence Results for Values of
  Jacobi Theta-Constants*, Monatshefte fuer Mathematik 187 (2018), 431--437,
  https://arxiv.org/abs/1609.03660.
