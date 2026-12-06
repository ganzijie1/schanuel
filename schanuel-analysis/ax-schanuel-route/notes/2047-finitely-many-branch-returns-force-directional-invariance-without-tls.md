# Note 2047. Finitely many branch returns force directional invariance without TLS

## 1. Setup

Let

\[
 a=(a_1,\ldots,a_n),\qquad e^{a_i}=\beta_i\in\overline{\mathbf Q}^{*},
 \qquad \tau=2\pi i,                                  \tag{1.1}
\]

and suppose that \(a_1,\ldots,a_n\) are linearly independent over
\(\mathbf Q\).  Choose a least-arity algebraic dependence and an
irreducible polynomial

\[
 F\in\overline{\mathbf Q}[X_1,\ldots,X_n],\qquad F(a)=0,
 \qquad
 \ker(\overline{\mathbf Q}[X]\to\overline{\mathbf Q}(a))=(F). \tag{1.2}
\]

Note 2036 proves that, under \(\mathrm {TLS}_{n-1}\), one nonzero branch
return already suffices.  Here is an unconditional finite substitute.  It
uses neither TLS nor any transcendence statement about \(\tau\) over
\(\overline{\mathbf Q}(a)\).

For \(0\ne k\in\mathbf Z^n\), put

\[
 D_k=\sum_i k_i{\partial\over\partial X_i},
 \qquad
 \delta_k(F)=\deg_T F(X+Tk).                           \tag{1.3}
\]

Thus \(\delta_k(F)\le\deg F\), and it is the largest \(r\) for which
\(D_k^rF\ne0\).

## 2. Finite branch-return theorem

### Theorem 2.1

If there are \(\delta_k(F)+1\) distinct integers
\(m_0,\ldots,m_{\delta_k(F)}\) such that

\[
 F(a+m_j\tau k)=0,                                    \tag{2.1}
\]

then

\[
                         D_kF=0.                       \tag{2.2}
\]

Consequently no least-arity counterexample can have this finite return
packet.

### Proof

Consider

\[
 g(T)=F(a+T\tau k)\in\overline{\mathbf Q}(a,\tau)[T]. \tag{2.3}
\]

Its degree is at most \(\delta_k(F)\).  The values (2.1) give more distinct
roots than its degree, hence \(g=0\).  Differentiating at zero gives

\[
                         \tau D_kF(a)=0,               \tag{2.4}
\]

so \(D_kF(a)=0\).  Because \(D_kF\) has algebraic coefficients, (1.2)
implies \(F\mid D_kF\).  But \(\deg D_kF<\deg F\) whenever \(D_kF\ne0\).
Therefore \(D_kF=0\).

After replacing \(k\) by its primitive direction, choose a unimodular
rational coordinate change carrying that direction to the last coordinate.
Equation (2.2) makes the transformed \(F\) independent of that coordinate.
The remaining \(n-1\) coordinates are rational linear combinations of the
\(a_i\), remain linearly independent, and exponentiate to algebraic
numbers.  They satisfy a nonzero algebraic relation, contradicting least
arity. \(\square\)

The safe uniform bound is \(\deg F+1\) branches.  The sharper bound
\(\delta_k(F)+1\) can be much smaller; for example a polynomial affine in
direction \(k\) needs only the selected branch and one further return.

There is also a useful first-order consequence.  In a least-arity
counterexample,

\[
 D_kF(a)\ne0\qquad(0\ne k\in\mathbf Q^n).             \tag{2.5}
\]

Otherwise clearing denominators and repeating the minimal-prime/degree-drop
argument would already give \(D_kF=0\) and the arity contradiction.  Hence
the conormal coordinates

\[
 F_1(a),\ldots,F_n(a)                                  \tag{2.6}
\]

are linearly independent over \(\mathbf Q\), and the automatic selected
root \(T=0\) of every nonzero rational branch line is simple.  Thus a theta
or osculation construction that raises the selected branch multiplicity
from one to two would already finish the least-counterexample case; the
larger \(\delta_k(F)+1\) budget is needed only when one produces additional
simple returns instead of tangency at the selected return.

## 3. Hermite multiplicity version

The theorem has an exact confluent form.  Let \(m_1,\ldots,m_s\) be
distinct integers and \(r_1,\ldots,r_s\ge1\).  Suppose

\[
 D_k^qF(a+m_j\tau k)=0
 \quad(1\le j\le s,\ 0\le q<r_j).                     \tag{3.1}
\]

Since

\[
 g^{(q)}(m_j)=\tau^qD_k^qF(a+m_j\tau k),              \tag{3.2}
\]

the point \(m_j\) is a root of \(g\) of multiplicity at least \(r_j\).
Therefore

\[
 \boxed{\sum_{j=1}^s r_j>\delta_k(F)
 \quad\Longrightarrow\quad D_kF=0.}                  \tag{3.3}
\]

This is the exact place where a multilevel theta lift, osculating
exceptional intersection, or Hermite determinant could help: distinct
returns and tangency multiplicities enter the same finite budget.  Merely
constructing a confluent Vandermonde identity is not enough; one must prove
the actual vanishings (3.1) for the selected \(F\).

## 4. Incidence-geometric formulation

For the return hypersurface of Note 2030,

\[
 J_{F,p}=\{t:F(a+\tau t)=0\},                          \tag{4.1}
\]

Theorem 2.1 asks only that one rational line \(\mathbf A^1k\) meet the
integral deck lattice inside \(J_{F,p}\) in more points than the restricted
degree:

\[
 \#\{m\in\mathbf Z:mk\in J_{F,p}\}>\delta_k(F).       \tag{4.2}
\]

Then the whole line lies in \(J_{F,p}\), and minimal-prime descent upgrades
line containment at the selected point to global directional invariance of
\(F\).  This is strictly more precise than asking vaguely for a
positive-dimensional component of (4.1): the component must contain a
rational deck direction and enough integral returns, counted with
multiplicity.

Ax--Schanuel still does not produce (4.2).  The universal varying incidence
has expected dimension, while the fixed fibre is defined over the period
field.  But the desired output is now finite and degree-sensitive.

## 5. Relation with the one-return TLS theorem

There are two complementary finite gates:

\[
 \mathrm {TLS}_{n-1}+\text{one nonzero return}
 \Longrightarrow D_kF=0                               \tag{5.1}
\]

by Note 2036, whereas

\[
 \delta_k(F)+1\text{ returns, counted with multiplicity}
 \Longrightarrow D_kF=0                               \tag{5.2}
\]

unconditionally.  The first gate spends transcendence to reduce the number
of returns; the second spends a finite interpolation packet and needs no
TLS.

Uniformly postulating the required return packet for every hypothetical
least counterexample would imply algebraic-logarithm Schanuel, so it is not
already supplied by known unlikely-intersection theory.  Nevertheless
(3.3) is a sharper target for theta/multiplicity constructions: they need
not create an infinite subgroup or a full branch orbit, only enough actual
zeros or osculations to exceed one directional degree.
