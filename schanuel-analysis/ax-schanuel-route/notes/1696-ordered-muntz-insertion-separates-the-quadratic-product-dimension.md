# Note 1696. Ordered Müntz insertion avoids the quadratic product dimension

## 1. Verdict

For one increasing-frequency insertion, the generalized Vandermonde
quotient is a monic highest-frequency Müntz remainder \(R\), while the
Cauchy quotient is an ordinary product \(P\). Treating \(PR\) as one
function system is genuinely bad: its generic dimension is \((d+1)^2\).

The full same-interval Markov--Newman inequality gives the escape. It yields
a lower bound for \(\|R\|_\infty\); at an almost-maximizing interior point
the same derivative bound forces polynomial distance from every zero. Hence
\(P\ge\operatorname{poly}(T)^{-d}\) there, and a short neighborhood gives

\[
 \int_J w(y)|P_{\mathbf s}(y)R_{\mathbf s}(y)|\,dy
 \ge \exp\{-O_\alpha(d\log T)-\Omega_J\}.
\tag{1.1}
\]

Here \(J\Subset(0,\infty)\) is fixed after scaling \(x=1\), and
\(\inf_Jw\ge e^{-\Omega_J}\). No \(d\)-particle compact-mass theorem and no
Müntz Remez lemma is needed. The remaining analytic condition is the scalar
weight bound on a compatible fixed interval.

## 2. Exact remainder and the bad product dimension

For \(0<s_1<\cdots<s_d\) and
\(\beta_1<\cdots<\beta_d<\gamma\), define

\[
 R_{\mathbf s}(y)=
 {\det(u_i^{\lambda_j})_{
 u_1=s_1,\ldots,u_d=s_d,u_{d+1}=y;\
 \lambda_1=\beta_1,\ldots,\lambda_d=\beta_d,\lambda_{d+1}=\gamma}
 \over
 \det(s_i^{\beta_j})_{1\le i,j\le d}}.
\tag{2.1}
\]

Expansion along the last row gives

\[
 R_{\mathbf s}(y)=y^\gamma+\sum_{j=1}^dc_jy^{\beta_j},
 \qquad R_{\mathbf s}(s_i)=0.
\tag{2.2}
\]

For an arithmetic progression this becomes

\[
 R_{\mathbf s}(y)=
 y^{\beta_1}\prod_{i=1}^d(y^\delta-s_i^\delta).
\tag{2.3}
\]

For fixed \(x>0\), set

\[
 P_{\mathbf s}(y)=\prod_{i=1}^d{y-s_i\over x+s_i},\qquad
 r_i={s_i\over x+s_i},\qquad z={y\over x+y}.
\tag{2.4}
\]

Then

\[
 P_{\mathbf s}(y)=(1-z)^{-d}\prod_{i=1}^d(z-r_i).
\tag{2.5}
\]

Multiplication by the degree-\(d\) polynomial produces

\[
 z^{\beta_j+k}(1-z)^{-\beta_j},
 \qquad 1\le j\le d+1,\quad0\le k\le d.
\tag{2.6}
\]

For generic nonintegral frequencies these \((d+1)^2\) functions are
independent. Thus a direct product-space Remez argument really pays \(d^2\).

## 3. Published same-interval theorem

Benko, Erdélyi and Szabados, Theorem 2.1 of *The full Markov--Newman
inequality for Müntz polynomials on positive intervals*, Proc. Amer. Math.
Soc. 131 (2003), 2385--2391, DOI
10.1090/S0002-9939-03-06980-6, prove that for arbitrary distinct real
\(\lambda_0,\ldots,\lambda_n\), \(0<a<b\), and
\(Q\in\operatorname{span}\{y^{\lambda_j}\}\),

\[
 {\|yQ'(y)\|_{[a,b]}\over\|Q\|_{[a,b]}}
 \le 11\sum_{j=0}^n|\lambda_j|
 +{128(n+1)^2\over\log(b/a)}.
\tag{3.1}
\]

There is no sign, gap, or growth hypothesis on the exponents, and the two
norms use the same closed interval. The author PDF and extracted text are
archived as tmp/newman3.pdf and tmp/newman3.txt.

## 4. Highest-coefficient extraction

Let \(D=y\,d/dy\) and

\[
 L=\prod_{j=1}^d(D-\beta_j),\qquad
 \Delta=\prod_{j=1}^d(\gamma-\beta_j).
\tag{4.1}
\]

Then exactly \(LR=\Delta y^\gamma\). Every intermediate result of applying
the factors of \(L\) is a Müntz polynomial with a subset of the original
exponents. On \(J=[a,b]\), (3.1) therefore gives

\[
 \|(D-\beta_k)Q\|_J\le A_J\|Q\|_J,
\quad
 A_J=12\sum_{j=1}^d|\beta_j|+12|\gamma|
 +{128(d+1)^2\over\log(b/a)}.
\tag{4.2}
\]

Iteration yields

\[
 \|R\|_J\ge{\Delta\,\|y^\gamma\|_J\over A_J^d}.
\tag{4.3}
\]

If \(\gamma-\beta_j\ge T^{-C}\), the frequencies and \(d\) are bounded by
a fixed power of \(T\), and \(\gamma=O_\alpha(\sqrt d)\), then

\[
 \|R\|_J\ge\exp\{-O_\alpha(d\log T)\}.
\tag{4.4}
\]

Only the \(d\) highest-column gaps occur; no pairwise \(d^2\) gap product
appears.

## 5. Maximum point, endpoints, and every root

Scale \(y,s_i\) by \(x\), so \(x=1\). Put

\[
 K_J=11\sum_{j=1}^{d+1}|\lambda_j|
 +{128(d+1)^2\over\log(b/a)}.
\tag{5.1}
\]

Let \(M=\|R\|_J\). If a maximizing point is an endpoint, move it inward by
\(c_J/K_J\). Equation (3.1), with \(c_J\) small enough, gives a point
\(y_0\) satisfying

\[
 |R(y_0)|\ge M/2,\qquad
 \operatorname{dist}(y_0,\partial J)\ge c_J/K_J.
\tag{5.2}
\]

If \(s_i\in J\), the mean value theorem and
\(\|R'\|_J\le K_JM/a\) give

\[
 |y_0-s_i|\ge c_J/K_J.
\tag{5.3}
\]

For \(s_i\notin J\), (5.2) handles roots near an endpoint; roots far from
\(J\) satisfy \(|y_0-s_i|/(1+s_i)\ge c_J\). Hence, uniformly for every
positive root and without root separation,

\[
 {|y_0-s_i|\over1+s_i}\ge{c_J\over K_J},\qquad
 |P_{\mathbf s}(y_0)|\ge(c_J/K_J)^d.
\tag{5.4}
\]

This remains valid when roots collide.

## 6. Local integral

Take \(\rho=c_J/(dK_J)\), using a one-sided neighborhood if necessary.
The Markov--Newman derivative bound keeps \(|R|\ge M/4\). Moreover,

\[
 {d\over dy}\log|P_{\mathbf s}(y)|
 =\sum_{i=1}^d{1\over y-s_i}.
\tag{6.1}
\]

Equations (5.3)--(5.4) and the extra factor \(d\) in \(\rho\) keep the
product of ordinary factors within an absolute exponential factor. Thus on
an interval of length at least \(c_J/(dK_J)\),

\[
 |RP|\ge c^d M K_J^{-d}.
\tag{6.2}
\]

If \(\inf_Jw\ge e^{-\Omega_J}\), (4.4) and (6.2) imply (1.1). The ordinary
factors cost \(d\log K_J=O(d\log T)\); the interval length costs only
\(\log(dK_J)=O(\log T)\). There is no hidden \(d^2\) loss.

## 7. Economical order and Bareiss

For

\[
 {\cal E}_r=\{i+j\alpha:0\le i,j<r\},
\tag{7.1}
\]

the \(k\)-th increasing element satisfies
\(\beta_k\ll_\alpha\sqrt{k}\). If \(\alpha\) is algebraic of degree \(m\),
the norm argument gives

\[
 |p+q\alpha|\gg_\alpha r^{-(m-1)}
 \quad(0<\max(|p|,|q|)<r).
\tag{7.2}
\]

Thus the economical prefix has polynomial frequency range and separation.
Both matter: \(y^\varepsilon-s^\varepsilon\) is tiny for exponentially
small \(\varepsilon\), while a common shift gives \(y^H(y-s)\).

Let \(P_0\) be the original base and \(e_1<e_2<\cdots\) the extra columns
in global frequency order. The sets

\[
 P_0\subset P_0\cup\{e_1\}\subset
 P_0\cup\{e_1,e_2\}\subset\cdots
\tag{7.3}
\]

remain nested even when old and new columns interleave. A fixed global
ordering changes a block-order determinant only by its explicit permutation
sign. Desnanot--Jacobi and Bareiss require nested index sets, not contiguous
indices. Global sorting therefore does not alter the original base or break
exact division.

## 8. Status

For the one-column insertion, the missing one-variable analytic lemma is now
supplied by the published full Markov--Newman theorem. The outstanding
condition is to verify the actual normalized scalar weight lower bound on
the interval compatible with projective scaling, then join (1.1) to the
existing arithmetic height transfer.

tools/check-muntz-column-insertion.py verifies the determinant remainder,
the arithmetic-progression factorization, the Möbius identity, the generic
\((d+1)^2\) product dimension, the frequency obstructions, and global-sort
compatibility with nested Bareiss identities. Neither the anchored Gel'fond
statement nor Schanuel's conjecture is claimed here.
