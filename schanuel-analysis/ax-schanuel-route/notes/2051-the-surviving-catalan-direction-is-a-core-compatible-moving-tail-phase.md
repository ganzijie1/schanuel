# Note 2051. The surviving Catalan direction is a core-compatible moving tail phase

## 1. Outcome of the ledger audit

Put

\[
 s=e+\pi,
 \qquad \Lambda_S(R)=S A(R)-B(R),                       \tag{1.1}
\]

and retain the two-full-functional Catalan packet

\[
 C_{rk}(S)=\sum_{m<L}\Lambda_S(P_rx^m)V_{mk}
          +\sum_{m<L}\Lambda_S(D_rx^m)W_{mk}.          \tag{1.2}
\]

Notes 1889--1917, 1999--2002, 2038, and 2043 leave one concrete route
open, but they also show that three ledgers must not be conflated.

1. The positive Hankel and ordinary Laguerre families have exact
   nonvanishing but positive primitive energy.  They are excluded as small
   remainder machines.
2. The beta determinant has an exact Vandermonde formula, but no uniform
   positive residual valuation by itself.  Arithmetic gain must be proved
   for the paired row-minor/beta-minor object or for the complete polynomial
   content.
3. The signed two-channel packet is not excluded.  Its old proportional
   family and all low-complexity masks tested so far have positive primitive
   energy, but those tests do not cover a row-dependent phase interface on
   a positive-density one-sided tail.

The smallest useful new construction is therefore not another global
channel sign and not another finite arbitrary mask.  It is an all-order
nonseparable mask supported on the one-sided tail, while the reflected core
is kept compatible with the known \(2^{g^2}\) content proof.

This note proves two exact lemmas needed for that direction:

- arbitrary tail masks preserve the coefficientwise \(2^{g^2}\) divisor
  when the reflected core uses one common feature mask;
- a moving one-jump feature mask has an explicit kernel with a unique
  interior simple zero, which can move with the row-scale variable.

It does not assert negative primitive energy or irrationality.

## 2. What the existing no-go results actually exclude

The relevant boundaries are as follows.

| family or operation | exact conclusion | what remains open |
|---|---|---|
| consecutive Hankel/Laguerre kernel | positive measure and a positive lower bound | signed row determinants |
| fixed Laguerre overlap | primitive energy remains positive | non-Hankel two-channel coupling |
| beta minor alone | its Vandermonde gain can be cancelled completely | paired row/beta divisibility |
| crossed half-functional split | reflection turns it into a monomial or low-degree pencil | two full mixed functionals |
| original Catalan ratios | first-scale primitive energy is \(3.1219\ldots>0\) | different proportional phase law |
| fixed scalar or beta reweighting | cannot cancel an open two-variable saddle chamber | row-dependent phase interface |
| global sign and small Ferrers gaps | no negative energy in the audited finite box | proportional redundancy and nonseparable masks |
| all entrywise masks at \(n=3,4\) | every nondegenerate primitive value has absolute value greater than one | an all-order law and asymptotics |

In particular, Note 2043's finite search does not rule out a mask whose
feature transition \(M_r/L\) varies continuously with \((r-g)/n\).
Its named phase patterns were separable in row and feature variables, and
its exhaustive arbitrary-mask theorem stops at orders three and four.

## 3. The paired-minor arithmetic boundary

For one beta block, the Pascal column filter of Note 1896 gives, for
\(M=\{m_0<\cdots <m_{n-1}\}\),

\[
 \det H'_M
 =(-1)^{\binom n2}\Delta(M)
 {\displaystyle\prod_i(m_i+b)!\prod_{a=0}^{n-1}(q+a)!
  \over
  \displaystyle\prod_i(m_i+b+q+n)!}.                  \tag{3.1}
\]

The formula is exact.  Nevertheless, after a uniform lcm clearing there
are allocations with zero residual \(2\)-valuation.  Thus neither
\(\Delta(M)\) nor the beta block can supply the required common divisor
alone.

Reflection removes some such allocations.  In a centred split row minor,
every supported term contains \(g+1\) pure \(P\)-rows and \(g\) pure
\(D\)-rows.  Notes 1911 and 1913--1914 then prove factorial--Vandermonde
divisors for two extreme endpoint allocations.  They do not prove the same
divisor for

\[
 [S^j]\det U_{:,M}(S)\,
 \det\!\left(H_{M,:}\operatorname {diag}(\delta_k)\right) \tag{3.2}
\]

for every intermediate \(j\), every supported \(M\), and every one-sided
tail allocation.  Notes 1915--1917 control an extreme transversality
determinant; they do not turn (3.2) into a common divisor of every
coefficient of the two-full-functional pencil.

After the known core factor, the residual content is

\[
 \Gamma_n=\operatorname {cont}\!\left(2^{-g^2}F_n\right),
 \qquad
 F_n(S)=\mathscr D_n\det C_n(S)\in\mathbf Z[S].        \tag{3.3}
\]

A termwise paired-minor theorem giving a divisor \(Q_n\) of every (3.2)
would imply \(Q_n\mid\Gamma_n\), but it is sufficient rather than
necessary: cancellation between feature sets may enlarge the complete
content.  The exact unproved arithmetic gain is

\[
 \log\Gamma_n\ge \kappa n^2+o(n^2)                    \tag{3.4}
\]

for some explicit candidate family and \(\kappa>0\).  No cited note proves
or disproves (3.4).

There is, however, no reason to prove (3.4) before the real-place side is
competitive.  The known \(2^{g^2}\) factor already gives a rigorous coarse
test; Section 7 makes this precise.

## 4. A mask-compatible all-order content lemma

Allow a signed \(D\)-channel:

\[
 C^\epsilon_{rk}(S)=
 \sum_{m<L}\Lambda_S(P_rx^m)V_{mk}
 +\sum_{m<L}\epsilon_{rm}\Lambda_S(D_rx^m)W_{mk},
 \qquad \epsilon_{rm}\in\{\pm1\}.                    \tag{4.1}
\]

Assume \(n\ge2g+1\), so rows \(g-d,g+d\), \(1\le d\le g\), form the
reflected core and rows \(2g+1,\ldots,n-1\) form the one-sided tail.

### Theorem 4.1: core-compatible tail-mask divisor

Suppose there is one feature mask \(\eta_m\in\{\pm1\}\), independent of
\(d\), such that

\[
 \epsilon_{g-d,m}=\epsilon_{g+d,m}=\eta_m
 \quad(1\le d\le g, 0\le m<L).                       \tag{4.2}
\]

There is no restriction on \(\epsilon_{rm}\) for tail rows \(r>2g\).
After exact columnwise denominator clearing,

\[
 \boxed{2^{g^2}\mid
 \det\!\left(C^\epsilon_n(S)
       \operatorname {diag}(\delta_0,\ldots,\delta_{n-1})\right)
 \quad\text{coefficientwise in }\mathbf Z[S].}         \tag{4.3}
\]

### Proof

Let \(P_d\) denote the complete \(P\)-channel row vector, and let
\(D_d^\eta\) denote the complete \(D\)-channel row vector after the
common feature mask \(\eta\).  Reflection gives

\[
 C^epsilon_{g-d}=P_d-D_d^\eta,
 \qquad C^epsilon_{g+d}=P_d+D_d^\eta.                 \tag{4.4}
\]

Replacing every pair by its sum and difference contributes \(2^g\) and
produces the pure rows \(P_d,D_d^\eta\).  Because the same linear
functional is applied for every \(d\), the triangular Chebyshev changes of
basis remain valid after the mask.  The \(P\)-core diagonal contributes

\[
 2^{\binom g2},                                        \tag{4.5}
\]

and the \(D\)-core diagonal contributes the same factor.  Tail rows are
not touched.  All remaining entries are integer polynomials after the
column clearing, so the total coefficientwise divisor is

\[
 2^{g+2\binom g2}=2^{g^2}.                             \tag{4.6}
\]

This proves (4.3). \(\square\)

For the original asymmetric ratios

\[
 (n,g,L)=(48N,4N,59N),                                 \tag{4.7}
\]

the theorem leaves \(40N-1\) tail rows available for a genuinely
nonseparable phase law while retaining the old quadratic content gain.
This is much less restrictive than imposing a separable mask on all rows.

## 5. The moving-step kernel lemma

For \(1\le M<L\), define a one-jump sign sequence

\[
 \epsilon_m(M)=
 \begin{cases}
  +1,&0\le m<M,\\
  -1,&M\le m<L.
 \end{cases}                                           \tag{5.1}
\]

Its finite feature kernel has the exact form

\[
 \boxed{
 J_{M,L}(z)=\sum_{m=0}^{L-1}\epsilon_m(M)z^m
 ={1-2z^M+z^L\over1-z}.}                              \tag{5.2}
\]

Relative to the unmasked Cauchy kernel

\[
 K_L(z)={1-z^L\over1-z},                               \tag{5.3}
\]

the channel amplitude is

\[
 w_{M,L}(z)={J_{M,L}(z)\over K_L(z)}
 ={1-2z^M+z^L\over1-z^L}.                             \tag{5.4}
\]

### Theorem 5.1: unique movable interior zero

If \(0<M/L<1/2\), then the numerator in (5.2) has exactly one simple
zero \(\zeta_{M,L}\) in \((0,1)\), in addition to the endpoint zero
at \(z=1\).  If \(\mu=M/L\) and \(t_\mu\in(0,1)\) is the interior root of

\[
 1-2t^\mu+t=0,                                         \tag{5.5}
\]

then

\[
 \zeta_{M,L}=t_\mu^{1/L},
 \qquad -L\log\zeta_{M,L}=-\log t_\mu.                \tag{5.6}
\]

Moreover,

\[
 \lim_{z\to1^-}w_{M,L}(z)=2\mu-1<0,                  \tag{5.7}
\]

so \(w_{M,L}\) changes sign inside \((0,1)\).

### Proof

Put \(t=z^L\).  The numerator becomes

\[
 f_\mu(t)=1-2t^\mu+t.                                  \tag{5.8}
\]

For \(0<\mu<1/2\),

\[
 f_\mu(0)=1,quad f_\mu(1)=0,quad
 f_\mu'(1)=1-2\mu>0,quad
 f_\mu''(t)=2\mu(1-\mu)t^{\mu-2}>0.                  \tag{5.9}
\]

Thus \(f_\mu\) is strictly convex, is negative immediately to the left
of \(1\), and crosses zero exactly once before reaching its unique
minimum.  That crossing is simple.  Equations (5.6) follow by substitution,
and l'Hopital's rule gives (5.7). \(\square\)

This is the promised concrete next lemma.  A fixed feature step has one
fixed zero surface.  Allowing \(M=M_r\) makes

\[
 x y=\zeta_{M_r,L}                                    \tag{5.10}
\]

move with the proportional row variable.  This mechanism is absent from
the fixed scalar/beta audit of Note 2001.

## 6. A parameter direction not contained in the old searches

Keep the actual proportional redundancy \(L-n=11N\), or more generally
\(L/n\to\lambda>1\).  Choose a core cutoff \(M_{\rm core}\), and set

\[
 \epsilon_{rm}=\epsilon_m(M_{\rm core})
 \qquad(0\le r\le2g).                                  \tag{6.1}
\]

On the one-sided tail, choose a nonconstant profile

\[
 M_r=\left\lfloor L\,
 \mu\!\left({r-2g\over n-2g}\right)\right\rfloor,
 \qquad 0<\mu(u)<{1\over2},                            \tag{6.2}
\]

and use \(\epsilon_{rm}=\epsilon_m(M_r)\).  An affine profile

\[
 \mu(u)=\mu_0+\mu_1u,qquad
 0<\mu_0, \mu_0+\mu_1<1/2,                           \tag{6.3}
\]

is already genuinely nonseparable and has only two continuous design
parameters.  It is not an independently optimized finite sign table.

The exact kernel (5.4) makes the saddle-tuning equation explicit.  If
\((x_*(u),y_*(u))\) is a proposed saddle graph for tail distance \(u\),
then \(\mu(u)\) should be chosen so that

\[
 y_*^{,b_D-b_P},
 w_{M_r,L}\!\left(x_*(u)y_*(u)\right)
 \approx-\epsilon(u)\rho\!\left(x_*(u)\right),        \tag{6.4}
\]

which cancels the dominant coefficient in Note 2000's two-phase formula.
Unlike a fixed \(y^\delta\), the left side depends on the row variable and
on the coupled saddle coordinate \(xy\).  Theorem 5.1 supplies a moving
sign-change interface from which such a match can start.

Equation (6.4) is a design equation, not a proved global saddle theorem.
The next analytic calculation should solve it together with the stationary
equations before any wider discrete search is run.

## 7. The smallest exact success proposition

Let \(c_n=\operatorname {cont}F_n\) for the family (6.1)--(6.3).  Its
primitive value satisfies the identity

\[
 \log|f_n(s)|
 =\log|\det C_n(s)|+\log\mathscr D_n-\log c_n.         \tag{7.1}
\]

Theorem 4.1 gives \(c_n\ge2^{g^2}\).  Define the completely explicit
core-charged energy

\[
 \mathcal E_n^{\rm core}
 ={1\over n^2}\left(
 \log|\det C_n(s)|+\log\mathscr D_n-g^2\log2\right). \tag{7.2}
\]

Then

\[
 {1\over n^2}\log|f_n(s)|le\mathcal E_n^{\rm core}. \tag{7.3}
\]

Consequently the following is the smallest exact proposition worth
targeting before a stronger paired-minor theorem.

> **Moving-tail core-energy gate \(\mathrm{MTCG}\) (OPEN).**  For one
> explicit rational profile (6.3), there is an infinite sequence of scales
> on which \(\det C_n(e+\pi)\ne0\) and
> \[
> \limsup\mathcal E_n^{\rm core}<0.                    \tag{7.4}
> \]

MTCG implies MKAS and hence \(e+\pi\notin\mathbf Q\).  It needs no new
residual-content theorem: any \(\Gamma_n>1\) only improves (7.3).  If the
core-charged energy approaches zero from above, then (3.4) becomes relevant
and must be proved with paired minors or complete Smith content.

This ordering avoids spending effort on a stronger content theorem for a
family whose real-place determinant is still exponentially too large.

## 8. Decision ledger

| assertion | status |
|---|---|
| beta alternant formula (3.1) | proved previously and rechecked |
| beta-only quadratic residual content | false uniformly |
| intermediate paired-minor divisor with tail rows | open |
| arbitrary tail mask plus common core mask retains \(2^{g^2}\) | proved in Theorem 4.1 |
| moving-step kernel has a unique interior simple zero | proved in Theorem 5.1 |
| old finite searches cover the moving profile (6.2) | false |
| the moving profile has negative core-charged energy | open |
| infinite-subsequence nonvanishing for that profile | open |
| MTCG implies irrationality of \(e+\pi\) | proved implication |

The next computation should therefore be a saddle-equation solver for
(6.4), followed by exact determinant checks only near the resulting
\((\mu_0,\mu_1)\).  Repeating arbitrary-mask, global-sign, or small beta-box
searches would not test the newly isolated mechanism.

Run

    python tools/check-note2051-moving-tail-phase.py

