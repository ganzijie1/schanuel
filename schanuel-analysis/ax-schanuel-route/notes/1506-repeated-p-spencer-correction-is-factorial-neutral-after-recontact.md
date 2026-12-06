# Note 1506. Repeated p-Spencer correction is factorial-neutral after recontact

## 1. Outcome

The one-step operation of Notes 1502--1503 does not iterate on the contact
lattice by itself.  If (F) has leaf contact (T), then

\[
 [\partial_{x_i}F]=p[C_{i,p}F]\pmod {J_{T-p}},
 \qquad C_{i,p}={\delta_i^p-\delta_i+\partial_{x_i}\over p},
\]

but (C_{i,p}F) need not have enough contact for a second application.
Restoring contact by the ordinary integral Hermite/principal-parts lattice
introduces exactly the factorial interval which contains the Smith
(p)-length.  Consequently no choice of one prime (p), repetition number
(r), and initial contact (T) gives a positive arithmetic slope in this
ordinary recontact model.  Split is already the cheapest case; the curved
model (V_g) adds a nonnegative Bezout/pole cost.

This is a no-go theorem for the ordinary Taylor--Hermite lattice, not for a
future factorial-free PD/crystalline comparison.

## 2. The raw corrected operator is not composable

Put (\delta=\partial_x+y\partial_y), take (p=5), and let

\[
 E_4(-x)=\sum_{j=0}^4{(-x)^j\over j!},\qquad
 F=4!\bigl(yE_4(-x)-1\bigr).
\]

On the split leaf (x=0,y=1),
(\delta^jF=0) for (0\leq j<5), while (\delta^5F=24).  Thus (F)
has exact contact five.  Direct integer calculation gives

\[
 C_5F={\delta^5F-\delta F+\partial_xF\over5}
      =4x^3y+12x^2y+24xy.                         \tag{2.1}
\]

The right side has value zero but first leaf derivative (24), hence exact
contact one.  Divisibility by (5) therefore does not produce a new member
of the contact-five lattice.  Every repeated-use model must explicitly pay
for a recontact map.

For reference, on a monomial one has the integral formula

\[
 C_p(x^ay^b)={b^p-b\over p}x^ay^b+
 \sum_{k=1}^{\min(p,a)}{\binom pk\over p}(a)_k b^{p-k}x^{a-k}y^b. \tag{2.2}
\]

Fermat handles the first coefficient, (p\mid\binom pk) for
(0<k<p), and (p\mid(a)_p).  In a degree box (a,b\leq D), this also
exhibits coefficient growth of size at most a coarse ((2D)^p) per use.

## 3. Exact repeated ledger

Suppose optimistically that a saturated recontact lift allows (r) uses.
Each use spends (p) contact units.  Write

\[
                         S=T-rp\geq1.                         \tag{3.1}
\]

The differential/principal-parts order is (rp).  In the split truncated
exponential model, contact (T) requires leaf degree (T-1) and ambient
degree (T).  The integral comparison between levels (S) and (T) has
factorial scalar

\[
                  A_{S,T}={(T-1)!\over(S-1)!}.                \tag{3.2}
\]

Its exact Smith (p)-length is

\[
 \ell_p(S,T)=v_p((T-1)!)-v_p((S-1)!)
 =\sum_{k\geq1}\left(\left\lfloor{T-1\over p^k}\right\rfloor-
 \left\lfloor{S-1\over p^k}\right\rfloor\right).           \tag{3.3}
\]

For the aligned minimal residual level (S=1,T=rp+1),

\[
                         \ell_p=r+v_p(r!).                    \tag{3.4}
\]

The first (r) units are the visible (p)-walls; the remaining term is
the higher-prime-power content of the same factorial.

## 4. Strict no-go inequality

Even if all Smith content is counted as gain, its logarithmic value is

\[
                         G=\ell_p(S,T)\log p.
\]

Since (p^{\ell_p(S,T)}\mid A_{S,T}),

\[
                  G\leq\log A_{S,T}=H_{\rm fact}.             \tag{4.1}
\]

Equality requires the whole factorial interval product to be a pure power
of (p).  For the aligned interval of length (rp\), equality occurs only
at the degenerate edge (p=2,r=1,S=1), where (A=2).  Otherwise the
inequality is strict.  If only the primary one-factor-per-use gain is
credited, the weaker gain (r\log p) is smaller still.

Thus the missing improvement, before analytic losses, is at least

\[
 \Delta_{\rm need}=
 \log\!\left({A_{S,T}\over p^{\ell_p(S,T)}}\right)+H_{\rm Bezout}. \tag{4.2}
\]

A positive slope requires removing this quantity by a genuinely
factorial-free integral comparison or by an independent two-radius
analytic term.  Reoptimizing (p,r,T) inside the ordinary lattice cannot
do it.

## 5. Split, the curve V_g, and the abstract bound

For split, the excess cofactor is (q=(-1,1)), so the Bezout splitting is
constant and (H_{\rm Bezout}=0).  Inequality (4.1) already rules out a
positive slope in this best case.

For

\[
                       V_g=(u,u,1,g(u)),
\]

the cofactor is (q=(g'-g,g)), and the unit second component gives the
normal extractor (g^{-1}\partial_{x_2}).  Repetition (r) produces pole
(g^{-r}).  Clearing it costs degree (r\deg g) and at most
(r\log\lVert g\rVert_1) in the elementary coefficient-height bound.
Hence this model only increases (4.2).

More generally, if an integral Bezout splitting has degree (B) and log
height (H_B), the optimistic repeated ledger is

\[
 \begin{array}{c|c}
 \text{quantity}&\text{after }r\text{ uses}\\ \hline
 \text{remaining contact}&T-rp\\
 \text{operator order}&rp\\
 \text{ambient degree}&D_0+rp+rB\\
 \text{Smith }p\text{-length}&\leq\ell_p(S,T)\\
 \text{height cost}&\geq\log A_{S,T}+rH_B.
 \end{array}                                                  \tag{5.1}
\]

Derivative and product combinatorics add further nonnegative terms.  The
checker `tools/check-repeated-p-spencer-recontact.py` verifies (2.1)--(2.2),
the exact contact, Legendre lengths, equality edge, and the finite no-go
inequalities.

## 6. What computational algebra can and cannot settle

Groebner/Fitting computations from Note 1504 can certify flatness,
saturation, Bezout identities, and bad primes in each finite box.  Hermite
and Smith normal forms can certify the exact local lengths and signs of the
interpolation matrices.  These are proof certificates over the integers,
not numerical evidence.

They do not by themselves turn checks through some order into a theorem
for all orders.  The needed symbolic output is a uniform recurrence,
factorization, or unitriangular/Ferrers elimination whose pivots have a
closed formula.  The calculation above supplies such a uniform obstruction
for the ordinary recontact tower: its Smith gain is literally a divisor of
the factorial scalar that paid for it.

## 7. Commutativity gives only one p, not p to the r

In independent torus coordinates all

\[
 \delta_i,\qquad \partial_{x_i},\qquad
 C_{i,p}={\delta_i^p-\delta_i+\partial_{x_i}\over p}
\]

commute.  This does **not** imply that an order-$r$ normal jet acquires
$p^r$.  Put $Q_i=\delta_i^p-\delta_i$.  The valid congruence is only

\[
             \partial_{x_i}+Q_i=pC_{i,p},\qquad
             \partial_x^\gamma\equiv(-Q)^\gamma\pmod p.     \tag{7.1}
\]

If $F\in J_T$ and

\[
                         |\beta|+p|\gamma|<T,                \tag{7.2}
\]

then $\delta^\beta Q^\gamma F|_V=0$, because this is a linear
combination of pure leaf derivatives of order at most the left side of
(7.2).  Therefore the correct conclusion is

\[
                 p\mid\left.\delta^\beta
                    \partial_x^\gamma F\right|_V,            \tag{7.3}
\]

with one factor $p$, independently of $|\gamma|$.  The stronger
$p^{|\gamma|}$ identity is false because, in the integral expansion,
mixed terms such as $C_pQF$ are not pure leaf derivatives.

### Explicit counterexample to the withdrawn p-squared claim

Take one variable, $p=2$,

\[
 \delta=\partial_x+y\partial_y,\quad
 H=4!\left(y\sum_{j=0}^4{(-x)^j\over j!}-1\right),\quad
 F=(1+x)H.
\]

At $(x,y)=(0,1)$, $\delta^jF=0$ for $j<5$, so $F\in J_5$, and
$2\cdot2<5$.  Nevertheless exact calculation gives

\[
 \partial_x^2F=-24,\qquad 4C_2^2F=24,
 \qquad C_2(\delta^2-\delta)F=12.                            \tag{7.4}
\]

Indeed, with $Q=\delta^2-\delta$, commutativity gives

\[
 \partial_x^2F=(2C_2-Q)^2F
 =4C_2^2F-4C_2QF+Q^2F.
\]

Here $Q^2F|_V=0$ by contact, but the middle term is $-48$, exactly the
difference in (7.4).  Thus Sections 3--5 are necessary: obtaining another
factor of $p$ requires recontact, and ordinary recontact pays the
factorial cost.

## 8. Corrected filtered determinant content

Let the order-$r$ excess-normal quotient $Q_r$ be a line, one line for
each $1\leq r\leq R$.  Equation (7.3) gives one factor $p$ on that
line whenever $pr<T$.  Hence the only forced determinant content is

\[
 \mathcal N_{T,R,B}=
 \prod_{r=1}^R\prod_{\substack{p\notin B\\pr<T}}p,           \tag{8.1}
\]

not the previously claimed product with $p^r$.  Equivalently,

\[
 v_p(\mathcal N_{T,R,B})=m_p,
 \qquad
 m_p=\min\!\left(R,\left\lfloor{T-1\over p}\right\rfloor\right), \tag{8.2}
\]

and, up to the fixed bad-prime correction,

\[
 \log\mathcal N_{T,R,B}
 =\sum_{r=1}^R\vartheta((T-1)/r)
 \sim T H_R,                                                 \tag{8.3}
\]

in a range where the prime-number-theorem error is uniform enough, with
$H_R=\sum_{r\leq R}1/r$.  In the intended scaling $R\asymp D$ and
$T\asymp D^2$, this is

\[
              \log\mathcal N_{T,R,B}
              \sim T\log R\sim {1\over2}T\log T.            \tag{8.4}
\]

There are only $R$ quotient lines, so the target rank is $R$, not the
number of normal multi-indices in a presentation.  Nonvanishing of every
line symbol remains a separate rank condition.  If it holds and the
primitive diagonal factors are $u_r$, triangularity yields

\[
 \log|\det\Phi_{T,\leq R}|=
 \log\mathcal N_{T,R,B}+\sum_{r=1}^R\log|u_r|.               \tag{8.5}
\]

Thus the corrected multi-layer content reaches half the factorial scale in
the quadratic-contact regime, but an ordinary integer determinant pays the
same scalar height.  It remains product-formula neutral.  Smith computation
can certify the $R$ rank tests and residual $u_r$; it cannot promote the
false $p^r$ claim.
