# Punctured exponential extensions add new periods, not orbit relations

## 1. The remaining candidate from note 312

Let \(K=\overline{\mathbb Q}\), let \(S\subset K\) be finite, and put

\[
U=\mathbb A^1_K\setminus S,\qquad
R=K[z,(z-s)^{-1}:s\in S].
\]

For \(c\in K\), denote by \(E_c\) the rank-one connection whose de Rham
differential on coefficients is

\[
T_c=D+c,\qquad T_c(q)=q'+cq.
\]

Note 312 proved that all extensions of constant exponential modules split
when \(S\) is empty.  We now classify exactly what fixed algebraic punctures
add and test whether those new classes can propagate a selected common zero
through its coefficient-Galois orbit.

## 2. Complete Ext calculation

**THEOREM 1 (punctured exponential cohomology).**  For every \(c\in K\),

\[
H^1_{\mathrm{dR}}(U,E_c)
\simeq R\,dz/T_c(R)\,dz
\]

has dimension \(|S|\).  The classes

\[
\omega_s=\frac{dz}{z-s},\qquad s\in S,
\]

form a basis.

**Proof: spanning.**  Write a rational coefficient in partial fractions.
The polynomial part lies in \(T_c(K[z])\): for \(c=0\), integrate it; for
\(c\ne0\), the operator \(D+c\) is triangular and invertible on
polynomials.  For \(k\ge2\),

\[
T_c\bigl((z-s)^{-(k-1)}\bigr)
=-(k-1)(z-s)^{-k}+c(z-s)^{-(k-1)}.
\]

Descending induction on the pole order reduces every higher pole to a
simple pole.  Thus the \(\omega_s\) span.

**Proof: independence.**  Suppose

\[
\sum_{s\in S}\frac{A_s}{z-s}=q'+cq
\]

for some \(q\in R\).  If \(q\) has a pole of order \(k\ge1\) at \(s\),
then \(q'\) has a nonzero pole of order \(k+1\), which cannot be cancelled
by \(cq\) or by the simple-pole left side.  Hence \(q\) has no finite pole
and is a polynomial.  The right side is then polynomial, so every
\(A_s=0\).  \(\square\)

For exponential modules \(E_\lambda,E_\mu\), this gives

\[
\operatorname{Ext}^1_\nabla(E_\lambda,E_\mu)
\simeq\bigoplus_{s\in S}K\left[\frac{dz}{z-s}\right],
\]

with \(c=\lambda-\mu\), up to the harmless sign convention for the
connection.

## 3. Explicit horizontal solutions and jumps

Consider the triangular system

\[
u'=\lambda u,\qquad
v'=\mu v+r(z)u.
\]

Writing \(u=u_0e^{\lambda z}\) and \(w=e^{-\mu z}v\) gives

\[
w'=u_0r(z)e^{cz},\qquad c=\lambda-\mu.
\]

A gauge change \(v\mapsto v+q(z)u\) changes \(r\) by \(T_c(q)\).  Therefore
Theorem 1 is exactly the classification of such extensions.

After rational gauge reduction, write

\[
r(z)=\sum_{s\in S}\frac{A_s}{z-s}.
\]

A horizontal lift contains the primitives

\[
I_{c,s}(z)=\int^z\frac{e^{ct}}{t-s}\,dt.
\]

Analytic continuation once around \(s\) gives

\[
\Delta_s I_{c,s}=2\pi i\,e^{cs}.
\]

Thus the extension is nonsplit precisely when at least one \(A_s\ne0\);
in that case its horizontal solutions contain exponential-integral values
and its unipotent monodromy has off-diagonal entry
\(2\pi i A_s e^{cs}\).

When \(c,s,A_s\) are algebraic, these jumps form a coherent arithmetic
Galois orbit.  But they depend only on the fixed connection data, not on
the unknown common zero \(\alpha\).

## 4. The split-or-new-period dichotomy

**THEOREM 2 (purity dichotomy).**  For the triangular system above,
exactly one of the following occurs.

1. Every \(A_s=0\).  Then \(r=T_c(q)\) for a rational \(q\), the extension
   splits algebraically, and it adds no monodromy or Stokes information.
2. Some \(A_s\ne0\).  Then no rational gauge splits the system, and every
   horizontal splitting introduces at least one new primitive
   \(I_{c,s}\), with nonzero monodromy jump.

This is just Theorem 1 translated into connection language, but it closes
an important loophole: one cannot obtain nontrivial orbit coupling by a
rational gauge inside the original split connection.  A nonsplit
connection enlarges its horizontal solution sheaf by new primitive
functions.

## 5. Why a common zero supplies only a critical point

Let

\[
f(z)=\sum_j b_j e^{\lambda_jz}
\]

be a chosen horizontal linear form in a split exponential system.  Any
fixed algebraic triangular extension built from this section has a new
coordinate of the form

\[
F(z)=F(z_0)+\int_{z_0}^z r(t)f(t)\,dt
\]

with \(r\in K(U)\).  If \(f(\alpha)=0\), then

\[
F'(\alpha)=r(\alpha)f(\alpha)=0,
\]

provided \(\alpha\notin S\).  The zero makes \(F\) critical; it does not
determine \(F(\alpha)\).

To impose \(F(\alpha)=0\), one must choose

\[
F(z_0)=-\int_{z_0}^{\alpha}r(t)f(t)\,dt.
\]

This normalization constant depends on the selected point \(\alpha\) and
is an exponential-integral value.  The algebraic connection data do not
show that it lies in \(K\).  Adjoining it as an initial constant therefore
does not produce a de Rham--Betti framing defined from the original
algebraic input.  If the value happens to be algebraic, that is an
additional isolated-value assertion, not a formal consequence of
\(f(\alpha)=0\).  This is the punctured analogue of the lost normalization
in notes 298 and 310.

For two coprime exponential polynomials \(f,g\) with
\(f(\alpha)=g(\alpha)=0\), two such extensions give two primitives with a
simultaneous critical point.  Functional Ax--Schanuel permits an isolated
simultaneous critical point; it supplies no positive-dimensional atypical
component and no relation among the primitive values.

## 6. Why fixed jumps do not transmit the zero

The monodromy constants

\[
2\pi i A_s e^{(\lambda-\mu)s}
\]

are determined before \(\alpha\) is chosen.  Conjugating the connection
conjugates \(A_s,\lambda,\mu,s\) and hence the complete collection of
jumps.  In contrast, the condition \(f(\alpha)=0\) concerns one selected
horizontal vector at one ordinary point.  It does not change the
connection, its extension class, or any jump.

Consequently, a rational connection can have perfectly Galois-stable
Stokes/monodromy data while its selected horizontal solution has a zero in
only the identity coefficient block.  Arithmeticity of the connection is
therefore not arithmeticity of the evaluation condition.

## 7. Exact remaining escape

**BARRIER.**  Fixed algebraic punctures create nontrivial extensions, but
these extensions add new exponential-integral periods not constrained by
the original common-zero equations.  Centering those periods at the
unknown zero requires a transcendental normalization.  Hence fixed
rank-two triangular extensions do not provide the orbit-propagation lemma
required by note 311.

**TARGET (geometric zero divisor).**  A connection-based proof now needs a
geometric construction in which \(f(\alpha)=0\) is itself a monodromy,
collision, or boundary condition of an algebraic family, rather than the
vanishing of a chosen horizontal coordinate at an ordinary point.  The
family must be defined independently of \(\alpha\), and the resulting
special condition must occur in all coefficient-conjugate blocks.

This distinguishes the Bessel situation from the exponential-polynomial
one.  A Bessel zero belongs to an infinite canonically indexed spectral
divisor of a fixed differential equation.  A common zero of two coprime
constant-coefficient exponential polynomials has no known algebraic or
spectral moduli interpretation.  Constructing such an interpretation, not
merely adding punctures, is the remaining positive Stokes/spectral target.
