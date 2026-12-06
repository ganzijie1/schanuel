# Note 1966. Paired Neville reduces the first block to one reverse Turan inequality

## 1. The exact block factor at every stage

Fix (m), put (w_k=(-1)^k\rho_k), and work in the Lagrange basis on
(0,\ldots,m-1).  Thus

\[
 \ell_j(k)=\prod_{0\le i<m, i\ne j}{k-i\over j-i},\qquad
 \ell(k)=(\ell_0(k),\ldots,\ell_{m-1}(k))^T .
\]

After (2r) tail nodes have been adjoined, set

\[
 K=m+2r,\qquad
 G_K=\sum_{k=0}^{K-1}w_k\ell(k)\ell(k)^T,
 \qquad U_K=(\ell(K),\ell(K+1)),                  \tag{1.1}
\]

and (C_K=\operatorname{diag}(w_K,w_{K+1})).  Whenever (G_K) is
invertible, the exact paired Neville factor is

\[
 \boxed{
 \Phi_r={\det G_{K+2}\over\det G_K}
 =\det\!\left(I_2+C_KU_K^TG_K^{-1}U_K\right).}   \tag{1.2}
\]

Writing the signed reproducing kernel as

\[
 R_K(x,y)=\ell(x)^TG_K^{-1}\ell(y),              \tag{1.3}
\]

gives the completely scalar form

\[
\begin{split}
 \Phi_r={}&(1+w_KR_K(K,K))(1+w_{K+1}R_K(K+1,K+1))\\
 &-w_Kw_{K+1}R_K(K,K+1)^2 .                     \tag{1.4}
\end{split}
\]

This is the requested exact factor after all preceding pairs, not a
factor computed against the original diagonal block.

## 2. Positivity is exactly inertia restoration

The two new weights have opposite signs, so (C_K^{-1}) has inertia
((1,1)).  Haynsworth additivity applied to

\[
 S_r=C_K^{-1}+U_K^TG_K^{-1}U_K                  \tag{2.1}
\]

gives

\[
 \operatorname{Inertia}(G_{K+2})-
 \operatorname{Inertia}(G_K)
 =\operatorname{Inertia}(S_r)-\operatorname{Inertia}(C_K^{-1}). \tag{2.2}
\]

Moreover

\[
 \Phi_r=\det(C_K)\det(S_r),\qquad \det(C_K)<0.  \tag{2.3}
\]

For a real symmetric (2\times2) matrix, negative determinant is
equivalent to inertia ((1,1)).  Consequently

\[
 \boxed{\Phi_r>0\quad\Longleftrightarrow\quad
 \text{the pair }(K,K+1)\text{ preserves the inertia}.}   \tag{2.4}
\]

Thus it is not necessary to control the signs of the two scalar Neville
pivots separately.  At (N=6,m=24) both scalar pivots are negative, but
their positive product is precisely the inertia-restoring event.

## 3. The first pair has a complementary two-particle formula

For (r=0), there is a sharper closed reduction.  Use monomial rows

\[
 v(k)=(1,k,\ldots,k^{m-1})
\]

on the (m+2) nodes (0,\ldots,m+1).  The two columns

\[
 u_k=(-1)^k{m+1\choose k},\qquad k u_k            \tag{3.1}
\]

span the nullspace of the transpose of the evaluation matrix, by the
finite-difference identities through degree (m).  Complementary-minor
duality therefore gives, for (S^c=\{p,q\}),

\[
 \det(v(k))_{k\in S}^{,2}
 ={\Delta_m^2\over(m+1)^2}
 {m+1\choose p}^{\!2}{m+1\choose q}^{\!2}(q-p)^2, \tag{3.2}
\]

where

\[
 \Delta_m=\prod_{d=1}^{m-1}d! .                 \tag{3.3}
\]

The constant in (3.2) is fixed by
(S=\{0,\ldots,m-1\}), whose complementary minor is
(-(m+1)).

Put (n=m+1) and

\[
 b_k={\binom nk^2\over\rho_k},\qquad
 B_d=\sum_{k=0}^{n}(-1)^k b_k k^d\quad(d=0,1,2). \tag{3.4}
\]

Cauchy--Binet, followed by (3.2), now yields the exact first-pair
factor

\[
\boxed{
 \Phi_0=-{\rho_m\rho_{m+1}\over(m+1)^2}
 \sum_{0\le p<q\le m+1}(-1)^{p+q}b_pb_q(q-p)^2
 =-{\rho_m\rho_{m+1}\over(m+1)^2}(B_0B_2-B_1^2).} \tag{3.5}
\]

There is no omitted positive normalization in (3.5).  In particular,

\[
 \boxed{\Phi_0>0\quad\Longleftrightarrow\quad
 B_1^2>B_0B_2.}                                  \tag{3.6}
\]

This is a single strict reverse-Turan inequality for an explicit finite
sequence.  It is also the exact two-particle alternating Cauchy--Binet
sum; no matrix inverse remains.

## 4. Specialization to the endpoint weights

Here

\[
 A=66N+1,\qquad L=59N,\qquad
 \rho_k={(A-k-1)!\over(A-1)!}{2L\over2L-k}.       \tag{4.1}
\]

Hence

\[
 (-1)^kb_k={m+1\choose k}^{\!2}(1-A)_k
 \left(1-{k\over2L}\right).                    \tag{4.2}
\]

If \(\theta=z\,d/dz\), define the terminating polynomial

\[
 Q(z)=\left(1-{\theta\over2L}\right)
 {}_3F_1\!\left(\begin{matrix}-n,-n,1-A\\1\end{matrix};z\right),
 \qquad n=m+1.                                   \tag{4.3}
\]

Then (B_d=(\theta^dQ)(1)), and the entire first-pair theorem is the
one explicit inequality

\[
 \boxed{(\theta Q(1))^2>Q(1)\theta^2Q(1),
 \qquad 1\le m\le4N.}                           \tag{4.4}
\]

This formulation exposes a plausible Hahn/dual-Hahn or terminating
hypergeometric route.  Direct symbolic expansion in (A,L) produces
large irreducible-looking numerators already for small (m); it does
not reveal a useful coefficientwise-positive factorization.

## 5. What is proved and what is still open

Equations (1.2)--(2.4) rigorously identify every paired Schur factor and
show that its positivity is exactly the required inertia preservation.
Equation (3.5) rigorously reduces the first pair, for every (N,m), to
the single inequality (3.6), equivalently (4.4).

The all-(N), (m\le4N) proof of (4.4) is **not** supplied here.  Exact
rational checks find (Phi_0>0) for every

\[
 1\le N\le20,\qquad1\le m\le4N,                 \tag{5.1}
\]

including the scalar-pivot failure (N=6,m=24), but (5.1) is evidence,
not an induction.  The remaining first-pair gate is now sharply isolated:
prove the reverse-Turan inequality (4.4), preferably from a contiguous
relation or an indefinite orthogonality theorem for the terminating
({}_3F_1).  After that, the genuinely new difficulty is to propagate the
same sign through the kernels (R_K) in (1.4) for (r\ge1).

Run

    python tools/check-note1966-paired-neville.py
