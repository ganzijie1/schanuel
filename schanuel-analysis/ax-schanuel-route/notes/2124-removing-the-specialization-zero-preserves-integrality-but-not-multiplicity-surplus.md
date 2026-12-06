# Note 2124. Removing the specialization zero preserves integrality but not multiplicity surplus

## 1. Exact division by the endpoint zero

Let

\[
 Q(z)=F(L_1(z),\ldots,L_n(z)),\qquad
 F\in\mathcal O_K[X_1,\ldots,X_n],                   \tag{1.1}
\]

and assume the hypothetical specialization relation

\[
 Q(1)=F(a_1,\ldots,a_n)=0.                           \tag{1.2}
\]

Define

\[
 R(z)={Q(z)\over z-1}=-{Q(z)\over1-z}.               \tag{1.3}
\]

As a germ at \(z=0\), this quotient always exists because \(1-z\) is a
unit.  Hypothesis (1.2) says additionally that its apparent pole at
\(z=1\) is removable.

Differentiating the geometric series gives the exact formula

\[
\boxed{
 R^{(k)}(0)=
 -k!\sum_{j=0}^k{Q^{(j)}(0)\over j!}.}               \tag{1.4}
\]

Thus every endpoint-divided jet is an integer triangular combination of
the original ordinary jets.

## 2. Rowwise algebraic integrality survives

Choose \(q\) such that \(q c_i\in\mathcal O_K\).  Note 2123 gives

\[
 q^jQ^{(j)}(0)\in\mathcal O_K.                       \tag{2.1}
\]

Multiplying (1.4) by \(q^k\) yields

\[
 q^kR^{(k)}(0)=
 -\sum_{j=0}^k{k!\over j!}q^{k-j}
 \bigl(q^jQ^{(j)}(0)\bigr)\in\mathcal O_K.           \tag{2.2}
\]

Therefore division by the exact specialization zero introduces no new
finite-place denominator:

\[
\boxed{q^kR^{(k)}(0)\in\mathcal O_K.}                \tag{2.3}
\]

This is the first honest two-point operation connecting the zero at
\(z=1\) to the integral jet packet at \(z=0\).

## 3. Why powers do not beat the zero estimate

The simplest amplification is

\[
 Q_m(z)=Q(z)^m.                                      \tag{3.1}
\]

It has order at least \(m\) at \(z=1\), while it is a polynomial of degree
at most \(md\) in the \(L_i\).  Note 2122 gives the capacity bound

\[
 \operatorname{ord}_{z=z_0}P(L(z))
 \le C_\beta(\deg P)^n.                              \tag{3.2}
\]

For \(Q_m\), this is

\[
 m\le C_\beta(md)^n.                                 \tag{3.3}
\]

When \(n\ge2\), the right side grows as \(m^n\); the imposed endpoint
multiplicity grows only linearly.  There is no multiplicity contradiction.
For \(n=1\), algebraic independence of one logarithm is already
Hermite--Lindemann.

Dividing first and taking powers,

\[
 R(z)^m={Q(z)^m\over(z-1)^m},                        \tag{3.4}
\]

only removes the known zero and retains a nonzero G-function.  Its
integrality is useful, but it creates no extra vanishing.

## 4. A generic algebraic path gives only a simple zero

At \(z=1\),

\[
 Q'(1)=\sum_iF_i(a){c_i\over\beta_i}.                \tag{4.1}
\]

The least-degree relation is smooth at \(a\), so \(\nabla F(a)\ne0\).
By replacing the straight algebraic paths \(1+c_i z\) with algebraic
Hermite-interpolation paths having prescribed algebraic endpoint
velocities, one can choose a velocity for which

\[
 Q'(1)\ne0.                                          \tag{4.2}
\]

Thus the relation naturally supplies one endpoint zero, not a hidden
high-order zero.  Forcing tangency of arbitrarily high order would require
velocities determined by the transcendental jet \(\nabla F(a)\), which
would lose the arithmetic G-function structure.

## 5. Consequence for the two-point determinant

The two-point construction has gained an exact integral operator:

\[
 Q\longmapsto{Q\over z-1}.                           \tag{5.1}
\]

But a proof cannot rely only on multiplicity amplification.  It must use
archimedean smallness across a family of Padé/Hermite forms, together with
the product-formula lower bound from Note 2123.  Equivalently, one needs a
determinant whose many rows share the endpoint relation without paying one
degree unit for every unit of endpoint multiplicity.

That is the precise remaining design problem.  Ordinary powers,
nonreduced endpoint thickenings, and repeated division saturate the wrong
side of the \(d^n\) multiplicity ledger.

Run: python tools/check-note2124-endpoint-division.py
