# Hadamard holonomy encodes log2 log3, but the target cusps do not separate

## The strongest existing product theorem

Calegari, Dimitrov, and Tang prove that, for distinct integers
(m,n\notin\{-1,0\}) satisfying

\[
\left|\frac mn-1\right|<10^{-6},
\]

the four numbers

\[
1,\quad \log(1+1/m),\quad \log(1+1/n),\quad
\log(1+1/m)\log(1+1/n)
\]

are linearly independent over (mathbb Q).  This is presently much closer
to our target than an individual dilogarithm irrationality theorem.

Their natural Legendre parameter is

\[
\eta_a=\frac12\log\frac{a+1}{a-1}.
\]

The target occurs exactly at

\[
\eta_3=\frac12\log2,\qquad
\eta_2=\frac12\log3,\qquad
\eta_3\eta_2=\frac14\log2\log3.
\]

Thus the method does not merely approximate a related problem: its
two-parameter family contains the desired product at ((a,b)=(3,2)).

## How a rational product creates an unlikely G-function

Let

\[
A(a,x)=\frac1{\sqrt{1-2ax+x^2}}=\sum u_j(a)x^j
\]

and let (H(a,x)=\sum v_j(a)x^j) be the distinguished inhomogeneous
solution used by Calegari--Dimitrov--Tang.  Its Apery limit is

\[
\frac{v_j(a)}{u_j(a)}\longrightarrow\eta_a.
\]

Using coefficientwise Hadamard product (star), define

\[
P_{ab}=H(a,x)\star H(b,x)
-\eta_a\eta_b\bigl(A(a,x)\star A(b,x)\bigr).
\]

If (eta_a\eta_b\in\mathbb Q), then (P_{ab}) has rational
coefficients.  At the same time, its coefficient decomposition contains
at least one overconvergent factor, so it analytically continues beyond
the smallest product singularity.  This is the paper's central mechanism:
a numerical rational relation manufactures a rational (G)-function with
more continuation than its differential equation and denominator type
should permit.

For our target, the implication is exact:

\[
\log2\log3\in\mathbb Q
\quad\Longrightarrow\quad
P_{3,2}\text{ is an unlikely rational }G\text{-function}.
\]

## First target-specific loss: parity

For odd (a), (A(a,x)) has integral coefficients; for even (a), it
has coefficients in (mathbb Z[x/2]).  The same distinction occurs in
the inhomogeneous solution after the least-common-multiple denominator is
inserted.

The published product theorem takes both (a=2m+1) and (b=2n+1) odd.
Our target has (a=3) odd but (b=2) even.  Consequently the target
Hadamard product acquires an additional exponential (2^j) denominator
cost.  Rescaling (x\mapsto2x) clears this cost but divides every analytic
radius by two, so it is a real arithmetic--analytic loss rather than a
notational inconvenience.

There is no alternative integral parameter of this family for (log3):
solving

\[
\frac{b+1}{b-1}=3
\]

forces (b=2) (or (b=-2) for the negative logarithm).  The parity loss
is intrinsic to this particular Legendre realization.

## Second target-specific loss: the cusps do not separate

The non-apparent singularities of the Hadamard differential equation are
obtained from

\[
x=(a\pm\sqrt{a^2-1})(b\pm\sqrt{b^2-1}),
\qquad y=\frac{x^2}{x-1}.
\]

At ((a,b)=(3,2)), the four pairs ((x,y)) are approximately

\[
\begin{array}{c|c}
x&y\\ \hline
0.0459728133673&-0.00221534522131\\
0.640318687648&-1.13992027851\\
1.56172234122&4.34196130738\\
21.7519861578&22.8001743164.
\end{array}
\]

The relation-built branch is overconvergent through the first, smallest
cusp.  But the other singularities remain at the moderate locations
(-1.1399), (4.342), and (22.80), in addition to the universal
punctures (0,4,\infty).

In the published near-diagonal range, all extra singularities lie either
inside a tiny disc (D(0,\epsilon^4/16)) or outside a huge disc
(D(0,\epsilon^{-1})).  This separation permits a high-radius modular
cover while the selected tiny cusp is crossed by overconvergence.  For
((3,2)), the two middle singularities destroy that separation.

Even the elementary simply connected domain obtained by cutting from the
nearest remaining real singularities,

\[
\Omega=\mathbb C\setminus
\bigl(( -\infty,-A]\cup[4,\infty)\bigr),
\qquad A=1.13992027851\ldots,
\]

has conformal radius at zero

\[
\rho(\Omega,0)=\frac{16A}{A+4}=3.5484\ldots.
\]

This formula follows by mapping the two-slit plane to the right half-plane
with the square root of (z/(1-z)).  The radius is far below what a direct
univalent argument can balance against two least-common-multiple layers;
the even parameter then costs another factor two.

## The published functional-independence boundary is not a target degeneration

The paper's irreducibility and resultant lemma assumes

\[
\left|\frac ab-1\right|<\frac12
\quad\text{or}\quad
\left|\frac ab+1\right|<\frac12.
\]

For ((a,b)=(3,2)), the first expression is exactly (1/2), so the
target lies on the strict boundary.  This particular issue appears
technical rather than fundamental.  The quadratic fields

\[
\mathbb Q(\sqrt{3^2-1})=\mathbb Q(\sqrt2),\qquad
\mathbb Q(\sqrt{2^2-1})=\mathbb Q(\sqrt3)
\]

are distinct, which supplies the main degree-four irreducibility input.
Indeed direct specialization gives

\[
R_4(y)=4y^4-104y^3+272y^2+452y+1
\]

and

\[
\begin{aligned}
R_{10}(y)={}&144-76734y-193421y^2-1489312y^3
+2142930y^4\\
&-100833y^5-478622y^6+199104y^7-37272y^8
+2848y^9-32y^{10}.
\end{aligned}
\]

Exact Euclidean algorithms over (mathbb Q[y]) give

\[
\gcd(R_4,R_{10})=1,
\qquad
\gcd(R_{10},R_{10}')=1,
\]

while

\[
R_{10}(0)=144,qquad R_{10}(4)=-81322296.
\]

Thus the genuine and apparent singularities do not collide, and the
apparent factor is separable at the target.  The checker
`check-cdt-target-resultant.py` reads (R_{10}) directly from the official
TeX source and performs these exact rational computations.  This removes
the strict (1/2) boundary from the substantive obstruction list; it does
not repair the parity and analytic-radius deficits.

## Where an improvement could enter

To prove full four-number independence, the paper promotes the unlikely
function to a family of seventeen functionally independent functions and
then applies a sharp holonomy bound.  Their optimized denominator rate is

\[
\tau=\frac{1032659}{242760}=4.2538\ldots,
\]

and the separated-cusp modular map is just strong enough to force the
dimension below seventeen.

For the narrower assertion

\[
\eta_3\eta_2\notin\mathbb Q,
\]

the assumed relation has no linear (eta_a) or (eta_b) terms.  However,
the monodromy difference (widehat G-G) still reduces to the same
homogeneous solution (G_A), independently of those coefficients.
Consequently the published ten (G)-derived functions and seven universal
functions do not automatically shrink in the product-only case.  Note 330
also proves that the even-parameter denominator cost survives
symmetrization at the sharp rate (4^n).

**TARGET.**  Optimize a holonomy covering for the actual puncture set
(-1.139920\ldots,4,4.341961\ldots,22.800174\ldots).
Alternatively, find a different arithmetic realization of (log3) whose
homogeneous monodromy packet avoids the even Legendre denominator.

## Relation to the Ax--Schanuel route

This method is not itself Ax--Schanuel, but it realizes the arithmetic
bridge that the geometric route lacks.  A putative isolated numerical
relation is converted into a positive-dimensional holonomic object with
exceptional continuation.  Functional independence and monodromy then
play the role of excluding an atypical subobject, while the denominator
ledger supplies the arithmetic specialization step absent from ordinary
functional transcendence.

Unlike the pure-Tate branch determinants in notes 326 and 328, the
Hadamard packet retains the endpoint through the location of its
singularities.  The target-specific computation above therefore makes
this specialized holonomy reduction the most concrete current route to
the preliminary goal ((\log2)(\log3)\notin\mathbb Q).
