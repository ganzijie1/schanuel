# Note 2034. The first transverse logarithmic remainder hits an exact denominator wall

## 1. Aim

Continue with the binary minimal-counterexample setting of Note 2031:

\[
 e^a=\alpha,\qquad e^b=\beta,qquad
 F(a,b)=0,qquad F\in K[X,Y]	ext{ irreducible},quad d=\deg F\ge2,
                                                               \tag{1.1}
\]

where $(a,b)$ is the generic point of $B=Z(F)$ and $K$ contains the
algebraic exponential anchors.  In dimension two, TRAP asks for one
nonzero small remainder modulo $(F)$ whose gradient is transverse to
$dF$.  This note actually constructs the first such remainder using a
Hermite/Taylor approximation to a logarithm and then charges its exact
denominator.

The result has two parts.

1. The remainder is genuinely nonzero modulo $(F)$ and is generically
   transverse.  Thus it is not another exact-zero reformulation.
2. For the complete atanh-truncation family, denominator clearing reverses
   the analytic gain asymptotically.  The resulting algebraic auxiliary
   polynomial is not small at the selected Archimedean place.

This rules out that full elementary family.  Diagonal Padé approximants
remain a possible refinement, but they must beat the explicit
denominator-adjusted slope in Section 6 and still meet a two-sided
Philippon/Waldschmidt criterion.

## 2. A concrete logarithmic Hermite remainder

Assume first that the anchor $alpha>0$ is rational and $alpha\ne1$.
Put

\[
 x={\alpha-1\over\alpha+1}={p\over q},qquad |p|<q,
 \qquad \gcd(p,q)=1.                                     \tag{2.1}
\]

On the real logarithm branch,

\[
 \log\alpha=2\operatorname {atanh}x
 =2\sum_{k=0}^{N-1}{x^{2k+1}\over2k+1}+\varepsilon_N.   \tag{2.2}
\]

Let

\[
 A_N=2\sum_{k=0}^{N-1}{x^{2k+1}\over2k+1}={P_N\over Q_N}
\]

in lowest terms, with $Q_N>0$, and define

\[
 R_N(X,Y)=X-A_N,qquad
 \widetilde R_N(X,Y)=Q_NX-P_N\in\mathbf Z[X,Y].          \tag{2.3}
\]

Because $d\ge2$, a degree-compatible normal form modulo $(F)$ leaves every
linear polynomial unchanged:

\[
 \operatorname {NF}_F(R_N)=R_N\ne0.                     \tag{2.4}
\]

Moreover

\[
 R_N(a,b)=\varepsilon_N\ne0.                            \tag{2.5}
\]

Nonvanishing follows already from Hermite--Lindemann: $a=\log\alpha$ is
transcendental while $A_N$ is algebraic.

The Jacobian test is exact:

\[
 dF\wedge dR_N=-F_Y,dX\wedge dY.                       \tag{2.6}
\]

Thus the $X$-channel is transverse whenever $F_Y(a,b)\ne0$.  If it
vanishes, smoothness of the generic point gives $F_X(a,b)\ne0$, and the
same construction in the $Y$-channel gives
$dF\wedge d(Y-B_N)=F_X,dX\wedge dY\ne0$.  One of the two logarithmic
channels always passes the finite TRAP normal-form and transversality gates.

## 3. Exact analytic gain before denominators

For $r=|x|<1$, the positive-term majorant gives

\[
 0<|\varepsilon_N|
 \le {2r^{2N+1}\over(2N+1)(1-r^2)}.                     \tag{3.1}
\]

Hence the raw rational-coefficient remainder has certified gain

\[
 S_N^{\rm raw}\ge
 (2N+1)\log r^{-1}+log(2N+1)+\log(1-r^2)-\log2.         \tag{3.2}
\]

This is a real analytic gain linear in $N$.  It is absent from the exact
zero packets of Note 2031.

The Hermite capacity condition is harmless here.  The approximation uses
the two-dimensional polynomial space spanned by $1,X$ and imposes no
growing exact zero at the selected point: $J_N=0<L_N=2$.  Thus the failure
below is genuinely arithmetic, not a Wronskian identity.

## 4. Exact denominator and height charge

Let

\[
 D_N=\operatorname {lcm}(1,3,5,\ldots,2N-1).             \tag{4.1}
\]

Before cancellation, a common denominator of $A_N$ is

\[
                         D_Nq^{2N-1}.                    \tag{4.2}
\]

Consequently

\[
 \log Q_N\le \log D_N+(2N-1)\log q,                     \tag{4.3}
\]

and the primitive coefficient height satisfies

\[
 h(\widetilde R_N)=\log\max(Q_N,|P_N|)
 \le \log D_N+(2N-1)\log q+O(\log N).                  \tag{4.4}
\]

The value relevant to an integral/product-formula argument is not merely
$\varepsilon_N$ but

\[
 \widetilde R_N(a,b)=Q_N\varepsilon_N.                  \tag{4.5}
\]

Its denominator-adjusted gain is therefore

\[
 G_N=-\log|Q_N\varepsilon_N|
 =S_N^{\rm actual}-\log Q_N.                            \tag{4.6}
\]

Formula (4.6), with the *reduced exact* denominator $Q_N$, is the mandatory
ledger.  Scaling the rational polynomial by $Q_N$ cannot be ignored:
Archimedean smallness and non-Archimedean denominator cost are two places of
the same projective auxiliary object.

## 5. The denominator-wall theorem for this family

There is also a lower bound on the positive tail:

\[
 |\varepsilon_N|\ge {2r^{2N+1}\over2N+1}.               \tag{5.1}
\]

Therefore

\[
 |\widetilde R_N(a,b)|
 \ge {2Q_Nr^{2N+1}\over2N+1}.                            \tag{5.2}
\]

For a fixed rational $x=p/q$, exact cancellation in $Q_N$ can occasionally
help at small $N$, so (4.2) alone is only an upper bound and cannot prove
growth of every reduced denominator.  The checker consequently computes
$Q_N$ exactly rather than replacing it by the common denominator.

For the two first natural anchors the exact sequence is especially
transparent:

\[
 \alpha=2:\ x=1/3,qquad
 \alpha=3:\ x=1/2.                                     \tag{5.3}
\]

For $\alpha=3$, there is an all-order proof.  Since $x=1/2$, the $k$-th
summand has 2-adic denominator exactly $2^{2k}$; the last summand has a
unique lowest 2-adic valuation.  Hence the reduced denominator satisfies

\[
                         2^{2N-2}\mid Q_N.                \tag{5.4}
\]

Combining this with (5.1) gives

\[
 |Q_N\varepsilon_N|\ge {1\over4(2N+1)},
 \qquad G_N\le\log(4(2N+1))=o(N).                        \tag{5.5}
\]

Thus its integral gain has zero linear slope, while its height is linear;
it fails the first asymptotic Padé gate proved in Section 6.  For
$\alpha=2$, exact-denominator high-precision audit through $N=80$ finds
only the small-order gains $N\le4$ and a strongly growing terminal window.
This second statement is deliberately a certified finite audit, not an
all-order extrapolation.

A uniform symbolic sufficient failure test is available whenever one proves
a reduced-denominator lower slope

\[
 \liminf {\log Q_N\over N}>2\log r^{-1}.                 \tag{5.6}
\]

Then (5.1) forces $G_N\to-\infty$.  Any Padé/Hermite replacement must
reverse (5.6): its remainder exponent must strictly exceed its *reduced*
denominator exponent, before coefficient height and the independence
criterion are charged.

## 6. The first genuine Padé threshold

For a general logarithmic Padé family write

\[
 L_N(X)=q_NX-p_N,qquad
 \kappa=\liminf_N{-\log|q_Na-p_N|\over N},qquad
 \eta=\limsup_N{h(q_N,p_N)\over N}.                     \tag{6.1}
\]

The first arithmetic gate is

\[
                         \boxed{\kappa>0}.               \tag{6.2}
\]

The criterion gate is stronger.  If its lower estimate has asymptotic cost
$C_{F,K}\eta N$ (including the Siegel slack and local multiplicity terms),
then one needs

\[
                         \boxed{\kappa>C_{F,K}\eta}.      \tag{6.3}
\]

The $\alpha=3$ atanh truncations have positive raw-tail exponent but fail
(6.2) by the all-order bound (5.5).  The $\alpha=2$ family fails the same
test throughout the audited range after its first four orders, but its
all-order reduced-denominator valuation remains unproved here.

Diagonal Padé approximants can have a better remainder/denominator ratio.
They are a legitimate next experiment, but a positive irrationality measure
for one logarithm does not by itself prove algebraic independence of
$(a,b)$.  It must still supply the transverse ideal/multiplicity input and
beat (6.3).

The earlier repository Note 604 studies a genuinely two-level
Hermite--Padé system for products of logarithms.  At the
$\log2\,\log3$ endpoint it finds a best effective spectral margin about
$0.57<1$ after the known denominator and divisibility gains.  That is a
later-stage product-remainder obstruction.  The present computation is the
preceding TRAP layer: it proves that one linear remainder is transverse, but
shows on the $\log3$ channel that its integral gain has zero linear slope.
Thus importing the known two-level recurrence does not fill the missing
margin; a new content/divisibility gain or a different Padé spectrum is
still required.

## 7. Finite differences and two logarithmic channels

Take the analogous integral forms

\[
 L_{1,N}=q_{1,N}X-p_{1,N},\qquad
 L_{2,N}=q_{2,N}Y-p_{2,N}.                               \tag{7.1}
\]

An integer two-channel combination

\[
 c_1L_{1,N}+c_2L_{2,N}                                  \tag{7.2}
\]

remains a Baker linear form in $1,a,b$.  Pigeonhole or Siegel selection can
gain roughly one logarithmic unit in the coefficient bound only by paying
the same $\log\max|c_i|$ in height.  An accidental stronger cancellation
would require an explicit Baker comparison; it is not supplied by a
two-by-two determinant or by taking finite differences in $N$.

Finite differences of the scaled relation have the same limitation.  Since

\[
 F(mX,mY)=\sum_{j=0}^d m^jF_j(X,Y),                      \tag{7.3}
\]

$\Delta_m^{d+1}$ vanishes identically, while lower differences merely
extract combinations of the homogeneous pieces $F_j$.  At $(a,b)$ these
are exact period products with no analytic smallness estimate.  The top
difference is an identity packet; the lower ones do not create a Padé tail.

## 8. Why the Catalan/e-plus-pi value cannot be spliced in as a coefficient

The Catalan mixed determinant supplies integer polynomials $C_N(s)$ that
can be evaluated at $s=e+\pi$.  But the present auxiliary polynomial must
have coefficients in a number field containing the algebraic anchors.
The number $e+\pi$ is not known algebraic and is not an admissible
number-field coefficient.  Multiplying $R_N$ by the selected scalar
$C_N(e+\pi)$ therefore destroys the algebraic height/product-formula setup.

The *integer kernel combinatorics* of the Catalan construction may be
reused, but its selected numerical value cannot be imported into the
full-torus algebraic-log problem.  Moreover Note 2022's low-complexity
positive minors are fixed scalar approximations or products of them; even
in their native irrationality problem they do not give an unbounded
denominator-adjusted gain.

Thus a legal two-channel synthesis must keep all coefficients algebraic and
derive its smallness from logarithmic remainders themselves.  Equations
(6.2)--(6.3) are the resulting acceptance test.

## 9. Verdict

The first $n=2$ transverse remainder exists and is elementary:
$X-A_N$ or $Y-B_N$.  It passes nonvanishing, normal-form, transversality,
and Wronskian-capacity checks.  This is real progress beyond the exact-zero
no-go of Note 2031.

The simplest Hermite/Taylor family nevertheless meets a denominator wall.
For anchor $3$ its linear integral gain is rigorously zero at all orders;
for anchor $2$ the exact primitive values fail through the audited range
after four small orders, with the all-order valuation left open.  A
surviving construction must use a stronger Padé family with positive
integral gain $\kappa$, then prove the still stronger slope (6.3), local
isolation, and two-sided estimates.

Run

    python tools/check-note2034-first-transverse-log-remainder.py

to verify normal forms, the Jacobian channel switch, exact rational
approximants and denominators, rigorous tail bounds, high-precision values
through order 80, finite differences, and the Wronskian ledger.
