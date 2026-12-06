# Note 1789. The reduced tall residual is an explicit Vandermonde--cardinal sum

## 1. Exact conclusion

This note removes the remaining hidden determinant from the candidate
identification in Notes 1787--1788.  Every entry of the local collision
matrices `H_0,H_1`, hence every row of the reduced tall system, is given below
as a terminating finite sum.  Substitution of the hypergeometric candidate
then reduces the whole all-`n` problem to the single explicit rank-one identity

\[
                 U_sY_0-U_0Y_s=0\qquad(1\leq s\leq n).       \tag{1.1}
\]

Thus there is no longer an unspecified leakage vector in the statement to be
proved.  Identity (1.1) is verified exactly for the finite packets described
in Section 7, but its all-`n`, symbolic-`b` proof remains open.

## 2. Original coefficient as a finite sum

Put `m=n+3`, `d=m-2`, and

\[
 v(x)=(1,x,\ldots,x^{m-1})^T.
\]

Let `ell_h(x)` be the cardinal polynomial for the grid `0,...,m`, and set

\[
 R_q(a)=\sum_{h=0}^m\ell_h(a-q)b^h v(q+h),\qquad
 W_a=b^av(a)-uR_q(a).                                \tag{2.1}
\]

Write

\[
 \det(W_1,\ldots,W_{m-1},v(z))
   =\sum_{k,r=0}^{m-1}C_{k,r}(q,b)u^kz^r.            \tag{2.2}
\]

For `S subset {1,...,m-1}` and a map
`phi:S -> {0,...,m}`, define the ordered node list

\[
 x_a(S,\phi)=
 \begin{cases}q+\phi(a),&a\in S,\\a,&a\notin S.
 \end{cases}                                         \tag{2.3}
\]

Let

\[
 V(x_1,\ldots,x_{m-1})=\prod_{i<j}(x_j-x_i)          \tag{2.4}
\]

and let `e_j(x)` be the elementary symmetric polynomial.  Multilinearity of
the determinant and

\[
 \det(v(x_1),\ldots,v(x_{m-1}),v(z))
 =V(x_1,\ldots,x_{m-1})\prod_{a=1}^{m-1}(z-x_a)      \tag{2.5}
\]

give the determinant-free formula

\[
\boxed{
\begin{aligned}
C_{k,r}(q,b)
={}&(-1)^{k+m-1-r}
 \sum_{\substack{S\subset\{1,\ldots,m-1\}\\|S|=k}}
 \ \sum_{\phi:S\to\{0,\ldots,m\}}
 \left(\prod_{a\notin S}b^a\right)\\
&\quad\times
 \left(\prod_{a\in S}\ell_{\phi(a)}(a-q)b^{\phi(a)}\right)
 V(x(S,\phi))e_{m-1-r}(x(S,\phi)).
\end{aligned}}                                      \tag{2.6}
\]

Maps producing repeated nodes contribute zero through `V`; no injectivity
restriction or exceptional case is needed.  Formula (2.6) is a finite sum of
polynomials in `q,b`, so all collision jets may be taken term by term.

## 3. A shorter finite sum for every nonoverlap column

For a nonoverlap column write `a=d-s`, `1<=s<=n`, and put

\[
 S_{-s}(b)=\sum_{h=0}^m\ell_h(-s)b^h.                \tag{3.1}
\]

The cardinal coefficient has the closed form

\[
 \ell_h(-s)=(-1)^h{(s)_{m+1}\over(s+h)h!(m-h)!},     \tag{3.2}
\]

hence

\[
 S_{-s}(b)=\binom{s+m}{m}
 {}_2F_1\!\left(\begin{matrix}-m,s\\s+1\end{matrix};b\right). \tag{3.3}
\]

More importantly, polynomial division at the endpoint gives the elementary
finite remainder

\[
\boxed{
1-b^sS_{-s}(b)
=(1-b)^{m+1}\sum_{j=0}^{s-1}\binom{m+j}{m}b^j.}     \tag{3.4}
\]

This has a direct all-`m,s` proof.  Start from the negative-binomial series

\[
 (1-b)^{-m-1}=\sum_{j\geq0}\binom{m+j}{m}b^j.       \tag{3.4a}
\]

After truncation before `j=s`, the error has a zero of order `s` at `b=0`.
Thus the right side of (3.4), subtracted from `1` and divided by `b^s`, is a
polynomial of degree `m`.  Coefficient extraction in (3.4a) gives its
`b^h` coefficient as

\[
 (-1)^h{(s)_{m+1}\over(s+h)h!(m-h)!}=\ell_h(-s).
\]

It is therefore exactly (3.1), proving (3.4), not merely checking it.

With `theta=b d/db`, the collision columns themselves are therefore

\[
 (R_d(d-s))_t=(d+\theta)^tS_{-s}(b),                 \tag{3.5}
\]

\[
 (b^{d-s}v(d-s)-b^dR_d(d-s))_t
 =b^d(d+\theta)^t\!\left[
 b^{-s}(1-b)^{m+1}
 \sum_{j=0}^{s-1}\binom{m+j}{m}b^j\right].          \tag{3.6}
\]

Equations (3.4)--(3.6) expose the common endpoint factor and are the natural
entry point for creative telescoping in the nonoverlap index `s`.

## 4. The two local matrices without inverses

For `0<=ell,r<m` define

\[
 \mathcal R_{\ell r}(q)=
 \sum_{k=\ell}^{m-1}{k!\over(k-\ell)!}
 b^{d(k-\ell)}C_{k,r}(q,b),                          \tag{4.1}
\]

and `p_ell=max(2-ell,0)`.  The normalized Taylor matrices are exactly

\[
 (H_0)_{\ell r}=[(q-d)^{p_\ell}]\mathcal R_{\ell r}(q),\qquad
 (H_1)_{\ell r}=[(q-d)^{p_\ell+1}]\mathcal R_{\ell r}(q). \tag{4.2}
\]

Since (2.6) is explicit, (4.1)--(4.2) are terminating finite sums involving
only factorials, cardinal coefficients, Vandermonde products and elementary
symmetric polynomials.

Order the node basis as

\[
 Q=(v(d),v(d+1),v(0),\ldots,v(n)),\qquad B_i=H_iQ,   \tag{4.3}
\]

and split

\[
 B_0=\begin{pmatrix}A&*\\ *&D\end{pmatrix},
 \quad A=(B_0)_{0:2,0:2},\quad D=(B_0)_{2:m,2:m}.    \tag{4.4}
\]

The unnormalized first overlap leakage is

\[
 Y=(B_1)_{2:m,0:2}\operatorname{adj}(A)e_0.          \tag{4.5}
\]

This formulation avoids both `A^{-1}` and `D^{-1}`.

## 5. The one remaining terminating identity

For `0<=r<n`, let

\[
 W_{n,r}(b)=(-1)^r
 {\binom{n+1}{r}^2\over\binom{n-1}{r}}
 {}_2F_1\!\left(\begin{matrix}-r,-n-2\\n+2-r\end{matrix};b\right), \tag{5.1}
\]

and put

\[
 \widetilde W=(0,W_{n,0},\ldots,W_{n,n-1})^T,
 \qquad U=D\widetilde W.                             \tag{5.2}
\]

Substituting (2.6), (4.1)--(4.5), and the terminating coefficient sum of
(5.1) makes both `U_s` and `Y_s` literal finite sums.  The remaining all-`n`
statement is precisely

\[
\boxed{
 \left(\sum_{j=0}^{n}D_{sj}\widetilde W_j\right)
 \left((B_1)_{2,0:2}\operatorname{adj}(A)e_0\right)
 -
 \left(\sum_{j=0}^{n}D_{0j}\widetilde W_j\right)
 \left((B_1)_{s+2,0:2}\operatorname{adj}(A)e_0\right)=0
}                                                     \tag{5.3}
\]

for `1<=s<=n`, with every displayed matrix entry defined by the finite sums
(2.6), (4.1), and (4.2).  This is one vector identity, `U wedge Y=0`; the
indexed equations in (5.3) are its coordinates against the zeroth coordinate.

If (5.3) holds and `U,Y` are nonzero, then `U` is proportional to `Y`.
As `A^{-1}e_0=adj(A)e_0/det(A)`, this is exactly the assertion that the
candidate (5.1) is the direction of the reduced tall solve.  Hence (5.3)
implies the hypergeometric leakage lemma of Note 1787 and the abstract
intertwining (4.4) of Note 1788.

## 6. Telescoping target

There are now two useful summation orders.

1. Start from (3.4), expand a lower-block determinant by the subset of
   nonoverlap columns replaced by their `F` parts, and telescope first in the
   short index `j<s`.
2. Start from (2.6), combine the candidate coefficient ratio

\[
 {C_{n,r,k}\over C_{n,r,k-1}}
 ={(r-k+1)(n+3-k)\over k(n+1-r+k)},                  \tag{6.1}
\]

   with adjacent cardinal/Vandermonde ratios and seek a Wilf--Zeilberger
   certificate before the sums over `S` and `phi` are performed.

Either route proves exactly (5.3); neither requires guessing another kernel
or estimating a generic inverse.

## 7. Exact audit

`tools/check-reduced-tall-vandermonde-cardinal-sum.py` verifies:

* (3.2)--(3.4) symbolically;
* (2.6) against an independent determinant evaluator for `m<=5` at rational
  noncollision values of `q`;
* the wedge (5.3) over exact arithmetic at `b=2,4` through `n=4` and at `b=3`
  through `n=6`.

The last item is finite evidence, not an all-`n` proof.  The exact remaining
task is now the terminating sum identity (5.3).
