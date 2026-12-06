# Note 1845. G6 needs a constant rational log-conormal, not merely defect one

## 1. Verdict

Continue in the algebraic-projective-direction branch

\[
 a=\lambda\alpha,\qquad
 \alpha\in\overline{\mathbf Q}^{\,n},\qquad
 b=e^a,                                                   \tag{1.1}
\]

with the coordinates of \(\alpha\) rationally independent.  The G6 target
is

\[
 \Lambda_{\rm alg}(b):=
 \{m\in\mathbf Z^n:b^m\in\overline{\mathbf Q}^{\,*}\}
 \ne0.                                                    \tag{1.2}
\]

Notes 1611 and 1614 prove only

\[
 \operatorname {rank}_{\mathbf Z}\Lambda_{\rm alg}(b)\le1. \tag{1.3}
\]

The inequality (1.3) must not be read as existence.  The rank may be
zero.

The additional conditions proposed after Note 1727 still do not supply a
lower bound.  There is a three-variable partial-exponential model which
simultaneously has:

1. algebraic projective direction and an essential minimal defect-one
   circuit;
2. a square exponential-polynomial system over \(\mathbf Q\) with a simple
   zero;
3. a fixed toric closure over \(\mathbf Q\), trivial torus stabilizer, and
   nonconstant logarithmic Gauss map;
4. an isolated radial intersection;
5. an invertible local Jacobian, hence a trivial local Fitting-cokernel
   tower;
6. no nonzero algebraic character at all.

This is not a counterexample for the classical complex exponential.  It
is a strict counterexample to deriving G6 from essentiality, simplicity,
ordinary toric geometry, coefficient norms, monodromy of the algebraic
direction, or unmarked Fitting ranks alone.

There is a clean positive theorem.  G6 follows if the logarithmic
conormal spaces of the toric closure contain one **common nonzero rational
vector**.  Neither defect one nor rank-one conormal fibres produces such a
constant rational vector.

## 2. The exact positive log-Gauss theorem

Let \(B\subset\mathbf G_m^n\) be an irreducible variety over
\(\overline{\mathbf Q}\).  At a smooth point \(y\), translate its tangent
space to the identity and write it as

\[
 T_y^{\log}B\subset\overline{\mathbf Q}(B)^{\,n}.       \tag{2.1}
\]

### Theorem 2.1 -- constant rational conormal criterion

If there exists \(0\ne m\in\mathbf Q^n\) such that

\[
 m\cdot v=0
 \quad\text{for every }v\in T_y^{\log}B                \tag{2.2}
\]

at the generic smooth point, then after clearing denominators,

\[
 Y^m=c\quad\text{on }B,\qquad
 c\in\overline{\mathbf Q}^{\,*}.                       \tag{2.3}
\]

### Proof

The logarithmic differential of the character \(Y^m\) is

\[
 d\log(Y^m)=\sum_i m_i\,d\log Y_i.                     \tag{2.4}
\]

Condition (2.2) says that (2.4) vanishes in
\(\Omega^1_{\overline{\mathbf Q}(B)/\overline{\mathbf Q}}\).  In
characteristic zero, an element of a finitely generated function field
with zero differential is algebraic over the constant field.  Because
\(\overline{\mathbf Q}\) is algebraically closed and \(B\) is integral,
that element lies in \(\overline{\mathbf Q}\).  This proves (2.3).
It is nonzero because a torus character is an invertible regular function
at the generic point.
\(\square\)

Equivalently, G6 follows from a monodromy-invariant rational vector in the
common logarithmic conormal.  A finite orbit of moving conormal lines is
not enough: taking its norm produces a symmetric tensor or a higher-degree
equation, not a fixed linear character.

The theorem identifies the exact missing object.  Knowing only

\[
 \dim (T_y^{\log}B)^\perp\ge1                         \tag{2.5}
\]

over the function field says that a conormal direction exists at each
point.  It does not say that these directions have a common vector in
\(\mathbf Q^n\).

## 3. Strengthened essential countermodel

Let \(\theta>0\) satisfy

\[
 \theta^3=2,                                           \tag{3.1}
\]

and choose positive real numbers \(\lambda,t\) algebraically independent
over \(\overline{\mathbf Q}\).  Put

\[
 \alpha=(1,\theta,\theta^2),\qquad
 a=\lambda\alpha,\qquad
 b=(t,t+1,t+2).                                        \tag{3.2}
\]

On

\[
 D=\mathbf Q\lambda+\mathbf Q\theta\lambda
   +\mathbf Q\theta^2\lambda                          \tag{3.3}
\]

define a partial exponential homomorphism, using positive real rational
powers, by

\[
 E((q_1+q_2\theta+q_3\theta^2)\lambda)
 =t^{q_1}(t+1)^{q_2}(t+2)^{q_3}.                       \tag{3.4}
\]

The basis \(1,\theta,\theta^2\) makes the representation unique.  The
divisors at \(t=0,-1,-2\) show that the three factors on the right are
multiplicatively independent, so (3.4) is a well-defined partial
exponential structure and

\[
 E(a_i)=b_i.                                           \tag{3.5}
\]

The field of the full point is

\[
 \overline{\mathbf Q}(a,b)=
 \overline{\mathbf Q}(\lambda,t),\qquad
 \operatorname {trdeg}=2=3-1.                         \tag{3.6}
\]

For every proper integer frame of rank \(k=1,2\), a nonzero additive
coordinate generates \(\lambda\), while every nonzero character of \(b\)
is a nonconstant rational function of \(t\).  Hence its field has
transcendence degree two.  The predimension ledger is therefore

\[
 \delta(1)=1,\qquad\delta(2)=0,\qquad\delta(3)=-1.      \tag{3.7}
\]

Thus every proper rational frame is nonnegative and the full tuple is an
essential minimal negative circuit.

## 4. A rational square system with a simple zero

Consider the three Laurent-polynomial equations

\[
\begin{aligned}
 P_1&=X_2^3-2X_1^3,\\
 P_2&=X_1X_3-X_2^2,\\
 P_3&=Y_2-Y_1-1.
\end{aligned}                                         \tag{4.1}
\]

They have coefficients in \(\mathbf Q\) and vanish at \((a,b)\).  Their
exponential Jacobian

\[
 J_{ij}=\frac{\partial P_i}{\partial X_j}
       +Y_j\frac{\partial P_i}{\partial Y_j}           \tag{4.2}
\]

specializes to

\[
 J(a,b)=
 \begin{pmatrix}
 -6\lambda^2&3\theta^2\lambda^2&0\\
 \theta^2\lambda&-2\theta\lambda&\lambda\\
 -t&t+1&0
 \end{pmatrix}.                                       \tag{4.3}
\]

Its determinant is

\[
 \det J(a,b)=
 3\lambda^3\bigl(2(t+1)-\theta^2t\bigr)\ne0.          \tag{4.4}
\]

Indeed, vanishing would make \(t=-2/(2-\theta^2)\) algebraic.  Hence the
essential countermodel is also a simple zero of a square rational system.

The local graph intersection is a reduced point.  Its Jacobian cokernel
over \(\overline{\mathbf Q}(\lambda,t,\theta)\) is zero, so all ordinary
local Fitting obstructions are units.  Simplicity and local Fitting
saturation therefore do not produce a global toric character; they encode
isolation, not binomiality.

Simplicity also points against radial propagation.  If
\(\Phi(q)=P(qa,E(qa))\), then

\[
 \Phi'(1)=J(a,b)a\ne0,                                 \tag{4.5}
\]

because \(J(a,b)\) is invertible and \(a\ne0\).  The original equations
isolate the anchored radial point.

## 5. Toric closure, stabilizer, and logarithmic Gauss map

The toric closure of \(b\) is the rational curve

\[
 C:\quad Y_2-Y_1=1,\qquad Y_3-Y_1=2,                  \tag{5.1}
\]

parametrized by \(u\mapsto(u,u+1,u+2)\).  Its characters are

\[
 f_m(u)=u^{m_1}(u+1)^{m_2}(u+2)^{m_3}.                \tag{5.2}
\]

If \(f_m\) is constant, its valuations at \(0,-1,-2\) give

\[
 m_1=m_2=m_3=0.                                       \tag{5.3}
\]

Since \(t\) is transcendental, an algebraic value \(f_m(t)\) would force
the nonconstant rational function \(f_m\) to have a transcendental input
algebraic over an algebraic output.  Thus

\[
 \Lambda_{\rm alg}(b)=0.                              \tag{5.4}
\]

The torus stabilizer of \(C\) is trivial.  If
\((g_1u,g_2(u+1),g_3(u+2))\) again has the form
\((v,v+1,v+2)\), coefficient comparison gives

\[
 g_1=g_2=g_3=1.                                       \tag{5.5}
\]

The logarithmic tangent vector is

\[
 v(u)=\left(\frac1u,\frac1{u+1},\frac1{u+2}\right).  \tag{5.6}
\]

A constant conormal \(m\) would give the polynomial identity

\[
 m_1(u+1)(u+2)+m_2u(u+2)+m_3u(u+1)=0.                \tag{5.7}
\]

Its constant, linear, and quadratic coefficients force \(m=0\).  Thus
every individual conormal fibre has dimension two, but their common
rational kernel is zero.  This is the precise failure of replacing
Theorem 2.1 by a rank statement.

## 6. Why norms and direction monodromy do not help this model

The algebraic direction is already presented over \(\mathbf Q\) by

\[
 X_2^3=2X_1^3,\qquad X_1X_3=X_2^2.                    \tag{6.1}
\]

Its three projective branches are permuted by the conjugates of
\(\theta\).  Taking coefficient-field norms therefore adds no arithmetic
information: equations (4.1), (5.1), and (6.1) are rational already.

More importantly, this monodromy acts on the additive-direction branches;
it does not turn the moving logarithmic conormals of \(C\) into a constant
integer vector.  A product over the branches can produce a rational
higher-degree equation, just as in Note 1623, but Theorem 2.1 requires a
linear character.  If a norm did produce a binomial \(Y^m-c\) on \(C\),
the divisor argument (5.2)--(5.3) would force \(m=0\).

Thus coefficient descent is not character selection.  A valid monodromy
argument must prove that the invariant part of the ambient character
lattice meets the common conormal nontrivially; finite monodromy by itself
does not do this.

## 7. Unmarked Fitting towers cannot select a constant character

There is a two-column linear model of the remaining issue.  Over
\(\mathbf Q(t)\), compare

\[
 G_0=\begin{pmatrix}1&0\end{pmatrix},\qquad
 G_t=\begin{pmatrix}1&t\end{pmatrix}.                 \tag{7.1}
\]

Both have rank one, unit maximal-minor ideal, and identical Fitting rank
data.  But

\[
 \ker G_0=\mathbf Q(t)(0,1),\qquad
 \ker G_t=\mathbf Q(t)(-t,1).                         \tag{7.2}
\]

The first kernel contains a nonzero constant integral vector.  The second
does not: the polynomial identity \(a+tb=0\), with \(a,b\in\mathbf Q\),
forces \(a=b=0\).

Therefore Fitting ideals can certify the dimension and torsion of a
conormal module but cannot decide whether its generic kernel meets the
fixed lattice \(\mathbf Z^n\).  A target-marked Fitting tower whose target
is a specified constant character can test that character, as in Note
1843.  It cannot create a character target when none has been selected.

This is exactly analogous to the G6 quantifier:

\[
 \operatorname {rank}_{\mathbf Q(t)}\ker G_t=1
 \quad\not\Longrightarrow\quad
 \ker G_t\cap\mathbf Z^2\ne0.                         \tag{7.3}
\]

## 8. Consequence for the full main chain

The strengthened audited implication is

\[
\begin{array}{c}
\text{algebraic projective direction}\\
+\ \text{essential minimal defect one}\\
+\ \text{simple rational exponential zero}\\
+\ \text{trivial stabilizer / isolated radial point}\\
+\ \text{unmarked local Fitting saturation}
\end{array}
\quad\not\Longrightarrow\quad
\Lambda_{\rm alg}(b)\ne0                              \tag{8.1}
\]

as a formal algebraic-geometric implication.  The countermodel proves
(8.1) in a partial exponential field.

For the classical complex exponential, the remaining assertion is still
the ACE/G6 theorem of Note 1727.  A successful proof must use arithmetic
specific to the selected analytic exponential values.  The cleanest
geometric interface for such new arithmetic is now Theorem 2.1:

\[
 \boxed{\text{produce one nonzero constant rational vector in the
 common logarithmic conormal.}}                        \tag{8.2}
\]

Possible norm, monodromy, or Fitting constructions should be judged by
whether they actually output that vector.  Producing a rank bound, a
moving conormal line, a symmetric norm equation, or a unit Fitting ideal
does not meet (8.2).

## 9. Reproducibility

Run

```text
python tools/check-note1845-g6-simple-essential-countermodel.py
```

The checker verifies the rational square system and its exact exponential
Jacobian determinant, the defect ledger, absence of characters in a
finite regression box backed by the divisor proof, trivial stabilizer,
the zero common log-conormal, and the minimal Fitting-rank selection
counterexample.
