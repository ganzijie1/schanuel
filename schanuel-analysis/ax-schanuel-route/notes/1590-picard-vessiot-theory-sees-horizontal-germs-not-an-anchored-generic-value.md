# Note 1590. Picard--Vessiot theory sees horizontal germs, not an anchored generic value

Let \(k=\overline{\mathbf Q}\), let \(V/k\) be geometrically integral and
positive-dimensional, and put \(K=k(V)\). Write \(a,b\in K\), with
\(b\ne0\). At the selected complex point \(p\in V(\mathbf C)\), the
standard exponential anchor is

\[
                             b(p)=e^{a(p)}.                    \tag{0.1}
\]

Notes 1581--1583 and 1589 show that ordinary elimination does not promote
(0.1) to a function-field identity. This note tests whether differential
Galois theory can do so. It cannot: Picard--Vessiot theory detects a
horizontal *germ*, whereas (0.1) specifies only one zero-jet value.

## 1. The function-field differential module

Use the universal \(k\)-derivation
\[
                         d:K\longrightarrow\Omega^1_{K/k}.
\]
The rank-one connection
\[
                         \nabla=d-da                          \tag{1.1}
\]
has a formal horizontal generator \(z\) satisfying
\[
                         dz=z\,da.                            \tag{1.2}
\]
In an analytic realization one writes \(z=e^a\). The rational function
\(b\in K^\times\) is a horizontal generator precisely when
\[
                         db-b\,da=0,
       \qquad\text{equivalently}\qquad d\log b=da.             \tag{1.3}
\]
Equation (0.1) is only the assertion that the ratio \(b/z\) takes the value
one at one complex point. Its logarithmic derivative is still
\[
                         d\log(b/z)=d\log b-da,                \tag{1.4}
\]
which need not vanish.

## 2. The Picard--Vessiot group is maximally nontrivial

Choose a separating transcendence basis
\(t_1,\ldots,t_d\) of \(K/k\). The commuting derivations
\(\partial/\partial t_j\) extend uniquely through the finite separable
extension \(K/k(t_1,\ldots,t_d)\), still commute, have common constant field
\(k\), and form a \(K\)-basis of \(\operatorname{Der}_k(K)\).

**Proposition 2.1.** If \(a\in K\setminus k\), the multi-derivation
Picard--Vessiot group of
\[
              \partial_jz=z\,\partial_ja\qquad(1\le j\le d)   \tag{2.0}
\]
is \(\mathbf G_m\).

Indeed, a proper algebraic subgroup of \(\mathbf G_m\) is finite. It would
give an integer \(m>0\) and \(f\in K^\times\) such that
\(\partial_j\log f=m\,\partial_ja\) for every \(j\). Since these derivations
span \(\operatorname{Der}_k(K)\), this is equivalent to
\[
                          d\log f=m\,da.                       \tag{2.1}
\]
Take a normal projective model of \(K\) and a prime divisor \(D\) at which
the nonconstant rational function \(a\) has a pole of order \(r>0\). In a
uniformizer \(t\),
\[
 a=u t^{-r},\quad u\in\mathcal O_D^\times,
 \qquad da=-r u t^{-r-1}dt+\text{terms of order at least }-r.  \tag{2.2}
\]
Thus \(da\) has a pole of order \(r+1\ge2\). But if
\(f=t^qv\), with \(v\in\mathcal O_D^\times\), then
\[
                         d\log f=q\,dt/t+d\log v               \tag{2.3}
\]
has at most a simple pole. This contradicts (2.1). Consequently no power
of the horizontal generator descends to \(K\), and the group is all of
\(\mathbf G_m\). In particular, if \(a\) is nonconstant then no
\(b\in K^\times\) can satisfy (1.3).

For several coordinates, the same character argument says that the
Picard--Vessiot group of \(dz_i=z_i\,da_i\) is the subtorus of
\(\mathbf G_m^n\) whose character relations are exactly
\[
                 \sum_i m_i a_i\in k,
                 \qquad (m_1,\ldots,m_n)\in\mathbf Z^n.       \tag{2.4}
\]
Indeed, a putative character relation gives
\(d\log f=d(\sum_i m_i a_i)\), and the same pole argument forces
\(\sum_i m_i a_i\) to be constant. Hence rational independence of the
additive coordinates modulo constants gives the full torus.

## 3. A minimal generic-point no-go model

Let
\[
                         V=\mathbf A^2_{a,b},\qquad K=k(a,b).  \tag{3.1}
\]
The analytic exponential graph is Zariski dense in \(\mathbf A^2\), so one
can choose \(\alpha\in\mathbf C\) such that
\[
                         p=(\alpha,e^\alpha)                  \tag{3.2}
\]
is \(k\)-generic in \(V\). At this point (0.1) holds. Nevertheless
\[
 (db-b\,da)(\partial/\partial a)=-b,\qquad
 (db-b\,da)(\partial/\partial b)=1.                           \tag{3.3}
\]
Thus the function-field horizontal relation fails in both independent
directions. This is a counterexample only to the inference from a generic
anchored value to a function-field horizontal identity. The variety
\(V=\mathbf A^2\) is neither a minimal defect-one locus nor a Schanuel
counterexample.

The distinction persists after transporting derivations to
\(k(\alpha,e^\alpha)\subset\mathbf C\). Since the two coordinates are
algebraically independent, there is a \(k\)-derivation with
\[
                         \delta\alpha=1,\qquad
                         \delta(e^\alpha)=0.                  \tag{3.4}
\]
The numerical equality in (3.2) does not force
\(\delta(e^\alpha)=e^\alpha\delta\alpha\): ordinary field derivations do
not know the analytic exponential map. The exponential chain rule is
additional differential-exponential structure.

In local variables \(a=\alpha+x\), \(b=e^\alpha+y\), the ratio is
\[
 b e^{-a}=(1+y/e^\alpha)e^{-x}
          =1-x+y/e^\alpha+O((x,y)^2).                         \tag{3.5}
\]
It has anchored value one and a nonzero first jet.

## 4. Why Kolchin closure does not repair the loss

For commuting derivations \(\partial_1,\ldots,\partial_d\) spanning
\(\operatorname{Der}_k(K)\) generically, horizontality is the Kolchin-closed
system
\[
             \partial_j b=b\,\partial_j a
             \qquad(1\le j\le d).                             \tag{4.1}
\]
But a complex point is normally evaluated in \(\mathbf C\) with the zero
derivation, when all derivative equations become vacuous. If instead one
extends the function-field derivations to \(\mathbf C\), they need not obey
the analytic exponential chain rule, as (3.4) shows. Thus a Kolchin closure
of zero-jets cannot recover (4.1).

What would suffice is an all-order condition. Let
\[
 \widehat\iota_p:\mathcal O_{V,p}\longrightarrow
                  \mathbf C[[t_1,\ldots,t_d]]                 \tag{4.2}
\]
be a formally immersive parametrization. If
\[
               \widehat\iota_p(b)=
               \exp(\widehat\iota_p(a))                       \tag{4.3}
\]
as formal series, differentiation gives (4.1); injectivity at a generic
point then gives \(db=b\,da\) in \(K\). Proposition 2.1 shows that (4.3)
cannot occur when \(a\) is nonconstant.

One may impose (4.3) only along a lower-dimensional formal arc. That gives
horizontality for one tangent derivation, not for all of
\(\operatorname{Der}_k(K)\). To recover (1.3), anchored arcs must have
tangent directions spanning \(T_pV\); this is already a
positive-dimensional functional exponential relation.

## 5. Specialization and the exact conditional bridge

Picard--Vessiot specialization applies to differential models and
differential specializations: the map must commute with the chosen
derivations. Evaluation at the generic complex point \(p\) is an injective
field map \(K\hookrightarrow\mathbf C\), but with the zero derivation on
\(\mathbf C\) it is not a differential map. Extended derivations on
\(\mathbf C\) do not help unless one separately requires the exponential
chain rule at the selected values.

**Differential-anchor bridge.** Suppose there are \(d=\dim V\) commuting
derivations on a differential target \(F\), a differential embedding
\(\sigma:K\hookrightarrow F\), and an exponential map on \(F\) satisfying
\[
 \partial_j\exp(x)=\exp(x)\partial_jx,\qquad
 \sigma(b)=\exp(\sigma(a)),                                  \tag{5.1}
\]
such that the restrictions of the \(\partial_j\) span
\(\operatorname{Der}_k(K)\) at the generic point. Then
\[
                         db=b\,da\qquad\text{in }K.            \tag{5.2}
\]
The proof follows by differentiating (5.1). Without either the chain rule
or spanning, the no-go model in Section 3 applies.

For nonconstant \(a\), Proposition 2.1 makes (5.2) impossible. Hence this
bridge is a sharp diagnostic, not a route that can hold on the entire
positive-dimensional minimal locus. A useful construction would instead
have to produce a controlled lower-dimensional differential cycle and
derive arithmetic information before extending it to all tangent
directions.

## 6. Verdict

Picard--Vessiot theory contributes a clean obstruction and a typing rule:

- a generic complex anchored point is an injective algebraic evaluation,
  not a differential specialization;
- Kolchin equations encode horizontal jets, not zero-jet values;
- for nonconstant \(a\), the connection \(d-da\) has full
  \(\mathbf G_m\) Galois group by a divisorial pole-order argument;
- only an all-order anchored germ, or enough anchored arcs to span the
  tangent space, promotes the anchor to \(K\), and that promotion is already
  the missing functional-transcendence statement.

Thus differential Galois specialization cannot replace the arithmetic
anchor-realization interface. Any proposed interface must specify where
its derivations live, why specialization commutes with them, and why the
analytic exponential chain rule survives.

The checker tools/check-pv-anchor-specialization-no-go.py verifies the
generic-point residual, the nonhorizontal first jet of the anchored ratio,
and the pole-order mismatch underlying Proposition 2.1.
