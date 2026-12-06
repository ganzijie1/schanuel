# Note 1970. Complementary Vandermonde turns all pairs into higher Turan determinants

## 1. A nullspace of arbitrary codimension

Fix integers (m\ge1), (d\ge1), and put

\[
 K=m+d,\qquad n=K-1=m+d-1.                       \tag{1.1}
\]

On the nodes (0,\ldots,n), let (V) be the ((m+d)\times m) monomial
evaluation matrix,

\[
 V_{k,j}=k^j\qquad(0\le k\le n,\ 0\le j<m).      \tag{1.2}
\]

Put

\[
 u_k=(-1)^k{n\choose k}.                          \tag{1.3}
\]

The (d) columns

\[
 (u_kk^a)_{k=0}^n,\qquad 0\le a<d,               \tag{1.4}
\]

span the nullspace of (V^T).  Indeed, their scalar products with the
columns of (V) are finite differences of polynomials of degree at most

\[
 (m-1)+(d-1)=n-1.                                 \tag{1.5}
\]

This is the arbitrary-codimension version of the two columns used in
Note 1966.

## 2. Exact complementary minors

For an ordered subset (S\subset\{0,\ldots,n\}) of size (m), write
(T=S^c), so (|T|=d), and let

\[
 \Delta(S)=\prod_{p<q,\ p,q\in S}(q-p).           \tag{2.1}
\]

Complementary-minor duality applied to (V) and (1.4) gives

\[
 \boxed{
 \Delta(S)^2=C_{m,d}^2\Delta(T)^2
 \prod_{t\in T}{n\choose t}^2,}                  \tag{2.2}
\]

where the exact positive constant is

\[
 \boxed{
 C_{m,d}={\displaystyle\prod_{j=1}^{m-1}j!\over
 \displaystyle\left(\prod_{j=1}^{d-1}j!\right)
 \prod_{t=m}^{n}{n\choose t}}.}                  \tag{2.3}
\]

To fix the normalization, take (S=\{0,\ldots,m-1\}) and
(T=\{m,\ldots,n\}).  Their Vandermonde products are respectively
(\prod_{j=1}^{m-1}j!) and (\prod_{j=1}^{d-1}j!), which gives (2.3).
For (d=2), formula (2.3) becomes (C_{m,2}=\Delta_m/(m+1)), recovering
Note 1966.

## 3. Exact Hankel determinant identity

Let

\[
 w_k=(-1)^k\rho_k,
 \qquad
 G_K=V^T\operatorname{diag}(w_0,\ldots,w_n)V.     \tag{3.1}
\]

For the endpoint parameters

\[
 x=66N,\qquad B=118N,\qquad
 \rho_k={1\over x^{\underline k}}{B\over B-k},    \tag{3.2}
\]

define

\[
 Q_n(z)=\left(1-{\theta\over B}\right)
 {}_3F_1\!\left(\begin{matrix}-n,-n,-x\\1\end{matrix};z\right)
 =\sum_{k=0}^na_kz^k,                             \tag{3.3}
\]

so that

\[
 a_k={(-1)^k\binom nk^2\over\rho_k}
 =(-1)^k{n\choose k}^2x^{\underline k}{B-k\over B}. \tag{3.4}
\]

Put

\[
 \mu_j=\theta^jQ_n(1)=\sum_{k=0}^na_kk^j,
 \qquad
 \mathcal H_d(Q_n)=\det(\mu_{i+j})_{0\le i,j<d}. \tag{3.5}
\]

Cauchy--Binet and (2.2) give, without an omitted factorial,

\[
\begin{split}
 \det G_K
 &=\left(\prod_{k=0}^nw_k\right)C_{m,d}^2
 \sum_{|T|=d}\Delta(T)^2\prod_{t\in T}a_t\\
 &=\left(\prod_{k=0}^nw_k\right)C_{m,d}^2
 \mathcal H_d(Q_n).                              \tag{3.6}
\end{split}
\]

Since (\rho_k>0), this is equivalently

\[
 \boxed{
 \det G_{m+d}=(-1)^{n(n+1)/2}C_{m,d}^2
 \left(\prod_{k=0}^n\rho_k\right)\mathcal H_d(Q_n).} \tag{3.7}
\]

Equation (3.7) is the exact arbitrary-pair extension of the
two-particle formula in Note 1966.

## 4. The required higher Turan sign

The initial (m)-node determinant has sign

\[
 (-1)^{m(m-1)/2}.                                 \tag{4.1}
\]

For an even codimension (d=2r), the parity identity

\[
 {n(n+1)-m(m-1)\over2}
 ={d(2m+d-1)\over2}\equiv r\pmod2               \tag{4.2}
\]

shows that preservation of the alternating inertia through the first
(r) pairs is exactly

\[
 \boxed{(-1)^r\mathcal H_{2r}(Q_{m+2r-1})>0.}     \tag{4.3}
\]

Equivalently, after expanding the moment determinant,

\[
 \boxed{
 (-1)^r\sum_{0\le t_1<\cdots<t_{2r}\le n}
 (-1)^{t_1+\cdots+t_{2r}}
 \Delta(t_1,\ldots,t_{2r})^2
 \prod_{i=1}^{2r}{n\choose t_i}^2
 x^{\underline{t_i}}{B-t_i\over B}>0.}           \tag{4.4}
\]

This is now the single remaining scalar inequality for arbitrary
paired truncations.  For (r=1), it is exactly Note 1967.

## 5. Positive real zeros are not enough

Note 1967 proves that every (Q_n) in (3.3) has only positive real
zeros.  That fact alone cannot prove (4.3) for (r\ge2).  Consider

\[
 R(z)=\left(z-{1\over4}\right)
       \left(z-{3\over8}\right)
       \left(z-{5\over2}\right)
       \left(z-{11\over4}\right).                \tag{5.1}
\]

Its four roots are distinct and positive, and

\[
 R(z)={165\over256}-{613\over128}z
       +{41\over4}z^2-{47\over8}z^3+z^4.         \tag{5.2}
\]

Nevertheless its fourth theta-moment Hankel determinant is

\[
 \boxed{
 \det(\theta^{i+j}R(1))_{0\le i,j<4}
 =-{1122921\over65536}<0,}                        \tag{5.3}
\]

whereas (4.3) would require the positive sign for (r=2).  Thus even
simple positive real-rootedness, strict coefficient alternation, and
the ordinary Laguerre inequalities do not control the higher Hankel
signs.

## 6. What extra structure remains available

The present family is much narrower than arbitrary positive-rooted
polynomials.  It is obtained from the Legendre polynomial

\[
 \sum_{k=0}^n(-1)^k{n\choose k}^2z^k             \tag{6.1}
\]

by two explicit Schur--Szego diagonal multipliers,

\[
 x^{\underline k},\qquad 1-{k\over B}.            \tag{6.2}
\]

Its coefficient magnitudes (c_k=(-1)^ka_k>0) have the exact ratio

\[
 \boxed{
 {c_{k+1}\over c_k}
 =\left({n-k\over k+1}\right)^2
 (x-k){B-k-1\over B-k}.}                         \tag{6.3}
\]

Equations (6.1)--(6.3), not positive-rootedness by itself, are the
additional data available for (4.4).  They suggest three precise next
routes:

1. a sign-reversing involution or paired dominance proof for the
   discrete Selberg sum (4.4), using the rational ratio (6.3);
2. a higher-order Schur--Szego theorem showing that these two specific
   multipliers preserve the sign-regular theta-Hankel cone generated
   by (6.1);
3. a multiple-orthogonality/continued-fraction realization of the
   terminating ({}_3F_1) whose normality determinants are (3.5).

No all-(r) proof of (4.3) is claimed here.  Exact rational checks give
the required sign for (N\le3), every (m\le4N), and every even
(d\le10) in range.  The reduction (3.7) and counterexample (5.3) show
precisely why Note 1967 does not automatically iterate: the missing
theorem is higher sign-regularity of the special Legendre multiplier
orbit, equivalently the one explicit scalar inequality (4.4).

Run

    python tools/check-note1970-higher-turan.py

