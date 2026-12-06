# Note 1810. Irrationality exponent two does not detect exp--log algebraic dependence

## 1. Source correction and verdict

Two identifiers circulating with the recent E-function results are not
arXiv identifiers for those results:

* [arXiv:2612.00136](https://arxiv.org/abs/2612.00136) is *Ringdown of
  rotating black holes in dark matter halos*;
* [arXiv:2612.00681](https://arxiv.org/abs/2612.00681) is *amon: A wind
  farm simulator for blackbox optimization benchmarking*.

The paper relevant here is Chudnovsky--Fischler--Rivoal, *A sharp
measure of linear independence for values of E-functions with rational
coefficients*, dated 2026-11-29 and identified on its host as
**hexagon:2612.00136v1**, not arXiv:2612.00136.  The OpenAI manuscript
*The irrationality exponent of \(\pi\) is 2* is a 2026-09-24 preprint in
the official `openai/math` GitHub repository, not arXiv:2612.00136.

Auditing the primary statements and inserting a hypothetical relation

\[
 P(e,\pi)=0\qquad\hbox{or}\qquad P(e,\log2)=0                       \tag{1.1}
\]

gives a negative verdict: neither the sharp E-value estimates nor the
claimed equality \(\mu(\pi)=2\) contradict (1.1).  Irrationality
exponent controls rational approximation to one number.  Algebraic
dependence is a joint polynomial property.  The former can be optimal
for two algebraically dependent numbers: if \(\xi\) has exponent two,
then \(\xi\) and \(\xi+1\) are algebraically dependent and both have
exponent two.

## 2. What the OpenAI \(\pi\) theorem actually says

Theorem 1.1 of the OpenAI manuscript (PDF p. 1) states that, for every
\(\nu>2\), there is an ineffective threshold \(Q(\nu)\) such that

\[
 \left|\pi-{p\over q}\right|\ge q^{-\nu}
 \quad(q\ge Q(\nu)).                                                \tag{2.1}
\]

Together with Dirichlet approximation this is exactly \(\mu(\pi)=2\).
It is not a lower bound for \(|P(e,\pi)|\), a simultaneous approximation
theorem for \((e,\pi)\), or an algebraic-independence measure.

The proof outline does contain columns

\[
                   [u^a]P(e^z,z+u_1,\ldots,z+u_m),                  \tag{2.2}
\]

but the rows are translated to the exact periods \(z=2\pi i j\), where
\(e^z=1\).  The variable exponential in (2.2) is an interpolation device;
the proof never evaluates the joint numerical pair \((e^1,\pi)\).
In the final parameter argument (Section 4, PDF pp. 21--22), the assumed
input is only a sequence of rational approximations to \(\pi\) with fixed
exponent \(\nu>2\).

The occurrences \(\Lambda=4\log2\) and \(c=(\log2)/4\) in that final
argument are positive real constants used to arrange error margins.  No
arithmetic property of the number \(\log2\), and no relation between it
and \(e\), is asserted or used.

Thus, even accepting the manuscript's main theorem in full, it supplies
no implication from (1.1) to a forbidden approximation of \(\pi\).

## 3. The exact scope of the sharp E-value theorem

Theorem 1 of Chudnovsky--Fischler--Rivoal (PDF p. 3) concerns
E-functions \(g_1,\ldots,g_n\) with rational Taylor coefficients for
which

\[
                      1,g_1(1),\ldots,g_n(1)                         \tag{3.1}
\]

are already linearly independent over \(\mathbf Q\).  For every
\(\varepsilon>0\), it proves

\[
 |h_0+h_1g_1(1)+\cdots+h_ng_n(1)|
 \ge cH^{-n-\varepsilon}.                                          \tag{3.2}
\]

Theorem 2 (PDF p. 4) removes the independence hypothesis by using the
actual rational rank, but explicitly assumes the displayed linear form
is nonzero.  Hence exact relations are allowed rather than contradicted.

Corollary 6 (PDF p. 5) applies Theorem 2 to monomials in E-values.  For
fixed total degree \(d\), it gives

\[
 |R(\theta_1,\ldots,\theta_m)|
 \ge \kappa H(R)^{-(D-1)-\varepsilon}                              \tag{3.3}
\]

only when \(R(\theta_1,\ldots,\theta_m)\ne0\).  If the E-values are
algebraically dependent, the monomial-span dimension \(D\) becomes
smaller; the theorem does not eliminate the zero ideal.  Corollary 7
specializes this to polynomials in one E-value, such as \(e=e^1\).

This logical form matches Adamczewski--Faverjon, Theorem 1.1
(arXiv:2611.02907, PDF pp. 4--5): a polynomial in selected E-values is
either zero or satisfies a Siegel--Lang lower bound.  Their Corollary 1.2
assumes the selected E-values are algebraically independent before giving
an algebraic-independence measure.  Neither theorem can turn a
hypothetical exact relation into a nonzero small value.

There is an additional class mismatch.  The number \(e\) is an E-value,
but \(\log2\) is a G-value, and \(\pi\) is not known to be an E-value.
Consequently the pair in (1.1) is not an input tuple to Corollary 6.

## 4. Direct quantitative substitution into the polynomial measure

The most favorable attempted use of the sharp theorem still produces no
contradiction.  Let

\[
 P(X,Y)\in\mathbf Z[X,Y],\qquad
 r=\deg_XP,\qquad s=\deg_YP,                                      \tag{4.1}
\]

and suppose \(P(e,\lambda)=0\), where \(\lambda\) is either \(\pi\) or
\(\log2\).  For a rational approximation \(p/q\) to \(\lambda\), put

\[
                         R_{p,q}(X)=q^sP(X,p/q)\in\mathbf Z[X].      \tag{4.2}
\]

For \(p/q\) in a fixed neighborhood of \(\lambda\),

\[
 H(R_{p,q})\ll_P q^s,
 \qquad
 |R_{p,q}(e)|\ll_{P,e,\lambda}q^s|\lambda-p/q|.                    \tag{4.3}
\]

Only finitely many distinct rational \(p/q\) can make
\(R_{p,q}(e)=0\), unless \(P(e,Y)\) is the zero polynomial; after removing
any identically vanishing coefficient factor, Corollary 7 gives, for the
remaining approximants,

\[
 |R_{p,q}(e)|\gg_{P,\varepsilon}q^{-s(r+\varepsilon)}.              \tag{4.4}
\]

If an approximation has exponent \(\nu\), so that
\(|\lambda-p/q|\le q^{-\nu}\), equations (4.3)--(4.4) could conflict
only if

\[
 s-\nu<-s(r+\varepsilon),
 \quad\hbox{i.e.}\quad
                         \nu>s(r+1+\varepsilon).                    \tag{4.5}
\]

This calculation shows the exact mismatch.

* In the smallest nontrivial bidegree \(r=s=1\), the limiting threshold
  is \(2\), but the theorem has an arbitrary positive
  \(\varepsilon\)-loss, so an actual contradiction requires an exponent
  strictly greater than \(2\).  The statement \(\mu(\lambda)=2\) says
  precisely that such approximations do not occur infinitely often.
* For larger \(r\) or \(s\), the required threshold
  \(s(r+1)\) is larger still.  Ordinary convergents of exponent two are
  far too weak.
* Therefore assuming \(P(e,\lambda)=0\) and combining the two estimates
  merely recovers compatibility with a finite irrationality exponent; it
  does not force an exponent above two.

An even cruder two-variable substitution gives the same answer.  If
\(a/b\) and \(p/q\) approximate \(e\) and \(\pi\), respectively, and
\(D=\deg P\), then a nonzero rational
\(P(a/b,p/q)\) has the arithmetic lower bound

\[
                         |P(a/b,p/q)|\ge (bq)^{-D},                  \tag{4.6}
\]

whereas Taylor expansion around the exact zero gives an upper bound by
the sum of the two approximation errors.  Even granting comparable
denominators \(b\asymp q\asymp Q\) and simultaneous exponent-two
approximations, (4.6) is of size \(Q^{-2D}\) while the analytic upper
bound is only \(O(Q^{-2})\).  These bounds are compatible for every
\(D\ge1\); individual exponent-two theorems do not even guarantee the
required simultaneous approximants.

## 5. The degree-over-the-E-value-ring consequence is also compatible

Proposition 3 of Chudnovsky--Fischler--Rivoal (PDF p. 4) is the result
closest in form to (1.1).  If an irrational real \(\lambda\) is a root of
a **monic** polynomial of degree \(d\) whose coefficients are values at
1 of rational-coefficient E-functions, it gives

\[
 \mu(\lambda)\le d n_1\le d(d+1),                                 \tag{5.1}
\]

where \(n_1\) is the rational rank of the coefficients together with 1.

If \(P(e,Y)\) in (1.1) is monic in \(Y\), then its coefficients are
polynomials in \(e\), hence E-values, and (5.1) applies to either
\(\lambda=\pi\) or \(\lambda=\log2\).  But both relevant exponent-two
statements give

\[
                 2=\mu(\lambda)\le dn_1\le d(d+1),                 \tag{5.2}
\]

which is entirely consistent.  For \(d=1\), irrationality forces
\(n_1=2\), so (5.1) gives exactly \(\mu(\lambda)\le2\), still no
contradiction.  For \(d\ge2\), it gives a weaker finite upper bound.

If \(P(e,Y)\) is not monic, Proposition 3 does not directly apply:
algebraicity over the fraction field of the E-value ring is not the same
as integrality over the ring.  Silently replacing a nonmonic relation by
a monic one would be an additional unjustified step.

Fischler--Rivoal's earlier Theorem 1 on rational approximations to
E-values (arXiv:2312.12043) gives \(\mu(e)=2\).  The OpenAI manuscript
claims \(\mu(\pi)=2\), and the sharp paper records exponent two for
positive rational logarithms.  Having exponent two for each entry
separately is no more a joint-independence theorem than knowing each
entry is transcendental.

## 6. Status ledger

| input | exact output | effect on (1.1) |
|---|---|---|
| OpenAI Theorem 1.1 | \(\mu(\pi)=2\) | no joint polynomial bound |
| CFR Theorem 1 | sharp nonzero linear forms in independent E-values | \(\pi,\log2\) are outside the E-value tuple |
| CFR Theorem 2 / Corollary 6 | lower bound only for nonzero forms/polynomials | exact zeros explicitly allowed |
| CFR Corollary 7 | sharp polynomial measure for \(e\) | substitution needs exponent (4.5), not supplied |
| CFR Proposition 3 | \(\mu(\lambda)\le dn_1\) for monic E-value-coefficient equations | finite bound compatible with \(\mu=2\) |
| Adamczewski--Faverjon Theorem 1.1 | zero-or-lower-bound alternative | no contradiction in the zero branch |
| Adamczewski--Faverjon Corollary 1.2 | measure after algebraic independence is known | cannot prove the hypothesis it assumes |

The sharp estimates are valuable because they optimally control every
**nonzero** evaluation.  The proposed Schanuel subproblem asks whether a
particular evaluation can be **zero**.  That zero/nonzero boundary is
exactly what irrationality exponents and conditional independence
measures do not cross.

## 7. Primary sources

* OpenAI, [*The irrationality exponent of \(\pi\) is 2*](https://github.com/openai/math/tree/main/preprints/The-irrationality-exponent-of-pi-is-2-September-24-2026), 2026-09-24.
* G. V. Chudnovsky, S. Fischler, and T. Rivoal, [*A sharp measure of linear independence for values of E-functions with rational coefficients*](https://hexagonmath.org/pdf/2612.00136v1), hexagon:2612.00136v1, 2026-11-29.
* S. Fischler and T. Rivoal, [*Rational approximations to values of E-functions*](https://arxiv.org/abs/2312.12043), especially Theorem 1.
* B. Adamczewski and C. Faverjon, [*The Siegel--Shidlovskii Method Revisited*](https://arxiv.org/abs/2611.02907), especially Theorem 1.1 and Corollary 1.2.

