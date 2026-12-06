# Note 1914. Laguerre-kernel domination closes the reflection-core Catalan $A$-channel Ferrers minors

## 1. The remaining odd-shift problem

Retain the notation of Note 1913:

\[
 G_h(n)=\int_{-1}^{\infty}u^n(1+u)^he^{-(1+u)}\,du .
\]

For $r\ge1$, put

\[
 H_{r,h}(q)=\det\bigl(G_h(q+i+j)\bigr)_{0\le i,j<r}.
\tag{1.1}
\]

If $q$ is even, this is the Gram determinant of
$1,u,\ldots,u^{r-1}$ for a positive measure of infinite support, so it
is strictly positive.  It remains to control odd $q$.

For a real polynomial $P$ of degree at most $g$, split its quadratic
form as

\[
 \begin{aligned}
 \mathcal Q_q(P)
 &=e^{-1}\int_0^\infty u^q(1+u)^he^{-u}P(u)^2\,du\\
 &\quad-e^{-1}\int_0^1v^q(1-v)^he^vP(-v)^2\,dv
 =:\mathcal Q_q^+(P)-\mathcal Q_q^-(P).              \tag{1.2}
 \end{aligned}
\]

The minus sign is the only obstruction when $q$ is odd.

## 2. A Laguerre reproducing-kernel bound

Use first the smaller positive norm

\[
 \|P\|_q^2=\int_0^\infty u^qe^{-u}P(u)^2\,du.
\]

The Laguerre polynomials $L_k^{(q)}$ give the reproducing kernel

\[
 K_g^{(q)}(x,x)=
 \sum_{k=0}^g\frac{k!}{(q+k)!}\bigl(L_k^{(q)}(x)\bigr)^2,
\qquad
 |P(x)|^2\le K_g^{(q)}(x,x)\|P\|_q^2.                \tag{2.1}
\]

For $0\le v\le1$, every term in $L_k^{(q)}(-v)$ is positive and

\[
 \begin{aligned}
 L_k^{(q)}(-v)
 &=\binom{q+k}{k}
   \sum_{j=0}^k
   \frac{(k)_j}{(q+1)_j}\frac{v^j}{j!}\\
 &\le \binom{q+k}{k}\exp\!\left(\frac{kv}{q+1}\right). \tag{2.2}
 \end{aligned}
\]

Consequently

\[
 K_g^{(q)}(-v,-v)
 \le {1\over q!}\sum_{k=0}^g
       \binom{q+k}{k}\exp\!\left(\frac{2k}{q+1}\right). \tag{2.3}
\]

Since $(1+u)^h\ge1$, (2.1)--(2.3) and the beta integral imply

\[
 \mathcal Q_q^-(P)\le \eta_{g,h}(q)\mathcal Q_q^+(P), \tag{2.4}
\]

where

\[
 \boxed{
 \eta_{g,h}(q)=
 {e\,h!\over(q+h+1)!}
 \sum_{k=0}^g\binom{q+k}{k}
        \exp\!\left(\frac{2k}{q+1}\right).}           \tag{2.5}
\]

Thus

\[
 \boxed{q\ \hbox{odd and }\eta_{g,h}(q)<1
 \quad\Longrightarrow\quad
 \mathcal Q_q(P)>0\quad(0\ne P,\ \deg P\le g).}     \tag{2.6}
\]

In particular, every $H_{r,h}(q)$ with $r\le g+1$ is positive.

## 3. The Catalan ratios satisfy the bound with a large margin

At scale $N\ge1$, the Catalan packet has

\[
 a=L-1=59N-1,\qquad g=4N,\qquad h=2N.                \tag{3.1}
\]

The right side of (2.5) decreases with $q$: the exponential factors
decrease, while

\[
 {\binom{q+1+k}{k}/(q+h+2)!\over
   \binom{q+k}{k}/(q+h+1)!}
 ={q+k+1\over(q+1)(q+h+2)}<1.                         \tag{3.2}
\]

It is therefore enough to put $q=a$.  Using

\[
 \sum_{k=0}^g\binom{q+k}{k}e^{2k/(q+1)}
 \le(g+1)\binom{q+g}{g}e^{2g/(q+1)},                 \tag{3.3}
\]

$\binom{63N-1}{4N}\le2^{63N-1}$, and

\[
 {(2N)!\over(61N)!}\le(2N+1)^{-59N},                \tag{3.4}
\]

we obtain

\[
 \eta_{4N,2N}(q)
 \le e^{1+8/59}(4N+1)
       {2^{63N-1}\over(2N+1)^{59N}}
 <5.1\cdot10^{-9}<1.                                  \tag{3.5}
\]

For the last inequality, set $c=2^{63}/3^{59}<6.53\cdot10^{-10}$, use
$4N+1\le5N$, $2N+1\ge3$, and $Nc^N\le c$.

Hence every odd shifted quadratic form needed by the Catalan packet is
positive definite.  Together with the even-shift Gram argument,

\[
 \boxed{H_{r,2N}(q)>0
 \quad(1\le r\le4N+1,\ q\ge59N-1).}                 \tag{3.6}
\]

## 4. From solid minors to every Ferrers minor

Consider the finite Hankel block

\[
 \mathcal H_N=
 \bigl(G_{2N}(59N-1+i+j)\bigr)_
 {0\le i\le4N,\ 0\le j\le L-1}.                     \tag{4.1}
\]

Every solid minor of order $r\le4N+1$ is exactly an
$H_{r,2N}(q)$ with $q\ge59N-1$, hence is positive by (3.6).  The
solid-minor (Fekete--Neville-elimination) criterion for strict total positivity
therefore shows that \(\mathcal H_N\) is strictly totally positive.  In
particular, for every increasing Taylor set

\[
 0\le m_0<\cdots<m_{4N}\le L-1,
\]

one has

\[
 \boxed{
 \det\bigl(G_{2N}(59N-1+k+m_j)\bigr)_{0\le k,j\le4N}>0.} \tag{4.2}
\]

Combining (4.2) with the exact Chebyshev reduction (1.3) of Note 1913
closes both nonvanishing and the column-sorting sign:

\[
 \boxed{
 \operatorname {sgn}\det\bigl(A(P_dt^{m_j})\bigr)
 =(-1)^{\sum_jm_j+(g+1)(C-1)}}                        \tag{4.3}
\]

for increasing columns; an arbitrary column permutation contributes its
ordinary permutation sign.  The universal divisor from Note 1913 remains

\[
 2^{\binom g2}(h!)^{g+1}\mid
 \det\bigl(A(P_dt^{m_j})\bigr).                       \tag{4.4}
\]

This proves the arbitrary related Ferrers-shape statement for the
$4N+1$-row reflection core at every scale of the actual Catalan ratios.
The full $48N$-row asymmetric packet also has $40N-1$ one-sided tail
rows.  Those rows require a further Chebyshev-basis Cauchy--Binet step;
they are not claimed here.  The result also does not assert total
positivity for small unrelated parameters; the counterexamples in Note
1913 remain valid.

For the rectangular strict-total-positivity criterion used here, see
M. Gasca and J. M. Peña, *Total positivity and Neville elimination*,
Linear Algebra Appl. 165 (1992), 25--44,
https://doi.org/10.1016/0024-3795(92)90226-Z.

Run

    python tools/check-note1914-laguerre-kernel-domination.py
