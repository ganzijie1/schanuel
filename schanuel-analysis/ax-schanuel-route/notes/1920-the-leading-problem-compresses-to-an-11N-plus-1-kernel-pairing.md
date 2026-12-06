# Note 1920. The leading problem compresses to an \(11N+1\) kernel pairing

## 1. Complementary-kernel compression

Put

\[
 n=48N,\qquad L=59N,\qquad m=L+1,
 \qquad d=m-n=11N+1.
\]

Let \(\overline U\in\mathbb Q^{n\times m}\) be the monomial endpoint
matrix of Note 1917 and let \(H\in\mathbb Q^{m\times n}\) be the beta
matrix

\[
 H_{r,k}=B(r+b+k+1,q+1).
\]

Choose column bases

\[
 K\in\mathbb Q^{m\times d},\quad \operatorname {im}K=\ker\overline U,
 \qquad
 J\in\mathbb Q^{m\times d},\quad \operatorname {im}J=\ker H^{\mathsf T}.
\]

Assuming the already verified full ranks of \(\overline U\) and \(H\),
elementary complementary-subspace duality gives

\[
 \boxed{
 \det(\overline U H)\ne0
 \iff \det(J^{\mathsf T}K)\ne0.}                     \tag{1.1}
\]

Indeed, \(J^{\mathsf T}K\) is singular exactly when a nonzero vector in
\(\ker\overline U\) is orthogonal to \(\ker H^{\mathsf T}\).  The
orthogonal complement of the latter space is \(\operatorname {im}H\),
so this is exactly
\(\ker\overline U\cap\operatorname {im}H\ne\{0\}\).

Thus the all-scale leading problem has size \(11N+1\), not \(48N\).

## 2. The endpoint kernel is a multiple-orthogonality kernel

Define positive measures

\[
\begin{aligned}
 d\mu_A(t)&=e^{t-1}(1-t)^h\mathbf1_{(-\infty,1]}(t)\,dt,\\
 d\mu_B(t)&=e^t(1-t)^h\mathbf1_{(-\infty,0]}(t)\,dt,\\
 d\mu_E(t)&=e^{t-1}(1-t)^h\mathbf1_{[0,1]}(t)\,dt.
\end{aligned}                                           \tag{2.1}
\]

For \(Q(t)=\sum_{r=0}^L c_rt^r\), the identities behind Notes 1917--1919
give

\[
\begin{aligned}
 \sum_{r=0}^Lc_r(-1)^{r+a}G_h(r+a)
   &=\int t^aQ(t)\,d\mu_A(t),\\
 \sum_{r=1}^Lc_r(-1)^{r+a}F_h(r+a)
   &=\int t^a\bigl(Q(t)-c_0\bigr)\,d\mu_B(t).
\end{aligned}                                           \tag{2.2}
\]

Consequently \(c\in\ker\overline U\) if and only if

\[
\begin{cases}
 \displaystyle\int t^aQ(t)\,d\mu_A(t)=0,
   &19N\le a\le63N-1,\\[3pt]
 \displaystyle\int t^a(Q(t)-c_0)\,d\mu_B(t)=0,
   &59N-1\le a\le63N-2.
\end{cases}                                             \tag{2.3}
\]

There are \(44N+4N=48N\) consecutive moment conditions, leaving the
expected dimension \(11N+1\).

## 3. Offset pairing becomes a compact condition plus rank one

On \(( -\infty,0]\), one has \(d\mu_A=e^{-1}d\mu_B\), and the remaining
part of \(\mu_A\) is \(\mu_E\).  Pairing the common exponents in (2.3)
therefore gives

\[
 \boxed{
 \int_0^1t^aQ(t)\,d\mu_E(t)
 +e^{-1}c_0\int_{-\infty}^0t^a\,d\mu_B(t)=0,
 \quad59N-1\le a\le63N-2.}                            \tag{3.1}
\]

The unpaired \(\mu_A\)-conditions have exponents

\[
 [19N,59N-2]\ \cup\ \{63N-1\},                       \tag{3.2}
\]

exactly \(40N\) conditions.  Formula (3.1) is the polynomial-kernel form
of Note 1919: a strictly positive compact Hausdorff block, altered only
through the single functional \(Q\mapsto Q(0)=c_0\).

## 4. The other kernel is exactly Jacobi orthogonality

A vector \(\lambda=(\lambda_0,\ldots,\lambda_L)\) belongs to
\(\ker H^{\mathsf T}\) precisely when its polynomial
\(\Lambda(t)=\sum_{r=0}^L\lambda_rt^r\) satisfies

\[
 \boxed{
 \int_0^1t^k\Lambda(t)t^b(1-t)^q\,dt=0,
 \qquad0\le k<n.}                                     \tag{4.1}
\]

This is the \(11N+1\)-dimensional high shifted-Jacobi space.  Therefore
the remaining theorem is now exact and small:

> The coefficient pairing between the multiple-orthogonality space
> (2.3), equivalently (3.1)--(3.2), and the high Jacobi space (4.1) is
> nondegenerate for every \(N\ge1\).

This formulation retains the rank-one boundary instead of hiding it in
a large Cauchy--Binet sum.  It is the appropriate point for either an
AT/Nikishin argument or a recurrence/resultant proof.

## 5. Exact modular certificates

The checker constructs both nullspaces over three primes and verifies
\(\det(J^{\mathsf T}K)\ne0\) at the first scales.  Its determinant is
basis-dependent; its nonvanishing is not.

Run

    python tools/check-note1920-kernel-pairing.py

