# Note 1974. The actual ray is a contiguous Hankel pencil

## 1. The endpoint ratio removes the generic two-variable obstruction

Put

\[
 F_K(z)=\sum_{k=0}^n(-1)^k\binom nk^2K^{\underline k}z^k.
                                                                    \tag{1.1}
\]

On the actual endpoint ray

\[
 c={59K\over33},\qquad K=n+u,qquad 33v=26n+59u,             \tag{1.2}
\]

the Euler-corrected kernel is

\[
 \begin{split}
 Q&=\left(1-{\theta\over c}\right)F_K\\
  &={26\over59}F_K+{33\over59}F_{K-1}.                     \tag{1.3}
 \end{split}
\]

Indeed

\[
 (59K-33k)K^{\underline k}
 =26K K^{\underline k}+33K(K-1)^{\underline k}             \tag{1.4}
\]

and, equivalently,

\[
 (59K-33k)K^{\underline k}
 =59K^{\underline{k+1}}+26kK^{\underline k}.               \tag{1.5}
\]

Thus the actual ray is not a generic specialization of the failed
`(u,v)` monomial cone.  It is a positive contiguous combination of the
two consecutive Laguerre multiplier kernels `F_K,F_(K-1)`.

## 2. Mixed-discriminant formulation

Let

\[
 A_d(K)=\left((\theta^{i+j}F_K)(1)\right)_{0\le i,j<d}.     \tag{2.1}
\]

For formal `a,b`, define

\[
 \mathcal D_{n,d}(K;a,b)=
 (-1)^{d/2}\det\bigl(aA_d(K)+bA_d(K-1)\bigr)               \tag{2.2}
\]

for even `d`.  The actual determinant, up to the positive factor
`59^(-d)`, is `mathcal D(K;26,33)`.

Exact expansion suggests the stronger contiguous compound conjecture

\[
 \mathcal D_{n,d}(n+u;a,b)\in\mathbb Z_{>0}[u,a,b]          \tag{2.3}
\]

for even `d>=4`.  It contains the pure endpoint cases `a^d` and `b^d`,
so it is genuinely stronger than positivity on the single numerical
ray.  As in the earlier coefficient cone, `d=2` is exceptional and is
handled by the separate reverse-Turan theorem.

## 3. Exact finite-Jacobi reduction

Let `mu_j(K)=(theta^jF_K)(1)`, put

\[
 A=(\mu_{i+j})_{i,j<d},\qquad
 S=(\mu_{i+j+1})_{i,j<d}.                                  \tag{3.1}
\]

Because

\[
 (K-1)^{\underline k}=\left(1-{k\over K}\right)
 K^{\underline k},                                         \tag{3.2}
\]

one has

\[
 A_d(K-1)=A-{1\over K}S.                                   \tag{3.3}
\]

Whenever `A` is nonsingular, let

\[
 J_d(K)=A^{-1}S,                                             \tag{3.4}
\]

the matrix of multiplication by the node variable compressed to
polynomials of degree below `d` for the signed functional.  Then

\[
 \boxed{
 \det(aA_d(K)+bA_d(K-1))
 =\det A_d(K)\det\left((a+b)I-{b\over K}J_d(K)\right).}      \tag{3.5}
\]

Writing `e_r(J)` for the sum of principal `r x r` minors gives the
individual mixed coefficients

\[
 [a^{d-q}b^q]\det(aA+bA_-)
 =\det A\sum_{r=0}^q
 \binom{d-r}{q-r}{(-1)^r e_r(J)\over K^r}.                 \tag{3.6}
\]

This is the precise missing theorem.  One needs positivity of the
*binomially translated* elementary-minor combinations in (3.6), not
ordinary positive-measure interlacing.  The compressed signed Jacobi
matrix can have nonreal spectrum, so a proof must control its principal
minor polynomial rather than assert that all generalized eigenvalues
are positive.

There is nevertheless a sharp conditional spectral theorem.  Write
the monic formal recurrence as

\[
 xp_j=p_{j+1}+\alpha_jp_j+\beta_jp_{j-1}.                  \tag{3.7}
\]

If

\[
 \beta_j<0\ (1\le j<d),\qquad \alpha_j<K\ (0\le j<d),      \tag{3.8}
\]

then every coefficient of

\[
 (-1)^{d/2}\det(aA_d(K)+bA_d(K-1))                         \tag{3.9}
\]

has the required strict sign, provided the base orientation
`(-1)^(d/2)det A_d(K)>0` is fixed.  Indeed a positive diagonal
similarity sends the Jacobi matrix to

\[
 \operatorname{diag}(\alpha_0,\ldots,\alpha_{d-1})+S,
 \qquad S^T=-S.                                             \tag{3.10}
\]

Hence `I-J/K` is similar to `D+T`, where `D` is positive diagonal and
`T` is real skew-symmetric.  Every principal minor is positive:

\[
 \det(D_I+T_I)=\det(D_I)
 \det(I+D_I^{-1/2}T_ID_I^{-1/2})>0.                        \tag{3.11}
\]

The coefficients of `det(aI+b(D+T))` are sums of these principal
minors.  This also explains the observed nonreal formal zeros: (3.10)
only forces their real parts into the diagonal numerical range, which
is enough here.

Condition (3.8) does **not** identify a viable universal scalar chamber.
Exact counterexamples in Note 1975 have `beta_2>0` and `alpha_0>K`.
Thus the theorem is correct but its hypotheses fail inside the target
family.  At the last recurrence step,
`beta_(d-1)<0` contains the next Hankel sign and is therefore circular
unless it is propagated independently by the Pearson/Christoffel
dynamics.  The useful new target is to prove invariance of
The replacement developed in Note 1975 is a paired `2 x 2` block
Lyapunov chamber, which permits both scalar failures.

## 4. Falling-factorial production structure

Identity (1.5) is positive in the falling-factorial index: it is the
two-band operator

\[
 K^{\underline k}\longmapsto
 59K^{\underline{k+1}}+26kK^{\underline k}.                \tag{4.1}
\]

Products also linearize positively:

\[
 K^{\underline p}K^{\underline q}
 =\sum_{r=0}^{\min(p,q)}
 \binom pr\binom qr r!K^{\underline{p+q-r}}.                \tag{4.2}
\]

Consequently every fixed four-particle term has a nonnegative
falling-factorial production expansion after its parity sign is
removed.  The only cancellation is again the alternating selection of
particles.  Exact checks find the *complete* ray polynomial positive
both in the monomial basis in `u` and in the falling-factorial basis in
`K`; (4.1)--(4.2) explain why a compound production-matrix proof is
plausible, but do not themselves remove the subset parity.

## 5. Evidence and present boundary

An efficient moment-determinant convolution, avoiding the
`O(n^4)` subset enumeration, finds every coefficient of

\[
 33^4c^4H_4\big|_{K=n+u,c=59K/33}
 =\det\left(26A_4(K)+33A_4(K-1)\right)                     \tag{5.1}
\]

positive through `n=200`; the previous exhaustive scan covered every
`n<=100`.  The trivariate mixed polynomial (2.3) is positive in exact
small cases.  No counterexample has been found.

What remains unproved is a signed compound-contiguous theorem asserting
the signs in (3.6), or equivalently a production matrix for the fourth
exterior power of (4.1) after the alternating binomial-square transform.
This is narrower than the false generic `(u,v)` coefficient cone and
matches the actual arithmetic ray exactly.

Run

    python tools/check-note1974-actual-ray-contiguous-pencil.py
