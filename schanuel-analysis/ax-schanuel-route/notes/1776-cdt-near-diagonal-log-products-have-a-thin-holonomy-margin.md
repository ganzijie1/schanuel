# Note 1776. CDT near-diagonal log products have a thin holonomy margin

## 1. Scope and verdict

This note audits Section 14 of the Calegari--Dimitrov--Tang manuscript

> F. Calegari, V. Dimitrov, Y. Tang, *The linear independence of
> (1,\zeta(2),L(2,\chi_{-3}))*, arXiv:2408.15403v2 (2024),

against the endpoint

\[
                             (\log2)(\log3).                  \tag{1.1}
\]

Their Theorem C proves that, for integers
(m,n\notin\{-1,0\}) satisfying

\[
                         \left|{m\over n}-1\right|<10^{-6},  \tag{1.2}
\]

the four numbers

\[
 1,\quad L_m=\log(1+1/m),\quad L_n=\log(1+1/n),\quad L_mL_n \tag{1.3}
\]

are rationally linearly independent when (m\ne n).  In particular
(L_mL_n) is irrational.

The proof is a genuine two-logarithm result, but (1.1) is outside it for
two independent reasons.

1. There is no integer (n) with \(\log(1+1/n)=\log3\): it would require
   (n=1/2).
2. The closest elementary reduction

   \[
        \log3=\log2+\log(3/2)=L_1+L_2                 \tag{1.4}
   \]

   uses the pair ((m,n)=(1,2)), for which the left side of (1.2) is
   (1/2), five hundred thousand times the allowed threshold.  Moreover,

   \[
       (\log2)(\log3)=L_1^2+L_1L_2.                  \tag{1.5}
   \]

   Even a hypothetical extension of Theorem C to ((1,2)) would only
   control (1,L_1,L_2,L_1L_2); it would not give joint linear
   independence from the additional term (L_1^2).  The separate
   transcendence of (L_1^2) does not prevent cancellation in (1.5).

Thus neither the published near-diagonal region nor a mere constant
improvement of it reaches (1.1).  A successful adaptation needs a new
simultaneous packet, not just a slightly better decimal in (1.2).

The principal proof is presently the authors' 218-page submitted
arXiv manuscript.  The general arithmetic-holonomy framework also has a
formal 2026 ICM proceedings account, cited in Section 9 below; that
overview does not replace the Section 14 endpoint calculation.

## 2. The Apéry-limit input

For an integer (a>1), CDT start from

\[
 A(a,x)={1\over\sqrt{1-2ax+x^2}}=\sum_{k\ge0}u_k(a)x^k,       \tag{2.1}
\]

and the unique solution vanishing at zero of the inhomogeneous equation

\[
 (1-2ax+x^2)H'(a,x)+(x-a)H(a,x)=1.                            \tag{2.2}
\]

Writing (H(a,x)=\sum v_k(a)x^k), its Apéry limit is

\[
 \eta_a={1\over2}\log {a+1\over a-1}.                        \tag{2.3}
\]

For the integral parametrization

\[
                             a=2m+1,                           \tag{2.4}
\]

this is

\[
                             \eta_a={1\over2}L_m.              \tag{2.5}
\]

If (a) is odd, the coefficients (u_k(a)) are integral and

\[
                   \operatorname {lcm}(1,\ldots,k)v_k(a)
                   \in\mathbf Z.                              \tag{2.6}
\]

This is the first arithmetic layer.

For two parameters (a,b), CDT take coefficientwise Hadamard products

\[
 A(a,x)\star A(b,x),\quad H(a,x)\star A(b,x),
 \quad A(a,x)\star H(b,x),\quad H(a,x)\star H(b,x).           \tag{2.7}
\]

The limit attached to the last channel is

\[
                  \eta_{a,b}=\eta_a\eta_b
                  ={1\over4}L_mL_n.                           \tag{2.8}
\]

Hadamard's multiplication theorem locates possible singularities at
products of singularities of the two first-order factors.  The special
linear combination in Section 3 below is overconvergent through the
smallest such product.

## 3. How a rational relation creates the unlikely G-function

Assume a nontrivial integral relation

\[
                    r_a\eta_a+r_b\eta_b+r_{ab}\eta_{a,b}=r_0. \tag{3.1}
\]

CDT form

\[
\begin{aligned}
 P={}&r_a,H(a,x)\star A(b,x)+r_b,A(a,x)\star H(b,x)\\
    &+r_{ab},H(a,x)\star H(b,x)+r_0,A(a,x)\star A(b,x).
                                                                  \tag{3.2}
\end{aligned}
\]

The relation (3.1) cancels the limiting branches, so (P\in\mathbf Q[[x]])
is overconvergent past its first expected singularity.  Equations
(2.6)--(2.7) give the coefficient denominator estimate

\[
         \operatorname {lcm}(1,\ldots,k)^2[x^k]P\in\mathbf Z. \tag{3.3}
\]

After the (Y_0(2)) symmetrization

\[
                            y={x^2\over x-1},                  \tag{3.4}
\]

the putative (P) gives a function (G(y)) satisfying a fourth-order
inhomogeneous differential equation.  CDT then prove, by local monodromy,
pole orders, and an explicit resultant computation, that (G), four of
its derivatives/integrals, seven pure comparison functions, and further
integrated functions give

\[
                  M=17\quad\mathbf Q(y)\text{-linearly independent
                  functions}.                                \tag{3.5}
\]

This functional-independence theorem is not a numerical determinant
guess.  It is one of the parts of the CDT argument that still works well
before the endpoint geometry is imposed.

## 4. The exact arithmetic rate

For the ordered list of 17 functions, the principal denominator array is

\[
 \mathbf b=
 \begin{pmatrix}
 0&2&2&2&2&2&2&2&2&2&2&2&2&2&2&2&2\\
 0&0&0&2&2&2&2&2&2&2&2&2&2&2&2&2&2
 \end{pmatrix}^{t},                                         \tag{4.1}
\]

and the added-integration vector has nine entries equal to one.  The
convex denominator calculation is exact:

\[
 \tau^\flat={1136\over289},
 \qquad
 \tau^\sharp={78419\over242760},                             \tag{4.2}
\]

so

\[
 \boxed{\tau=\tau^\flat+\tau^\sharp
       ={1032659\over242760}=4.2538268248\ldots .}            \tag{4.3}
\]

The square of the least common multiple in (3.3) is only the beginning
of this number.  Formula (4.3) includes the complete 17-function filtered
denominator and integration ledger.  Replacing it by the informal phrase
``denominator slope two'' would not audit the proof.

## 5. Why near diagonal is the analytic input

Before symmetrization, the four finite product singularities are

\[
 z_{\sigma,\tau}=
 (a+\sigma\sqrt{a^2-1})(b+\tau\sqrt{b^2-1}),
 \qquad \sigma,\tau\in\{+,-\}.                               \tag{5.1}
\]

Their (y)-coordinates are

\[
                      Y(z)={z^2\over z-1}.                    \tag{5.2}
\]

If (delta=|m/n-1|) is tiny and (m\ne n), integrality gives

\[
                         |m|,|n|>\delta^{-1}.                 \tag{5.3}
\]

The four points then split into one selected tiny singularity and three
points beyond a large forbidden radius.  The explicit estimates in CDT
Section 14.4 are

\[
 |Y(z_{-,-})|\le {\delta^4\over16},
 \qquad
 |Y(z_{+,-})|,|Y(z_{-,+})|,|Y(z_{+,+})|>{1\over\delta}.       \tag{5.4}
\]

This scale separation permits one overconvergent selected point near zero
while an analytic map avoids every other singularity.

There are two typographical slips in the displayed manuscript which do
not change this mechanism.

* Section 14.4 writes
  (D(0,\delta^4/16)=D(0,10^{-12}2^{-4})) after assuming
  (delta<10^{-6}).  The equality is false: the left radius is at most
  (10^{-24}/16).  The fixed disc (D(0,10^{-12}/16)) is a larger safe
  disc, so replacing equality by containment repairs the use in Appendix
  A.6.
* The displayed relation at the start of Section 14.5 repeats (m) in
  its second logarithm.  Equations (2.5), (2.8), and Theorem C show that
  the second occurrence is (n).

These are source-integrity corrections, not new objections to Theorem C.

## 6. The final holonomy inequality and its small surplus

In the notation of the Bost--Charles form of the arithmetic holonomy
bound, let

\[
 \mathcal B(\varphi)=
 \iint_{\mathbf T^2}\log|\varphi(z)-\varphi(w)|,d\mu(z)d\mu(w). \tag{6.1}
\]

For \(M\) independent functions of arithmetic rate \(\tau\), the relevant
inequality is

\[
             M\le {\mathcal B(\varphi)
                     \over \log|\varphi'(0)|-\tau}.           \tag{6.2}
\]

Consequently a contradiction requires the strict inequality

\[
 \boxed{\mathcal B(\varphi)
       <M\bigl(\log|\varphi'(0)|-\tau\bigr).}                 \tag{6.3}
\]

CDT choose \(\varphi=h\circ\psi\), where \(h'(0)=256\), and Appendix A.6
gives

\[
 \psi'(0)={1287\over2516},\qquad
 \mathcal B(\varphi)<10.                                   \tag{6.4}
\]

With (4.3),

\[
 \begin{aligned}
 \log|\varphi'(0)|-\tau
 &=\log\!\left(256{1287\over2516}\right)
   -{1032659\over242760}\\
 &=0.6209942094\ldots,                                     \tag{6.5}\\
 {10\over17}&=0.5882352941\ldots .                         \tag{6.6}
 \end{aligned}
\]

Thus the certified coarse surplus is only

\[
                         0.0327589153\ldots .                 \tag{6.7}
\]

Equivalently, retaining the coarse numerator (10) requires

\[
 \psi'(0)>
 {1\over256}\exp\!\left(\tau+{10\over17}\right)
 =0.4950406861\ldots,                                      \tag{6.8}
\]

whereas the chosen value is (0.5115262321\ldots).  This is a real proof,
but it is not a large reserve from which one can remove the near-diagonal
hypothesis.

## 7. Exact failure at the natural \((1,2)\) reduction

For (1.4), the CDT parameters are

\[
                         (m,n)=(1,2),qquad(a,b)=(3,5).       \tag{7.1}
\]

The four symmetrized product singularities obtained from (5.1)--(5.2)
are numerically

\[
 \begin{array}{c|r}
 (\sigma,\tau)&Y(z_{\sigma,\tau})\\ \hline
 (-,-)&-0.0003057100840\ldots\\
 (-,+)& 4.1302480249\ldots\\
 (+,-)&-0.8430609461\ldots\\
 (+,+)&58.7131186312\ldots
 \end{array}                                                \tag{7.2}
\]

The two middle points are neither in the tiny selected disc nor beyond
the (10^6) outer cutoff used in Appendix A.6.  Therefore the CDT map
used to prove Theorem C is not admissible for (7.1).  Substituting
((1,2)) into the last decimal estimate while retaining the old map would
silently cross genuine singularities.

The functional-independence lemmas are not the main numerical failure
here: (|3/5-1|=0.4<1/2) lies in the coarse resultant chamber used in
Section 14.2.  What fails is the much stronger analytic clustering in
Section 14.4 and Appendix A.6, followed by the extra (L_1^2) channel in
(1.5).

For comparison, the first distinct positive integral pair inside (1.2)
has size at least about one million.  For
((m,n)=(1000002,1000001)), the four singularities already separate into
one of size about (10^{-27}) and three of size exceeding (10^6), as
the reproducibility script verifies.  The theorem is genuinely an
asymptotic near-cusp result.

## 8. What reciprocal/Ferrers packets can and cannot improve

The reciprocal packet starts from the contradiction hypothesis

\[
                         (\log2)(\log3)=q\in\mathbf Q         \tag{8.1}
\]

and the functions

\[
                         2^{ir}3^{j/r}.                       \tag{8.2}
\]

It therefore addresses the correct endpoint directly and does not require
the unavailable integer parametrization (n=1/2).  Its proved
finite-shape ECT/Ferrers signs can provide exact determinant nonvanishing
inside a shape-dependent cusp chamber.

However, this does not by itself improve any of the three numerical terms
in (6.3):

1. CDT already have the required functional nonvanishing, namely the 17
   independent functions in (3.5).
2. Ferrers sign regularity does not reduce the arithmetic rate \(\tau\) in
   (4.3).  A primitive-content theorem would be required to do that.
3. A cusp chamber does not construct an analytic map avoiding the actual
   intermediate singularities (7.2), nor does it bound
   \(\mathcal B(\varphi)\).

There are consequently two honest possible interfaces.

### 8.1 A new fixed-rank holonomy interface

Construct a new target-specific system with \(M_{\rm RF}\) functionally
independent functions, arithmetic rate \(\tau_{\rm RF}\), and an admissible
map \(\varphi_{\rm RF}\) for the complete target singular set, and prove

\[
 \boxed{
 \mathcal B(\varphi_{\rm RF})
 <M_{\rm RF}
  \bigl(\log|\varphi_{\rm RF}'(0)|-\tau_{\rm RF}\bigr).}     \tag{8.3}
\]

This is the exact CDT-style inequality that must improve.  Neither the
existence of the functions nor any of its three quantitative terms is
currently proved for the reciprocal packet.

### 8.2 A growing Ferrers determinant interface

Let a size-(D) reciprocal auxiliary have enforced vanishing (J_D), an
inner radius (r_D), an outer analytic radius (R_D), boundary growth
(M_D(R_D)), arithmetic coefficient height (H_D), and primitive
conditioning cost (log\kappa_D).  The direct two-radius inequality
needed for a contradiction is

\[
 \boxed{
 J_D\log{R_D\over r_D}-\log M_D(R_D)
       > H_D+\log\kappa_D+o(D\log D).}                       \tag{8.4}
\]

In the (D\log D) regime, a usable uniform theorem must in particular
give

\[
 \liminf_{D\to\infty}{
 J_D\log(R_D/r_D)-\log M_D(R_D)-H_D-\log\kappa_D
 \over D\log D}>0.                                         \tag{8.5}
\]

The current all-shape cusp theorem proves nonvanishing for each fixed
shape but not (8.4).  A polynomial lower bound for the chamber width only
makes (log(R_D/r_D)=O(\log D)); it must be accompanied by boundary-growth
and primitive-height estimates with a strictly smaller leading constant.
The existing audit shows that taking a fixed outer radius causes raw
reciprocal-exponential growth larger than the available (D\log D)
budget.  Thus the missing theorem is precisely a common-gauge/two-radius
estimate satisfying (8.4), together with primitive arithmetic content.

Equations (8.3) and (8.4) are alternatives, not results proved here.
They prevent the phrase ``Ferrers improves the CDT constant'' from hiding
the missing analytic and arithmetic estimates.

## 9. Sources and reproducibility

Primary and formal sources:

* F. Calegari, V. Dimitrov, Y. Tang, *The linear independence of
  (1,\zeta(2),L(2,\chi_{-3}))*, especially Sections 14.0--14.5 and
  Appendix A.6, arXiv:2408.15403v2,
  https://arxiv.org/abs/2408.15403.
* F. Calegari, V. Dimitrov, Y. Tang, *Arithmetic Holonomy Bounds and
  Effective Diophantine Approximation*, Proceedings of the International
  Congress of Mathematicians 2026, DOI
  https://doi.org/10.1137/25M1806776.  This is a formal overview of the
  holonomy framework and its quantitative applications.
* J. Hadamard, *Théorème sur les séries entières*, Acta Math. **22**
  (1899), 55--63, the original multiplication theorem used for the
  Hadamard singularity products.

The script

```text
python tools/check-cdt-logproduct-window.py
```

recomputes (4.2)--(4.3), (6.5)--(6.8), the parameter-gap table, the four
target singularities (7.2), the near-diagonal comparison row, and the
safe-containment correction to the printed (10^{-12}/16) cutoff.  It
does not prove the CDT holonomy theorem or a new irrationality result.
