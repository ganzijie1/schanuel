# Note 1788. The cardinal route is a differential ladder with one open intertwining

## 1. Exact conclusion

Let `n=m-3`, and normalize the nonzero part of the special collision
solution by `z_1=1`.  Note 1787 proposes

\[
 z_{r+1}=(-1)^rP_{n,r}(b),\qquad 0\le r<n,             \tag{1.1}
\]

where

\[
 P_{n,r}(b)=\sum_{k=0}^r C_{n,r,k}b^k                 \tag{1.2}
\]

and

\[
 C_{n,r,k}=
 { (n+1)!^2(n-1-r)!(n+2)!\over
   (n-1)!(n+1-r)!(r-k)!(n+2-k)!
   (n+1-r+k)!k!}.                                     \tag{1.3}
\]

This note gives a proof-complete description of the candidate which does
not use Bareiss elimination.  It also identifies precisely the one
intertwining identity still required to prove that the candidate is the
actual local-collision solution.  That identity is not silently assumed.

## 2. Finite sum and Chu--Vandermonde

Cancellation of factorials gives

\[
 P_{n,r}(b)=
 {\binom{n+1}{r}^2\over\binom{n-1}{r}}
 {}_2F_1\!\left(\begin{matrix}-r,-n-2\\n+2-r\end{matrix};b\right).
                                                               \tag{2.1}
\]

This is an identity of polynomials, because the first upper parameter is
`-r`.  In particular all coefficients of `P_(n,r)` are positive.  At
`b=1`, Chu--Vandermonde gives the independent boundary value

\[
 P_{n,r}(1)=
 {\binom{n+1}{r}^2\over\binom{n-1}{r}}
 {(2n+4-r)_r\over(n+2-r)_r}.                         \tag{2.2}
\]

Thus the observed sign alternation is forced by the explicit factor
`(-1)^r`; it is not a numerical pattern inferred from the first packets.

## 3. A first-order differential ladder

Put `theta=b d/db`.  Direct division of adjacent coefficients in (1.3)
gives

\[
 {C_{n,r+1,k}\over C_{n,r,k}}=
 {(n+1-r)(n+1-r+k)\over
  (n-1-r)(r+1-k)}.                                   \tag{3.1}
\]

Multiplying by `b^k` and summing proves

\[
 \boxed{
 (n-1-r)(r+1-\theta)P_{n,r+1}
 =(n+1-r)(n+1-r+\theta)P_{n,r}.}                     \tag{3.2}
\]

The operator on the left kills the coefficient of `b^(r+1)`.  The missing
one-dimensional datum is

\[
 [b^r]P_{n,r}=
 {\binom{n+1}{r}^2\over\binom{n-1}{r}}
 {n+2\over n+2-r}.                                   \tag{3.3}
\]

Equations (3.2)--(3.3), starting from `P_(n,0)=1`, uniquely determine the
whole triangular array.  This is a strict uniqueness statement: any
candidate obtained from the cardinal columns need only be shown to obey
this ladder and boundary coefficient.

## 4. Why the same ladder is geometrically natural

For the consecutive nonoverlap nodes `0,...,n`, let

\[
 p_a(x)=\prod_{0\le j\le n,\ j\ne a}{x-j\over a-j}.
                                                               \tag{4.1}
\]

The functional `Lambda_a v(x)=p_a(x)` extracts the coefficient of `v(a)`.
Adjacent cardinal polynomials satisfy the exact identity

\[
 (a+1)(x-a-1)p_{a+1}(x)
 +(n-a)(x-a)p_a(x)=0.                                \tag{4.2}
\]

Moreover, on every consecutive interpolation grid,

\[
 \sum_j\ell_j'(x_0)p_a(j)=p_a'(x_0).                \tag{4.3}
\]

Equation (4.3) is the cancellation used in Note 1758 to prove `z_0=0`.
For general `a`, (4.2) has exactly the adjacent factors occurring in
(3.2); differentiating the exponential weights `b^j` produces `theta`.
This explains why the hypergeometric ladder is the correct target for a
cardinal proof.

There is, however, a remaining logical step.  One must apply (4.2) to the
**normalized first projective variation of the two overlap wedges**, not
to an arbitrary cardinal sum, and prove that all overlap-normalization
terms combine into the two shifted factors `n+1-r` in (3.2).  The precise
missing intertwining is

\[
 \begin{split}
 &(n-s)(s-\theta)(-1)^s\Lambda_{s+1}(\mathcal L_n)\\
 &\qquad=(n+2-s)(n+2-s+\theta)
 (-1)^{s-1}\Lambda_s(\mathcal L_n),                  \tag{4.4}
 \end{split}
\]

for `1<=s<n`, where `mathcal L_n` is that normalized leakage vector.
Together with the top coefficient (3.3), (4.4) proves (1.1) by the
uniqueness in Section 3.  Neither ordinary cardinal reproduction nor the
already proved case `s=0` alone implies (4.4).  Therefore (1.1) remains
conditional until (4.4) is derived from the original cofactor columns.

### 4.1 Exact split of the two overlap variations

The open calculation can be reduced further without determinants.  Let
`ell_h(y)` be the cardinal polynomials on `0,...,m` and put

\[
 S_m(y;b)=\sum_{h=0}^m\ell_h(y)b^h,
 \qquad \theta=b{d\over db}.                          \tag{4.5}
\]

The `nu`-th moment coordinate of the moving interpolation column is

\[
 R_q(a)_\nu=(q+\theta)^\nu S_m(a-q;b).                \tag{4.6}
\]

Differentiation at fixed `a`, followed by `q=d`, gives the exact split

\[
 \left.\partial_qR_q(a)_\nu\right|_{q=d}
 =\underbrace{\nu(d+\theta)^{\nu-1}S_m(a-d;b)}_{
       \text{translation/normalization correction}}
 -\underbrace{(d+\theta)^\nu
       \partial_yS_m(a-d;b)}_{	ext{ordinary cardinal derivative}}.
                                                               \tag{4.7}
\]

For the overlap nodes `a=d,d+1`, cardinal reproduction gives

\[
 S_m(j;b)=b^j\quad(j=0,1),                            \tag{4.8}
\]

so (4.7) is an entirely explicit finite sum.  In particular the first
term is exactly `nu b^j(d+j)^(nu-1)`; no derivative of a fictitious
quantity `b^q` is allowed.  This last warning fixes a possible but
incorrect logarithmic normalization.

For a nonoverlap node `a=d-s`, `s>=1`, the constant column is controlled
by the exact negative-binomial remainder

\[
 \boxed{
 b^{-s}-S_m(-s;b)=b^{-s}(1-b)^{m+1}
 \sum_{j=0}^{s-1}\binom{m+j}{m}b^j.}                 \tag{4.9}
\]

Indeed the fixed column `B_(d-s)` has `nu`-th coordinate

\[
 (B_{d-s})_\nu=b^d(d+\theta)^\nu
 \{b^{-s}-S_m(-s;b)\}.                               \tag{4.10}
\]

Finally, both the values and derivatives occurring in (4.7) have closed
finite forms:

\[
 \ell_h(-s)={(-1)^h(s)_{m+1}\over
 (s+h)h!(m-h)!},                                     \tag{4.11}
\]

\[
 \ell_h'(-s)=-\ell_h(-s)
 \left(\sum_{j=0}^m{1\over s+j}-{1\over s+h}\right). \tag{4.12}
\]

Equations (4.7)--(4.12) accomplish the requested separation: after the
common row-translation part is removed projectively, the residual is a
finite binomial--harmonic sum.  Substitution of (1.3) turns (4.4) into a
proper hypergeometric sum plus the single `1/(s+h)` term in (4.12).  A
Gosper/creative-telescoping certificate for that last sum, including the
two overlap boundary terms, is still required.  This is a smaller and
more concrete gap than the original dense solve, but it has not yet been
cancelled here.

The phrase "common row-translation" above has an exact determinant
meaning.  Let `N` be the nilpotent differentiation matrix

\[
 Nv(x)=v'(x),\qquad N_{\nu,\nu-1}=\nu.                \tag{4.13}
\]

For a fixed column

\[
 C_a(q,u)=b^av(a)-uR_q(a)
\]

equation (4.7) can be reorganized as

\[
 \partial_qC_a=NC_a+\delta_a,\qquad
 \delta_a=u(d+\theta)^\bullet\partial_yS_m(a-d;b)
           -b^aNv(a)                                 \tag{4.14}
\]

at `q=d`.  If

\[
 A(z,u,q)=\det(C_1,\ldots,C_{m-1},v(z)),
\]

multilinearity and `tr N=0` give

\[
 \boxed{
 \partial_qA=-\partial_zA+
 \sum_{a=1}^{m-1}
 \det(C_1,\ldots,\delta_a,\ldots,C_{m-1},v(z)).}     \tag{4.15}
\]

Thus the normalization correction is not discarded: it is exactly the
single projective derivative `-partial_z A`.  All remaining columns are
the ordinary cardinal errors `delta_a`, whose entries are the finite sums
(4.11)--(4.12).  Equation (4.15) is the correct starting point for the
creative-telescoping certificate; treating the normalization term as zero
would give the wrong shifted factors in (4.4).

## 5. Height is already closed for the explicit candidate

The single integer

\[
 Q_n=((n+2)!)^6                                      \tag{5.1}
\]

clears every coefficient in (1.3).  Stirling's estimate gives
`log Q_n=O(n log(n+1))`.  Each polynomial has degree at most `n-1`, so
standard evaluation height estimates yield

\[
 h([P_{n,0}(b):\cdots:P_{n,n-1}(b)])
 =O(n(\log(n+1)+h(b))).                              \tag{5.2}
\]

Even the deliberately cruder operation of clearing each row separately
costs only

\[
 O(n^2(\log(n+1)+h(b))),                             \tag{5.3}
\]

which is the required target.  Hence no generic inverse estimate is
needed after (4.4): the primitive numerator/denominator height follows
directly from the terminating sum.

## 6. Exact checker

`tools/check-cardinal-hypergeometric-ladder.py` verifies (1.3), (2.1),
(2.2), (3.2), (3.3), the common denominator (5.1), and the cardinal
identities (4.2)--(4.3) over exact arithmetic.  It intentionally does not
claim to verify the open projective intertwining (4.4).

`tools/check-projective-leakage-cardinal-split.py` independently verifies
the remainder (4.9), the closed cardinal formulas (4.11)--(4.12), and the
ordinary/normalization split (4.7) directly against differentiation of
the original moving interpolation column.  It also checks the exact
determinant identity (4.15) in rational packets.
