# Note 1888. Catalan determinants suggest a mixed-kernel packet for \(\pi+e\)

## 1. What the OpenAI Catalan argument actually does

Write

\[
 G=\sum_{m\ge0}\frac{(-1)^m}{(2m+1)^2}=\beta(2).
\]

The OpenAI manuscript does not obtain irrationality from one especially good
rational approximation.  It constructs determinants \(\Delta_N\) of order
\(n=48N\).  Their entries are mixed moments whose boundary constants lie in
the rational span of \(1,G,\zeta(2)\).  Special polynomial rows have sufficiently
high Taylor contact to cancel the \(\zeta(2)\) coefficient.  Consequently

\[
 G\in\mathbf Q\quad\Longrightarrow\quad \Delta_N\in\mathbf Q.       \tag{1.1}
\]

The contradiction then has four independent parts.

1.  The odd-prime denominator is estimated in separate \(p^2\)- and
    \(p\)-layers by digit reductions, integral column elimination and
    Cauchy--Binet; \(p=2\) is handled by a separate smoothing argument.
2.  Andreief identities turn the real determinant into a multiple integral
    containing Cauchy alternants and Vandermonde factors.  Analytic
    interpolation and logarithmic potential theory give quadratic
    exponential decay.
3.  Nonvanishing is proved on the subsequence \(N=p\), with \(p\) prime, by
    residue-block factorizations and fixed finite-field matrices.
4.  Exact rational certificates leave a strict numerical gap between the
    finite-place lower bound and the real-place upper bound.

Thus the reusable object is the complete all-place determinant machine, not
the isolated series for \(G\).

## 2. The genuine relation between \(G\) and \(\pi\)

The elementary identities

\[
 \frac\pi4=\int_0^1\frac{dx}{1+x^2}
           =\sum_{m\ge0}\frac{(-1)^m}{2m+1},              \tag{2.1}
\]

\[
 G=-\int_0^1\frac{\log x}{1+x^2}\,dx
   =\sum_{m\ge0}\frac{(-1)^m}{(2m+1)^2}                 \tag{2.2}
\]

show that they are respectively a Mellin value and a Mellin derivative of
the same rational kernel.  If

\[
 F(s)=\int_0^1\frac{x^{s-1}}{1+x^2}\,dx,
\]

then \(F(1)=\pi/4\) and \(-F'(1)=G\).  At the polylogarithmic level,
\(G=\operatorname {Im}\operatorname {Li}_2(i)\), while
\(\pi^2=6\zeta(2)\).  This explains why \(G\) and \(\zeta(2)\) occur in one
weight-two moment recurrence and why Taylor contact can cancel the latter.

This is a strong structural relation between \(G\) and \(\pi\), but it is not
an algebraic identity capable of transferring irrationality of \(G\) to a
linear relation involving \(\pi\).

The exponential constant is different.  Its expansion

\[
 e=\sum_{m\ge0}\frac1{m!}                                \tag{2.3}
\]

belongs to the E-function/factorial world.  There is no corresponding
same-weight polylogarithmic recurrence joining (2.2) and (2.3).  Therefore a
direct replacement of \(G\) by \(e\) in the Catalan moment matrix has no
reason to preserve either cancellation or the finite-prime estimates.

## 3. An exact coefficient-matched identity for \(e+\pi\)

There is nevertheless a precise mixed kernel.  For an integer polynomial
\(P\), put

\[
 Q_P(x)=\sum_{r=0}^{\deg P}(-1)^rP^{(r)}(x),\qquad
 A(P)=Q_P(1).                                             \tag{3.1}
\]

Since \(Q_P'+Q_P=P\), integration by parts gives

\[
 \int_0^1P(x)e^x\,dx=A(P)e-Q_P(0).                       \tag{3.2}
\]

Combining this with (2.1) gives the exact identity

\[
 \boxed{
 \Lambda(P):=\int_0^1\left(P(x)e^x+
                 \frac{4A(P)}{1+x^2}\right)dx
       =A(P)(e+\pi)-Q_P(0).}                              \tag{3.3}
\]

Both \(A(P)\) and \(Q_P(0)\) are integers.  Hence (3.3) already solves the
coefficient-matching problem: the coefficients of \(e\) and \(\pi\) are
identical, rather than being approximated separately.  It is the correct
analogue of cancelling the nuisance \(\zeta(2)\) coefficient in the Catalan
proof.

A 2026 audit of low-complexity Apery-type approaches to \(e+\pi\) studies
this identity and finds that simple Pade, Rodrigues, continued-fraction,
holonomic and kernel-lattice families do not make its analytic smallness
survive denominator clearing and primitive reduction.  That is a bounded
no-go result, not a theorem excluding higher-rank determinants.

## 4. The determinant target suggested by the two papers

Choose integral polynomial row and column families \(P_r,\psi_k\), and set

\[
 E_{rk}=\Lambda(P_r\psi_k),\qquad
 \Delta_n^{\mathrm{mix}}=\det(E_{rk})_{0\le r,k<n}.        \tag{4.1}
\]

If \(e+\pi=a/b\), then

\[
 bE_{rk}\in\mathbf Z,qquad b^n\Delta_n^{\mathrm{mix}}\in\mathbf Z. \tag{4.2}
\]

It would therefore suffice to prove, on an infinite subsequence,

\[
 \Delta_n^{\mathrm{mix}}\ne0,qquad
 \log|\Delta_n^{\mathrm{mix}}|\le-c n^2+o(n^2).          \tag{4.3}
\]

The \(b^n\) cost in (4.2) is only linear in \(n\), so any genuine quadratic
decay would beat every fixed hypothetical denominator \(b\).

The obstruction is that the endpoint functional \(A(P)\) contains
derivatives of all orders.  In a monomial basis its size is factorial.  A
divided-power basis moves that factorial growth into denominators rather
than removing it.  Thus (4.3) is meaningful only with a collective
finite-place theorem showing that determinant-level \(p\)-adic gains cancel
the factorial losses.  Entrywise estimates are too weak.

This gives the concrete research packet:

* construct Chebyshev--Hermite or Rodrigues rows for which the mixed
  integrand in (3.3) has high simultaneous contact;
* express the resulting determinant by Andreief/Cauchy--Binet or a confluent
  analogue, so analytic cancellation becomes Vandermonde repulsion;
* prove the complete factorial/Ferrers minor valuations at every prime,
  treating \(p=2\) separately;
* prove nonvanishing modulo one fixed auxiliary prime along an infinite
  parameter subsequence;
* optimize the real-place energy only after the arithmetic normalization is
  fixed.

The open Ferrers/Hurwitz packet in Notes 1877--1886 is directly relevant to
the third bullet: it is exactly the sort of collective factorial valuation
which a mixed \(\pi/e\) determinant would need.

## 5. Verdict

The Catalan series itself does not make \(\pi+e\) appreciably easier.  Its
main special advantage is that \(G\) and \(\zeta(2)\) inhabit the same
weight-two moment system; \(\pi\) and \(e\) do not.

The proof technology is useful.  The most promising transfer is to apply
the Catalan determinant amplification and all-place accounting to the exact
mixed identity (3.3).  This is more specific than merely saying “try Pade”:
the next mathematical target is a nonzero mixed-kernel determinant with
quadratic real decay and a determinant-level factorial valuation theorem.
No such all-order construction is presently proved, so this does not yet
prove the irrationality of \(\pi+e\).

## Sources

* OpenAI, *Catalan's constant is irrational* (24 September 2026),
  <https://github.com/openai/math/tree/main/preprints/Catalans-constant-is-irrational-September-24-2026>.
* Runlong Yu, *Tail Criteria, No-Go Audits, and Apery-Type Certificate
  Obstructions for the Irrationality of \(e+\pi\)*, arXiv:2606.17303,
  <https://arxiv.org/abs/2606.17303>.

