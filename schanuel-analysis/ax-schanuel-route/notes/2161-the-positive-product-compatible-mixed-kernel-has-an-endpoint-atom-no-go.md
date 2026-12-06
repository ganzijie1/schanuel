# Note 2161. The positive product-compatible mixed kernel has an endpoint-atom no-go

## 1. Exact mixed functional

Put

\[
 W(x)=e^x+{4\over1+x^2},\qquad
 \mathcal L(P)=\int_0^1P(x)W(x)\,dx.
\]

If (Q\in\mathbf Q[x]), (P=Q'+Q), and

\[
 Q'(\pm i)+Q(\pm i)=Q(1),                         \tag{1.1}
\]

then (P-Q(1)) is divisible by (1+x^2).  Therefore

\[
 \boxed{\mathcal L(Q'+Q)=Q(1)(e+\pi)-Q(0)
 +4\int_0^1{Q'(x)+Q(x)-Q(1)\over1+x^2}\,dx.}      \tag{1.2}
\]

The last two terms are rational.  This is the product form of the period
projection in Note 2141.

## 2. A product-compatible polynomial space

For products (Q=qr), condition (1.1) holds for every pair (q,r) in
the linear space

\[
 \mathcal V=\{q\in\mathbf Q[x]:q(0)=0,
 q(\pm i)=q(1),\ q'(\pm i)=0\}.                    \tag{2.1}
\]

Indeed,

\[
 (qr)'(\pm i)+q(\pm i)r(\pm i)=q(1)r(1).
\]

The endpoint map (q\mapsto q(1)) has a degree-five section

\[
 q_*(x)=x(x^4-x^3+2x^2-2x+1),\qquad q_*(1)=1,     \tag{2.2}
\]

and its kernel in \(\mathcal V\) is exactly

\[
 \boxed{\mathcal V_0=x(x-1)(1+x^2)^2\mathbf Q[x].} \tag{2.3}
\]

Thus the exact mixed matrix

\[
 M_{jk}=\mathcal L((q_jq_k)'+q_jq_k)               \tag{2.4}
\]

has entries in
(q_j(1)q_k(1)(e+\pi)+\mathbf Q).  Taking (q_0=q_*) and
(q_j\in\mathcal V_0) for (j>0) makes the (e+\pi) coefficient a
single rank-one border.

## 3. Exact positive Gram identity

Integration by parts gives, for (q(0)=r(0)=0),

\[
\begin{aligned}
 \mathcal L((qr)'+qr)
 &=q(1)r(1)(e+2)+\int_0^1q(x)r(x)\rho(x)\,dx,\\
 \rho(x)&=W(x)-W'(x)
 ={4(1+x)^2\over(1+x^2)^2}>0.                      \tag{3.1}
\end{aligned}
\]

This proves unconditional nonvanishing: every finite matrix (2.4) on
linearly independent members of \(\mathcal V\) is positive definite.
Moreover, if

\[
 I(x)=x(x-1)(1+x^2)^2,
\]

then the apparent rational kernel disappears on the zero-endpoint block:

\[
 \boxed{I(x)^2\rho(x)=4x^2(1-x^4)^2.}              \tag{3.2}
\]

For (q_j=I(x)x^{a+j-1}(1-x)^b), the lower-right block is therefore an
ordinary Hankel moment matrix for a polynomial Jacobi-type weight.  This
is an exact bordered-Hankel realization of the Catalan determinant idea.

## 4. The endpoint atom is a rigorous obstruction

Let (K) be the lower-right Gram block on
(V=\operatorname{span}(q_1,\ldots,q_{n-1})\subset\mathcal V_0).
The coefficient of (S=e+\pi) in \(\det M(S)\) is

\[
 A_n=\det K>0.                                      \tag{4.1}
\]

The Schur complement in the actual matrix is

\[
 {\det M(e+\pi)\over A_n}
 =e+2+\operatorname{dist}_{L^2(\rho)}(q_*,V)^2
 \ge e+2.                                           \tag{4.2}
\]

Writing \(\det M(S)=A_nS+B_n\), Equation (4.2) says

\[
 \boxed{A_n(e+\pi)+B_n\ge(e+2)A_n.}                \tag{4.3}
\]

Hence positivity supplies nonvanishing but forbids the Archimedean
cancellation needed for irrationality.  As the polynomial subspaces become
dense, the root \(-B_n/A_n\) can approach only

\[
 (e+\pi)-(e+2)=\pi-2,                               \tag{4.4}
\]

not (e+\pi).  The obstruction is the fixed endpoint atom (e+2), not a
low-order accident.

## 5. Exact reconnaissance

The checker evaluates the complete primitive linear forms for
(2\le n\le12), including determinant-level denominator clearing and
content.  For the six tested proportional Jacobi shifts, the best
primitive energies remain positive and decrease from

\[
 2.9682879\ (n=2)\quad\hbox{to}\quad0.6405496\ (n=12).
\]

Separately, the direct contact-tail gauge scan tests 4,608 exact packets:
(n=3,4,5,6), tail lengths (1\le T\le4), (0\le b,q\le2), eight
row/tail phases, and amplitudes \(\pm1,\pm2\).  Every primitive energy is
positive; the minima are respectively

\[
 0.7101082,quad1.0900649,quad1.5441362,quad1.7446338. \tag{5.1}
\]

This excludes the naive positive Gram packet in every order by (4.3), and
excludes only the declared bounded contact-tail catalog by computation.  It
does **not** exclude the Catalan route of Notes 2050, 2051, 2141, and 2143.

## 6. Surviving Catalan target

Any successful exact mixed determinant must now be genuinely signed or
two-sheeted.  In particular it must cancel the endpoint atom at determinant
level while preserving the rank-one (e+\pi) border.  The next target is a
paired-minor identity with:

1. one exact period-matched border from (1.2);
2. a signed reflected core carrying the Catalan Vandermonde/Cauchy
   smallness;
3. a high-contact zero-period tail only after the endpoint atom has been
   removed;
4. complete column denominator and primitive-content accounting before
   energy optimization.

Run
`python tools/check-note2161-positive-bordered-mixed-gram.py` and
`python tools/scan-note2161-contact-tail-mixed-kernel.py`.

