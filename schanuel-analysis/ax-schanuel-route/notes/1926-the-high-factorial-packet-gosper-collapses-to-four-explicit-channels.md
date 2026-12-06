# Note 1926. The high factorial packet Gosper-collapses to four explicit channels

## 1. Cancel the common rising factorial

Put

\[
 h=2N,\quad s=7N,\quad L=59N,\quad \beta=59N+1,
\]

and

\[
 \Phi_h(v)=\sum_{\ell=0}^h\binom h\ell(v+1)_\ell,
 \qquad F_h(v)=v!\Phi_h(v).                           \tag{1.1}
\]

For

\[
 c_r={P(r)\over(r+7N+1)_{52N}}
 =P(r){(r+s)!\over(r+59N)!},                         \tag{1.2}
\]

the high factorial rows have indices

\[
 a=59N+d,qquad -1\le d\le4N-2.                     \tag{1.3}
\]

For \(d\ge0\), define

\[
 \mathcal M_dP(r)
 =P(r)(r+\beta)_d\Phi_h(r+59N+d).                    \tag{1.4}
\]

After removing the constant row sign \((-1)^a\), the row is exactly

\[
 \sum_{r=1}^L(-1)^r(r+s)!\mathcal M_dP(r).           \tag{1.5}
\]

## 2. A codimension-one polynomial Gosper operator

Define

\[
 \mathcal T_sA(r)=-(r+s+1)A(r+1)-A(r).               \tag{2.1}
\]

For every polynomial \(W\) of degree at most \(D\), there are unique

\[
 A\in\mathbb Q[r],\quad\deg A\le D-1,
 \qquad\lambda\in\mathbb Q
\]

such that

\[
 \boxed{W=\mathcal T_sA+\lambda.}                    \tag{2.2}
\]

Indeed, \(\mathcal T_s:\operatorname {Pol}_{D-1}\to
\operatorname {Pol}_D\) is injective and
\(\mathcal T_s(r^{D-1})=-r^D+\) lower terms.  Denote the normalized
cokernel functional by

\[
 \Lambda_s(1)=1,qquad \Lambda_s\mathcal T_s=0.       \tag{2.3}
\]

Then \(\lambda=\Lambda_s(W)\).  A completely finite formula is

\[
 \Lambda_s(r^k)=\mu_k^{(s)}
 =(-1)^k\sum_{i=0}^k\binom ki(s+1)^{k-i}B_i,          \tag{2.4}
\]

where \(B_i\) is the \(i\)-th Bell number.  Equivalently,

\[
 \sum_{k\ge0}\mu_k^{(s)}{z^k\over k!}
 =\exp\bigl(e^{-z}-1-(s+1)z\bigr).                   \tag{2.5}
\]

## 3. Exact finite telescoping

Let \(A_s(W)\) denote the certificate in (2.2), and put

\[
 R_{s,L}=\sum_{r=1}^L(-1)^r(r+s)!.                   \tag{3.1}
\]

Since

\[
 (-1)^{r+1}(r+s+1)!A(r+1)-(-1)^r(r+s)!A(r)
 =(-1)^r(r+s)!\mathcal T_sA(r),                      \tag{3.2}
\]

one obtains

\[
\boxed{
\begin{aligned}
 \sum_{r=1}^L(-1)^r(r+s)!W(r)
 ={}&(-1)^{L+1}(L+s+1)!A_s(W)(L+1)\\
 &+(s+1)!A_s(W)(1)
 +R_{s,L}\Lambda_s(W).
\end{aligned}}                                       \tag{3.3}
\]

Thus every ordinary high row has precisely two certificate-endpoint
channels and one polynomial-cokernel channel.

## 4. The exceptional first row adds one evaluation, and only one

For \(d=-1\), set

\[
 U_{-1}(r)=P(r)\Phi_h(r+59N-1).                      \tag{4.1}
\]

Because \(\Phi_h(-1)=1\), exact division gives

\[
 U_{-1}(r)=(r+59N)\mathcal M_{-1}P(r)+P(-59N),       \tag{4.2}
\]

where

\[
 \mathcal M_{-1}P(r)
 ={P(r)\Phi_h(r+59N-1)-P(-59N)\over r+59N}.          \tag{4.3}
\]

Therefore the first row is (3.3) with \(W=\mathcal M_{-1}P\), plus

\[
 \rho_{s,L}P(-59N),qquad
 \rho_{s,L}=\sum_{r=1}^L{(-1)^r(r+s)!\over r+59N}.   \tag{4.4}
\]

There are no further rational remainders.

## 5. Both residual channels are genuine

The absolute successive ratios of \((r+s)!\) are at least nine, and for
\((r+s)!/(r+59N)\) they are greater than eight once \(r\ge2\).  Hence in
both alternating sums the last term strictly dominates the sum of all
preceding absolute values.  Consequently

\[
 \boxed{R_{s,L}\ne0,\qquad\rho_{s,L}\ne0,\qquad
 \operatorname {sgn}R_{s,L}
 =\operatorname {sgn}\rho_{s,L}=(-1)^L.}             \tag{5.1}
\]

The cokernel and exceptional-evaluation channels can therefore be
normalized without loss.

## 6. Matrix form and the remaining low packet

For \(d=-1,0,\ldots,4N-2\), the full \(4N\)-row factorial block is the
sum of four explicitly defined channel matrices:

\[
 \boxed{
 B_F=\operatorname {Diag}((-1)^{59N+d})
 \left(E_++E_-+R_{s,L}C
 +e_{-1}\rho_{s,L}V\right).}                          \tag{6.1}
\]

Here \(E_\pm\) evaluate each row's Gosper certificate at \(L+1\) and
\(1\), \(C_d=\Lambda_s\mathcal M_d\), and only the first row of \(V\)
is the evaluation \(P\mapsto P(-59N)\).

This is a four-channel decomposition, not a rank-four assertion: the
certificate depends on \(d\).  Its value is that the entire high packet
has been converted into polynomial endpoint/resultant data.  The only
unfactorized part is now the low \(40N\)-row nested Cauchy chain identified
in Note 1923.

For the largest ordinary row, \(\deg\mathcal M_dP\le54N-3\), so its
certificate has degree at most \(54N-4\); the exceptional quotient has
degree at most \(50N-2\).

Run

    python tools/check-note1926-high-factorial-gosper-collapse.py

