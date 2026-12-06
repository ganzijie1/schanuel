# Note 1951. The R-tail model is not the target, and the shifted flag has internal walls

## 1. The safe discrete compound formula

Put

\[
 M=L-1,
 \qquad
 w_n=(-1)^{M-n}a_n,
 \qquad
 a_n={\Gamma(n+s+2)\over n+L+1}.
\]

For the ordinary Hankel determinant

\[
 D_m(r)=\det[\mu_{r+i+j}]_{0\leq i,j<m},
\]

discrete Andreief, equivalently Cauchy--Binet, gives the exact identity

\[
 \boxed{
 D_m(r)=
 \sum_{0\leq n_1<\cdots<n_m\leq M}
 \left(\prod_{a=1}^m w_{n_a}n_a^r\right)
 \Delta(n_1,\ldots,n_m)^2.}                       \tag{1.1}
\]

This is the authoritative compound representation.  It contains three
inseparable features: distinct integer nodes, the hard-core ordering,
and the squared discrete Vandermonde.  A proposed continuous moment
model must reproduce all three before it can be identified with the
target determinant.

## 2. The coefficient endpoint law and the PF endpoint law differ

The inverse-Gamma--Pareto variable (R) of Note 1944 satisfies

\[
 {a_{M-k}\over a_M}=\mathbb E R^k.                \tag{2.1}
\]

The derivative representation, however, is obtained after extracting
the finite-difference binomial coefficient.  Its positive moments are

\[
 q_n={a_n\over\binom Mn}.
\]

Consequently

\[
 {q_{M-k}\over q_M}
 ={a_{M-k}/a_M\over\binom Mk}
 =\mathbb E (RW)^k,                               \tag{2.2}
\]

where (W) is independent of (R) and has the Beta-prime density

\[
 L(1+w)^{-L-1}\,dw,
 \qquad
 \mathbb E W^k={1\over\binom{L-1}{k}}.            \tag{2.3}
\]

Thus the correct reversed variable for the logarithmic PF density is

\[
 \boxed{S=RW,}                                    \tag{2.4}
\]

not (R).  The previously studied quantities

\[
 \mathbb E[R^k|1-R|^P;R\lessgtr1]
\]

are not moments of the target derivative representation.

## 3. The exact continuous Andreief formula

Let (g(x)dx) be the pushforward under (z=e^x) of the positive
moment measure for (q_n), and put

\[
 h(x)=(e^x-1)^M.
\]

Then

\[
 \mu_d=\int h^{(d)}(x)g(x)\,dx.
\]

After integrating only the column derivative by parts, the signed
target determinant is, up to its already fixed reversal sign,

\[
 \boxed{
 \int_{x_1<\cdots<x_m}
 A_{m,r}(x)K_m(x)\,dx,}                           \tag{3.1}
\]

where

\[
 A_{m,r}(x)=\det[h^{(r+i)}(x_a)]_{0\leq i<m,1\leq a\leq m},
\]

\[
 K_m(x)=\det[(-1)^jg^{(j)}(x_a)]_{1\leq a\leq m,0\leq j<m}
 \geq0.                                           \tag{3.2}
\]

The second determinant is the confluent translation minor supplied by
the PF-infinity law.  It is not a Vandermonde squared times a product of
one-variable weights, and cannot be omitted or absorbed into the old
(I_k^\pm).

## 4. Shifted flags have internal walls

Define polynomials (Q_d) by

\[
 \theta^d(z-1)^M=(z-1)^{M-d}Q_d(z),
 \qquad\theta=z{d\over dz}.
\]

They obey

\[
 Q_0=1,
 \qquad
 Q_{d+1}=z\big((M-d)Q_d+(z-1)Q_d'\big).           \tag{4.1}
\]

Factoring the common powers from the derivative alternant gives

\[
 A_{m,r}=
 \prod_a(z_a-1)^{M-r-m+1}
 \det[(z_a-1)^{m-1-i}Q_{r+i}(z_a)]_{i,a}.         \tag{4.2}
\]

The residual determinant in (4.2) is essential.  Already in the
allowed scalar case (m=1,r=2),

\[
 \theta^2(z-1)^M=Mz(z-1)^{M-2}(Mz-1),            \tag{4.3}
\]

which changes sign at (z=1/M) as well as at (z=1).  Therefore the
general shifted problem is not a two-sector split at (z=1).

The wall exponent in (4.2) is

\[
 M-r-m+1=L-r-m,
\]

not (L+1-r-2m).  The latter exponent belonged to the surrogate tail
model and was missing both the residual alternant and (K_m).

## 5. Corrected route

The numerical smallness of the old (R>1) tail remains a true statement
about that surrogate model, but it supplies no inequality for (1.1) or
(3.1).  The proof must now proceed from one of the two exact baselines:

1. the finite signed beta-two ensemble (1.1), using a genuinely
   multi-particle cancellation; or
2. the continuous formula (3.1), retaining both the residual alternant
   (4.2) and the full confluent PF kernel.

Note 1950 remains valid at (r=0), where all (Q_i) combine into the
closed one-wall alternant.  For (r>0), an exact multi-wall or discrete
Christoffel analysis is required.

Run

    python tools/check-note1951-correct-endpoint-and-internal-walls.py
