# Note 1623. The conjugate-power product descends only to a transcendental symmetric field

## 1. Setup and conclusion

Fix

\[
 \lambda=\log\beta\ne0,qquad
 \beta\in\overline{\mathbf Q}^{\times}\setminus\{1\},
 \qquad \alpha\in\overline{\mathbf Q}\setminus\mathbf Q,
 \qquad \theta=e^{\alpha\lambda}.                       \tag{1.1}
\]

Let \(\alpha_1=\alpha,\ldots,\alpha_d\) be the distinct
\(\mathbf Q\)-conjugates of \(\alpha\), and put

\[
 \theta_i=e^{\alpha_i\lambda}.                         \tag{1.2}
\]

We test whether this packet can turn the function-field resultant
\(R(\theta)\) of Note 1620 into an element of a fixed number field.

The answer is negative in general.  The full product of the \(\theta_i\) is
algebraic, but the other symmetric functions need not be.  Moreover, a
relation at \((\lambda,\theta)\) does not propagate under embeddings of
\(\alpha\), because field embeddings do not commute with the analytic
exponential.  In degree two there is a useful reciprocal involution, but its
fixed field remains transcendental.  A polynomial involutive norm is
constant only in the monomial case.

These are interface statements, not a proof of Gel'fond's or Schanuel's
conjecture.

## 2. The trace gives only one symmetric coefficient

The exact product is

\[
 \prod_{i=1}^d\theta_i
 =\exp\left(\lambda\sum_i\alpha_i\right)
 =\beta^{\operatorname {Tr}_{\mathbf Q(\alpha)/\mathbf Q}(\alpha)}
 =:c\in\overline{\mathbf Q}^{\times}.                  \tag{2.1}
\]

Indeed the trace is rational; if it equals \(m/n\), the selected value in
(2.1) has \(n\)-th power \(\beta^m\).

For \(1\le k<d\), however,

\[
 e_k(\theta_1,\ldots,\theta_d)
 =\sum_{|I|=k}\exp\left(\lambda\sum_{i\in I}\alpha_i\right). \tag{2.2}
\]

The partial sums in (2.2) are generally nonrational.  Thus the orbit
polynomial \(\prod_i(T-\theta_i)\) is not known to lie in
\(\overline{\mathbf Q}[T]\): only its leading and constant coefficients are
known to be algebraic.

Likewise, for \(R(Y)=\sum_jr_jY^j\),

\[
 \prod_{i=1}^dR(\theta_i)
 =\sum_{(j_1,\ldots,j_d)}
   \left(\prod_ir_{j_i}\right)
   \exp\left(\lambda\sum_i j_i\alpha_i\right).         \tag{2.3}
\]

Only diagonal choices \(j_1=\cdots=j_d\) reduce using (2.1).  The remaining
weighted traces need not be rational, so (2.3) is not a number-field norm.
Replacing each factor by the coefficientwise conjugate
\(R^\sigma(\theta_\sigma)\) does not change this conclusion: its expansion
still contains the same nonrational weighted exponential sums, merely with
algebraically conjugated coefficients.

## 3. Why the anchored relation does not propagate

Assume algebraic dependence and choose an irreducible relation

\[
 P(\lambda,\theta)=0,qquad P(X,Y)\in K[X,Y],           \tag{3.1}
\]

with \(K\) a number field.  Because \(\lambda\) is transcendental, an
embedding \(\sigma:K\to\overline{\mathbf Q}\) extends to \(K(\lambda)\) by
fixing \(\lambda\).  An extension to an algebraic closure gives

\[
 P^\sigma(\lambda,\widetilde\sigma(\theta))=0.         \tag{3.2}
\]

Pure field theory supplies no identity

\[
 \widetilde\sigma(\theta)=e^{\sigma(\alpha)\lambda}.   \tag{3.3}
\]

The exponential is additional analytic structure.  The left side of (3.3)
is a chosen algebraic conjugate over \(K(\lambda)\); the right side is a
chosen analytic exponential value.  Consequently (3.1) implies neither

\[
 P^\sigma(\lambda,\theta_\sigma)=0
 \quad\text{nor}\quad P(\lambda,\theta_\sigma)=0.      \tag{3.4}
\]

This already blocks a product-formula argument over the \(\alpha\)-orbit:
anchored smallness belongs to \(R(\theta)\), whereas the proposed factors
\(R(\theta_\sigma)\) are not its number-field conjugates.

## 4. The degree-two reciprocal transport

Suppose \([\mathbf Q(\alpha):\mathbf Q]=2\), with other conjugate
\(\alpha'\).  Then

\[
 \theta'=e^{\alpha'\lambda}=c/\theta,qquad
 c=\beta^{\alpha+\alpha'}\in\overline{\mathbf Q}^{\times}. \tag{4.1}
\]

If \(e=\deg_YP\), define

\[
 P^\iota(X,Y)=Y^eP(X,c/Y).                              \tag{4.2}
\]

After deleting a harmless common power of \(Y\), this is a polynomial, and

\[
 P^\iota(\lambda,\theta')
 =\theta'^eP(\lambda,c/\theta')
 =\theta'^eP(\lambda,\theta)=0.                         \tag{4.3}
\]

This is a genuine positive statement: every relation transports to the
other analytic power after reciprocal transformation.  It does not imply
that the original \(P\) vanishes at \(\theta'\).

There is a rigidity consequence.  Suppose \(P\) is primitive and irreducible
and the stronger same-polynomial propagation

\[
 P(\lambda,\theta')=0                                  \tag{4.4}
\]

 holds.  Then both \(P(\lambda,\theta)\) and
 \(P^\iota(\lambda,\theta)\) vanish.  Hence

\[
 \operatorname {Res}_Y(P,P^\iota)(\lambda)=0.          \tag{4.5}
\]

This resultant is in \(K[X]\).  Since \(\lambda\) is transcendental, it
vanishes identically.  Irreducibility then forces \(P\) and \(P^\iota\) to
be associates after primitive normalization.  Thus same-polynomial
propagation forces reciprocal symmetry.  A reciprocal relation of
\(Y\)-degree one is impossible here: it would give \(\theta=\theta'\), hence
\(\theta^2=c\), contradicting Gel'fond--Schneider.

## 5. The involutive fixed field is still transcendental

Let \(K\) contain \(c\), and define an involution on \(K(Y)\) by

\[
 \iota(Y)=c/Y.                                          \tag{5.1}
\]

Its fixed field is

\[
 K(Y)^\iota=K(U),qquad U=Y+c/Y,                        \tag{5.2}
\]

because \(Y\) satisfies \(T^2-UT+c=0\), whose other root is \(c/Y\).
At the target, let

\[
 u=\theta+c/\theta.                                    \tag{5.3}
\]

This \(u\) is transcendental.  If it were algebraic, then \(\theta\) would
be a root of \(T^2-uT+c\) over \(\overline{\mathbf Q}\), contradicting the
transcendence of \(\theta\).

Therefore the natural norm of Note 1620's resultant is only

\[
 N_\iota(R)(\theta)=R(\theta)R(c/\theta)\in K(u),      \tag{5.4}
\]

not generally in \(K\).  The simplest example is

\[
 (1+\theta)(1+c/\theta)=1+c+u.                         \tag{5.5}
\]

It is invariant but transcendental.  Finite-group invariance gives a fixed
function field, not a fixed number field.  Reciprocal symmetry of \(P\) does
not change this conclusion.

## 6. Exact constant-norm classification

For a nonzero Laurent polynomial \(R\in K[Y,Y^{-1}]\),

\[
 R(Y)R(c/Y)\in K^\times                                \tag{6.1}
\]

if and only if

\[
 R(Y)=aY^m.                                             \tag{6.2}
\]

One proof uses the fact that the units of \(K[Y,Y^{-1}]\) are precisely the
Laurent monomials.  Directly, if \(m<n\) are the least and greatest exponents
of \(R\), then the product has nonzero extreme terms of degrees \(n-m\) and
\(m-n\), so it is nonconstant.

Thus an ordinary polynomial resultant has constant involutive norm only in
the exceptional case

\[
 R(Y)=aY^m,qquad
 R(\theta)R(\theta')=a^2c^min K^\times.               \tag{6.3}
\]

This gives an exact conditional product-formula criterion.  If nonzero
algebraic involutive norms \(C_N\) have degree at most \(D\), height at most
\(H_N\), and

\[
 S_N=-\log|R_N(\theta)|,qquad
 V_N=\log^+|R_N(\theta')|,                              \tag{6.4}
\]

then the product formula gives

\[
 S_N\le V_N+D H_N.                                     \tag{6.5}
\]

Hence \(S_N>V_N+DH_N\) is a contradiction.  For Laurent-polynomial
resultants, (6.1)--(6.2) show that this criterion requires monomial
resultants.  Neither interpolation nor the assumed relation constructs them
with a strict anchored smallness surplus.

Rational functions can have nontrivial constant norm, for example

\[
 aY^m\frac{H(Y)}{H(c/Y)}.                              \tag{6.6}
\]

They introduce pole divisors and denominator heights, and are not the
polynomial resultants of Note 1620 without new losses.

## 7. Exact remaining requirement

Even an independently assumed propagation to every \(\theta_i\) would not
make (2.3) algebraic.  A successful symmetric descent needs both:

1. anchor compatibility, identifying the analytic values
   \(e^{\alpha_i\lambda}\) with the algebraic conjugates of the determinant
   values; and
2. fixed-field collapse, proving that every surviving symmetric expression,
   not only \(\prod_i\theta_i\), is algebraic with controlled degree and
   height.

The trace identity supplies neither condition.  In degree two it supplies
reciprocal transport, but the fixed field specializes to the transcendental
field \(K(u)\).  A number-field norm appears for polynomial resultants only
in the monomial case.

Therefore the conjugate-power packet does not repair Note 1620.  The precise
positive target is to construct a monomial eliminated resultant with an
anchored smallness surplus, or to prove an independent arithmetic collapse
of all nonconstant symmetric invariants.  No known consequence of algebraic
dependence or Gel'fond--Schneider provides either input.
