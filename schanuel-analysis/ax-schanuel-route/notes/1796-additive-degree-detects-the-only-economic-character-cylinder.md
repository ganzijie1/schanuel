# Note 1796. Additive degree detects the only economic character cylinder

## 1. Scope and conclusion

Let \(k\) be an algebraically closed field of characteristic zero, let
\(X=(X_1,\ldots,X_m)\) be additive coordinates, and let
\(Y=(Y_1,\ldots,Y_n)\) be toric coordinates. For an integer \(q\geq1\),
write

\[
 [q](X,Y)=(qX,Y^q).                                      \tag{1.1}
\]

Note 1792 leaves one economic toric case: a rank-one character equation.
This note audits whether its additive coefficients can also remain
economic. The clean irreducible input is

\[
 V:\quad N(X)-D(X)Y^u=0,                                \tag{1.2}
\]

where \(N,D\in k[X]\setminus\{0\}\) are coprime and
\(u\in\mathbf Z^n\) is primitive. Equivalently,
\(Y^u=C(X)\), where \(C=N/D\in k(X)^*\) is in reduced form.

The reduced image equation is exactly

\[
 H_q(Z,W)=N(Z/q)^q-D(Z/q)^qW^u=0.                       \tag{1.3}
\]

Consequently

\[
 \deg_Z H_q=q\max(\deg N,\deg D).                       \tag{1.4}
\]

There is no hidden cancellation in (1.4). Thus fixed toric Newton width
does not give fixed full complexity: unless \(C\) is constant, additive
degree grows linearly.

Over \(\overline{\mathbf Q}\), add absolute logarithmic projective
coefficient height to the complexity ledger. If \(C=c\) is constant, then

\[
 H_q=W^u-c^q,qquad h(H_q)=q h(c).                       \tag{1.5}
\]

Hence toric width, additive degree, and coefficient height are all bounded
along unbounded integers \(q\) if and only if the graph component is the
torsion character cylinder

\[
                 \mathbf A^m\times\{Y^u=c\},
                 \qquad c\in\mu_\infty.                \tag{1.6}
\]

This theorem is for the primitive irreducible graph component. Common
polynomial content and nonprimitive characters require the componentwise
qualifications in Sections 5 and 6.

## 2. Exact reduced image equation

If \((X,Y)\in V\), put \((Z,W)=(qX,Y^q)\). Then

\[
 W^u=(Y^u)^q=C(X)^q=C(Z/q)^q,                           \tag{2.1}
\]

which gives (1.3).

Conversely, suppose \((Z,W)\) satisfies (1.3) away from the harmless
closure boundary. Choose \(Y_0\) with \(Y_0^q=W\). Equation (2.1) says

\[
 \left({Y_0^u\over C(Z/q)}\right)^q=1.                 \tag{2.2}
\]

Because \(u\) is primitive, the map

\[
 \mu_q^n\longrightarrow\mu_q,qquad \zeta\longmapsto\zeta^u
                                                                  \tag{2.3}
\]

is surjective. Multiplying \(Y_0\) by a suitable \(q\)-torsion point
makes \(Y_0^u=C(Z/q)\). Thus every point of (1.3) has a preimage in the
closure of \(V\).

The polynomial (1.3) is irreducible. A unimodular change of torus
coordinates sends \(Y^u\) to one coordinate \(T\). Over \(k(Z)\), (1.3)
is linear in \(T\); coprimality of \(N(Z/q)^q\) and \(D(Z/q)^q\), followed
by Gauss's lemma, proves irreducibility in
\(k[Z,W_1^{\pm1},\ldots,W_n^{\pm1}]\). Therefore (1.3), not merely its
radical or a raw norm power, is the reduced image equation.

## 3. Exact additive degree and absence of cancellation

Let

\[
                     d=\max(\deg N,\deg D).             \tag{3.1}
\]

Linear substitution by \(Z/q\) preserves total degree, and taking the
\(q\)-th power multiplies it by \(q\). The two coefficient blocks in
(1.3) multiply distinct toric monomials, \(1\) and \(W^u\), so their
highest additive terms cannot cancel each other. Within either block, the
top homogeneous form is simply the \(q\)-th power of a nonzero top form.
Hence (1.4) is exact.

Nor can numerator and denominator cancel after the power. Substitution is
an automorphism of \(k[Z]\), so

\[
 \gcd(N(Z/q)^q,D(Z/q)^q)=1.                             \tag{3.2}
\]

Any other irreducible Laurent equation of the same image is an associate
of \(H_q\); its only units are a scalar times a toric monomial. Such a unit
does not change additive degree. Therefore bounded additive degree along
an unbounded set of \(q\)'s is equivalent to \(d=0\), hence to \(C\) being
constant.

## 4. Coefficient height: an upper bound, not a universal lower bound

Assume now that \(N,D\in\overline{\mathbf Q}[X]\), and let
\(h([N:D])\) denote the projective height of their combined coefficient
vector. If \(S\) bounds the total number of their monomials, the elementary
multinomial estimate gives

\[
 h(H_q)
 \le q\bigl(h([N:D])+d\log q+\log S\bigr)+O(1).         \tag{4.1}
\]

Thus the general safe upper scale is \(O(q\log q)\). There is no uniform
positive lower bound of this size:

* for \(C=X\), a primitive integral equation is
  \(Z^q-q^qW^u\), of height \(q\log q\);
* for \(C=X_1/X_2\), it is
  \(Z_1^q-Z_2^qW^u\), whose coefficient height is zero.

The additive degree is \(q\) in both examples. This is why the correct
bounded-complexity theorem must retain additive degree rather than trying
to infer growth from coefficient height alone.

When \(C=c\) is constant, (1.5) is exact. Kronecker's theorem gives

\[
 h(c)=0\quad\Longleftrightarrow\quad c\in\mu_\infty.    \tag{4.2}
\]

Equations (1.4), (1.5), and (4.2) prove the full-complexity classification
stated in Section 1.

## 5. Polynomial content is a separate fixed component

Suppose the displayed polynomial input is

\[
 A(X)-B(X)Y^u,qquad A=GN,quad B=GD,                   \tag{5.1}
\]

with \(\gcd(N,D)=1\). Its reduced zero set is the union of

\[
 \{G=0\}\times\mathbf G_m^n
 \quad\text{and}\quad
 \{N-DY^u=0\}.                                        \tag{5.2}
\]

The first component maps to
\(\{G(Z/q)=0\}\times\mathbf G_m^n\); its degree is fixed because additive
scaling is an automorphism. The second component has equation (1.3) and
cannot be cancelled by the first. Thus common content must be removed
before discussing the graph ratio \(A/B\). For a reducible input, bounded
full complexity means: fixed additive vertical components, together with
torsion character cylinders. It does not mean that the whole reduced set
must be one cylinder.

For rational functions \(A,B\), one must first reduce the ratio
\(C=A/B=N/D\) in \(k(X)^*\). Clearing the denominators of \(A\) and \(B\)
separately can introduce spurious pole components. The closure of the graph
is governed by the coprime pair \((N,D)\), and Sections 2--4 then apply
without change.

## 6. Nonprimitive characters shrink, but do not remove, additive growth

Let \(v\in\mathbf Z^n\) be primitive and consider one irreducible Kummer
component

\[
                         Y^{dv}=R(X),                  \tag{6.1}
\]

where \(d\ge1\) is fixed and the right side is reduced and has the
power-freeness needed for irreducibility. Put \(g=\gcd(d,q)\). The scalar
monomial parametrization gives the reduced image equation

\[
 W^{(d/g)v}=R(Z/q)^{q/g}.                              \tag{6.2}
\]

Indeed the image of \(s\mapsto(s^d,s^q)\) in \(\mathbf G_m^2\) is cut
out by \(b^{d/g}=a^{q/g}\), and primitivity of \(v\) supplies the same
torsion adjustment as (2.3). Since a finite image of an irreducible variety
is irreducible, (6.2) is the reduced component equation.

If \(R=N/D\) is nonconstant, its additive degree is

\[
 {q\over g}\max(\deg N,\deg D)
 \ge {q\over d}\max(\deg N,\deg D),                   \tag{6.3}
\]

so it still grows linearly. The factor \(g\) records a genuine reduction
of the toric exponent and of the raw power; it cannot make a nonconstant
additive ratio uniformly economic. Factoring a general
\(Y^u-C(X)\) into irreducible Kummer components before applying (6.2) is
essential. Applying (1.3) blindly to nonprimitive \(u\) can produce a
reducible power containing more than the actual image component.

## 7. Exact bounded-complexity statement

For a primitive irreducible graph (1.2) over
\(\overline{\mathbf Q}\), define its image complexity to include

1. toric Newton widths;
2. additive total degree;
3. absolute projective coefficient height.

All three are measured in the fixed ambient coordinates \((Z,W)\).
Allowing a new \(q\)-dependent coordinate rescaling would change the
question and would not produce one fixed arithmetic envelope.

Then the following are equivalent for any unbounded set of positive
integers \(q\):

1. the reduced equations of \([q]V\) have uniformly bounded full
   complexity;
2. \(C=N/D\) is a root of unity;
3. \(V\) is a torsion translate of the character cylinder
   \(\mathbf A^m\times\{Y^u=1\}\).

Without coefficient height, replace “root of unity” by “nonzero algebraic
constant.” Without additive degree, the implication fails: every
nonconstant rank-one graph keeps the same two toric monomials. Thus the
economic exception left by Note 1792 disappears exactly when the additive
and arithmetic parts of complexity are restored, except for the expected
torsion character cylinder.

## 8. Reproducibility

Run

    python tools/check-additive-character-image-growth.py

The checker verifies the primitive resultant, exact additive degree and
coprimality in sample families, the two opposite coefficient-height
examples, the constant torsion ledger, and the nonprimitive resultant
power whose squarefree factor is (6.2).
