# Note 1890. The mixed \(e+\pi\) kernel is a positive Laguerre measure

## 1. The endpoint functional is an honest measure

Recall Note 1888's functionals

\[
 Q_P(x)=\sum_{j=0}^{\deg P}(-1)^jP^{(j)}(x),
 \qquad A(P)=Q_P(1),                                      \tag{1.1}
\]

\[
 \Lambda(P)=\int_0^1P(x)e^x\,dx+\pi A(P)
            =A(P)(e+\pi)-Q_P(0).                         \tag{1.2}
\]

The apparently infinite-order endpoint functional has the exact positive
Laplace representation

\[
 \boxed{A(P)=\int_{-\infty}^{1}P(x)e^{x-1}\,dx.}          \tag{1.3}
\]

Indeed, integration by parts terminates after \(\deg P+1\) steps and gives
exactly (1.1).  Equivalently,

\[
 A(x^m)=(-1)^m {!m},                                      \tag{1.4}
\]

where \(!m\) is the derangement number; these are the moments of \(1-Y\)
for an exponential random variable \(Y\).

Consequently \(\Lambda\) is integration against the positive measure

\[
 \boxed{
 d\mu(x)=e^x\mathbf1_{[0,1]}(x)\,dx
       +\pi e^{x-1}\mathbf1_{(-\infty,1]}(x)\,dx.}        \tag{1.5}
\]

The Cauchy kernel \(4/(1+u^2)\) in Note 1888 contributes only its scalar
mass

\[
 4\int_0^1{du\over1+u^2}=\pi.                             \tag{1.6}
\]

It does not couple the polynomial variable \(x\) to \(u\).

## 2. Exact Andreief representation

For polynomial families \(P_0,\ldots,P_{n-1}\) and
\(\psi_0,\ldots,\psi_{n-1}\), Andreief's identity gives

\[
 \boxed{
 \det\bigl(\Lambda(P_r\psi_k)\bigr)_{r,k<n}
 ={1\over n!}\int_{\mathbf R^n}
   \det(P_r(x_j))_{r,j}
   \det(\psi_k(x_j))_{k,j}
   \prod_{j=1}^n d\mu(x_j).}                             \tag{2.1}
\]

All moments exist because the only unbounded component has exponential
decay at \(-\infty\).

Writing \(\mu=\mu_0+\pi\nu\), where

\[
 d\mu_0=e^x\mathbf1_{[0,1]}dx,
 \qquad d\nu=e^{x-1}\mathbf1_{(-\infty,1]}dx,             \tag{2.2}
\]

expands (2.1) into subsets of variables assigned to \(\mu_0\) and \(\nu\).
For \(P_r=\psi_r\), every term is nonnegative.  Thus the two kernels do not
produce a cancellation determinant analogous to a Cauchy alternant; they
produce one positive Gram determinant.

## 3. The Vandermonde square is present

Suppose

\[
 \deg P_r=\deg\psi_r=r,
 \qquad \operatorname {lc}(P_r)=a_r,
 \qquad \operatorname {lc}(\psi_r)=b_r.                   \tag{3.1}
\]

Then

\[
 \det(P_r(x_j))=\left(\prod_{r<n}a_r\right)\Delta(x),
 \qquad
 \det(\psi_r(x_j))=\left(\prod_{r<n}b_r\right)\Delta(x), \tag{3.2}
\]

so

\[
 \boxed{
 \det\bigl(\Lambda(P_r\psi_k)\bigr)
 =\left(\prod_{r<n}a_rb_r\right)D_n(\mu),}                \tag{3.3}
\]

where

\[
 D_n(\mu)={1\over n!}\int\Delta(x)^2\prod_jd\mu(x_j)>0.  \tag{3.4}
\]

Thus the desired quadratic Vandermonde interaction exists exactly.  But
all lower coefficients of the chosen Hermite, Chebyshev, Rodrigues or Pade
polynomials disappear from the determinant.  In the complete consecutive
degree flag they cannot improve its real size.

## 4. The Laguerre component forces growth

Under \(y=1-x\), the measure \(\nu\) becomes \(e^{-y}dy\) on
\([0,\infty)\).  Its monic orthogonal polynomials are translated monic
Laguerre polynomials, with squared norms

\[
                         h_j=(j!)^2.                       \tag{4.1}
\]

Therefore

\[
 \boxed{D_n(\nu)=\prod_{j=0}^{n-1}(j!)^2.}                \tag{4.2}
\]

Since \(\mu\ge\pi\nu\), Gram-matrix monotonicity gives

\[
 \boxed{
 D_n(\mu)\ge\pi^n\prod_{j=0}^{n-1}(j!)^2.}               \tag{4.3}
\]

For integral \(P_r,\psi_r\) satisfying (3.1), nonzero leading coefficients
have \(|a_rb_r|\ge1\).  Hence

\[
 \left|\det\bigl(\Lambda(P_r\psi_k)\bigr)\right|
 \ge\pi^n\prod_{j=0}^{n-1}(j!)^2.                         \tag{4.4}
\]

Barnes--Stirling asymptotics give

\[
 \log D_n(\mu)
 \ge n^2\log n-\frac32n^2+O(n\log n).                    \tag{4.5}
\]

The raw determinant therefore has superquadratic logarithmic growth, not
an upper bound \(-cn^2+o(n^2)\).

Divided powers \(x^r/r!\) cancel the product in (4.3), leaving at least
\(\pi^n\); clearing their denominators restores the factorial product.
Thus normalization does not create an arithmetic quadratic gain.

## 5. Neither finite rank nor a contour changes the conclusion

Formally one may write

\[
 A=\sum_{j\ge0}\delta_1^{(j)}                              \tag{5.1}
\]

on polynomials, since \(\delta_1^{(j)}(P)=(-1)^jP^{(j)}(1)\).
This is not a finite-order distribution on general smooth test functions,
and it obscures the positive measure (1.3).

Nor is \(A(P\psi)\) a rank-one pairing.  Already on
\(\operatorname {span}(1,x)\),

\[
 \bigl(A(x^{r+k})\bigr)_{0\le r,k<2}
 =\begin{pmatrix}1&0\\0&1\end{pmatrix}.                  \tag{5.2}
\]

In every dimension its Hankel determinant is (4.2), hence nonzero.  The
endpoint term has infinite rank.

Residues at \(u=\pm i\) can rewrite (1.6), but the residue variable is
independent of \(P\).  After taking the residue it again gives the scalar
\(\pi\) multiplying the full-rank measure \(\nu\).  It cannot create
pairwise factors \(1/(x_i+x_j)\), \(1/(1-x_ix_j)\), or a Cauchy determinant.

## 6. Exact no-go and possible escapes

For the natural complete degree flag, (3.3)--(4.4) are a strict no-go:

\[
 \deg P_r=\deg\psi_r=r,\quad P_r,\psi_r\in\mathbf Z[x]
 \quad\Longrightarrow\quad
 \log|\det\Lambda(P_r\psi_k)|
 \ge n^2\log n-O(n^2).                                   \tag{6.1}
\]

Thus the mixed kernel does generate a Vandermonde square, but it generates
Laguerre repulsion and factorial growth rather than quadratic decay.  No
choice of lower coefficients within this flag can change the determinant.

An escape must leave at least one hypothesis of (6.1): use nonconsecutive
Ferrers degrees, different row and column flags whose alternants contain
sign-changing Schur factors, derivatives/confluent functionals not reducible
to the same positive moment measure, or a signed kernel that genuinely
couples two integration variables.  Each escape loses the automatic
positive nonvanishing of (3.4) and needs a new arithmetic denominator
theorem.  The kernel \(4/(1+x^2)\) by itself supplies none of them.

Run

    python tools/check-note1890-mixed-e-pi-andreief.py

The checker verifies the endpoint moment representation, derangement
moments, Andreief determinants in finite ranks, exact Laguerre Hankel
determinants, change-of-basis invariance, infinite rank, and the factorial
growth ledger.  It does not rule out nonconsecutive or sign-indefinite
mixed packets and does not prove irrationality of \(e+\pi\).
