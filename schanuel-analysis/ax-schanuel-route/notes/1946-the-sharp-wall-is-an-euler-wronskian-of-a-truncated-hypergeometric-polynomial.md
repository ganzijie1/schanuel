# Note 1946. The sharp wall is an Euler Wronskian of a truncated hypergeometric polynomial

## 1. Endpoint reversal gives one explicit polynomial

Put

\[
 M=59N-1,\qquad A=66N+1,
\]

and use the endpoint coefficients of Note 1944,

\[
 \rho_k={\Gamma(A-k)\over\Gamma(A)}{118N\over118N-k}
 \quad(0\leq k\leq M).
\]

Define

\[
 G_0(z)=\sum_{k=0}^{M}(-1)^k\rho_kz^k,
 \qquad \theta=z{d\over dz},
 \qquad G_r(z)=(M-\theta)^rG_0(z).                \tag{1.1}
\]

Since

\[
 (-1)^k\rho_k
 ={(-118N)_k(1)_k\over(-66N)_k(1-118N)_k,k!},   \tag{1.2}
\]

(G_0) is the truncation at degree (M) of the explicit
generalized hypergeometric series

\[
 {}_2F_2\!\left(\begin{matrix}-118N,1\\-66N,1-118N\end{matrix};z\right).
                                                               \tag{1.3}
\]

The truncation is essential: the natural singular boundary of the
coefficient ratio lies well beyond (M), and replacing (1.1) by the
full formal series would change the problem.

## 2. Every target determinant is one Euler Wronskian at (z=1)

Let

\[
 D_m(r)=\det(\mu_{r+i+j})_{0\leq i,j<m}.
\]

Endpoint reversal gives

\[
 \mu_d=a_M\sum_{k=0}^{M}(-1)^k\rho_k(M-k)^d,
 \qquad a_M={\Gamma(66N+1)\over118N}.             \tag{2.1}
\]

In the Gram determinant, replace the polynomial basis

\[
 1,M-k,(M-k)^2,\ldots
\]

by (1,k,k^2,\ldots).  The two triangular basis determinants have the
same sign and cancel.  Therefore

\[
 \boxed{
 D_m(r)=a_M^m
 \det\bigl(\theta^{i+j}G_r(1)\bigr)_{0\leq i,j<m}.} \tag{2.2}
\]

Combining (2.2) with Note 1945, the entire noncancellation theorem is
equivalent to the finite Euler-Wronskian sign condition

\[
 (-1)^{\binom m2}
 \det\bigl(\theta^{i+j}G_r(1)\bigr)>0,
 \quad1\leq m\leq4N,quad0\leq r\leq10N-2m.       \tag{2.3}
\]

This places the problem inside the discrete-Pearson/hypergeometric
tau-function framework, while keeping the exact finite boundary.

## 3. The Pearson equation and its boundary term

Writing (c_k=(-1)^k\rho_k), the coefficients obey

\[
 (66N-k)(118N-k-1)c_{k+1}+(118N-k)c_k=0.          \tag{3.1}
\]

Thus (G_0) satisfies the second-order discrete-Pearson differential
identity obtained by summing (3.1).  It is inhomogeneous at degree
(M): the omitted coefficient (c_{M+1}) produces a genuine boundary
term.  Standard generalized-Meixner Toda equations therefore provide
recurrences for (2.2), but do not by themselves prove its sign at the
negative fugacity encoded by (c_k).

Equation (3.1), rather than mere monotonicity of adjacent ratios, is the
structure that a successful comparison theorem must preserve.

## 4. The bottom Wronskian layer is positive at every scale

For every (r\geq0), set

\[
 b_k=\rho_k(M-k)^r.
\]

For (0\leq k<M),

\[
 {b_{k+1}\over b_k}
 ={118N-k\over(66N-k)(118N-k-1)}
 \left({M-k-1\over M-k}\right)^r<1,              \tag{4.1}
\]

with the last factor interpreted as (1) when (r=0).  Indeed, on
the whole finite support the two denominator factors in (4.1) dominate
the numerator strictly.  Hence (b_0>b_1>\cdots\geq0), and pairing
successive terms in the finite alternating sum gives

\[
 \boxed{E_1(r)=\mu_r=a_M\sum_{k=0}^{M}(-1)^kb_k>0
 \quad(r\geq0).}                                  \tag{4.2}
\]

This proves the entire bottom layer required by Note 1945.  The next
unproved layer begins with the strict Turan inequalities

\[
 \mu_{r+1}^2>\mu_r\mu_{r+2}.                      \tag{4.3}
\]

## 5. A monotone-ratio Meixner comparison is false in general

The attractive geometric model cannot be extended using only bounds or
monotonicity of adjacent ratios.  On the support (k=0,1,2,3), take

\[
 (w_0,w_1,w_2,w_3)=\left(1,{1\over10},{1\over100},{1\over500}\right).
\]

Its ratios are

\[
 {1\over10},{1\over10},{1\over5},
\]

so they are nondecreasing and all smaller than one.  Nevertheless, for
the signed measure ((-1)^kw_k), its order-three reversed Hankel
determinant is

\[
 (-1)^3\det\left(\sum_{k=0}^3(-1)^kw_kk^{i+j}
 \right)_{0\leq i,j<3}
 =-{311\over125000}<0.                            \tag{5.1}
\]

Thus the proposed all-purpose adjacent-ratio sandwich is false.  Any
Meixner deformation proof of (2.3) must use the exact rational Pearson
law (3.1), its remote endpoint, and the restricted ((m,r)) triangle.

The next concrete target is (4.3) on
(0\leq r\leq10N-4), preferably as the first sign-preserving step of
the Pearson Wronskian recurrence.  Only after that should one attempt
the higher Dodgson layers.

Run

    python tools/check-note1946-hypergeometric-wronskian.py
