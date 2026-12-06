# Note 1995. The compact Bessel band has a computable error budget

## 1. Scope and notation

Keep the full-range parameters of Note 1992,

\[
 4\leq n\leq4N,\qquad
 A=66N-n+1,\qquad D=118N-n,\qquad x={n^2\over A}.
\]

Write the seven finite moments as

\[
 q_j(n,N)=\sum_{r=0}^n{(-1)^rx^rr^j\over(r!)^2}R_{n,N}(r),
 \quad0\leq j\leq6,                                      \tag{1.1}
\]

where

\[
 R_{n,N}(r)=\left(1+{r\over D}\right)
 \prod_{\ell=0}^{r-1}{(1-\ell/n)^2\over1+\ell/A}.          \tag{1.2}
\]

The Bessel moments are

\[
 b_j(x)=\sum_{r\geq0}{(-1)^rx^rr^j\over(r!)^2}
 =\theta^jJ_0(2\sqrt x).                                  \tag{1.3}
\]

This note makes the compact-band convergence effective.  The resulting
bounds are intentionally elementary and quite crude; they provide an
algorithm, not yet a practical completion of the finite range.

## 2. A pointwise multiplier error

For \(0\leq\ell<r\leq n\), put

\[
 a_\ell={(1-\ell/n)^2\over1+\ell/A}\in[0,1].
\]

Then

\[
 1-a_\ell
 ={\ell/A+2\ell/n-\ell^2/n^2\over1+\ell/A}
 \leq {\ell\over A}+{2\ell\over n}.                       \tag{2.1}
\]

Using \(1-\prod a_\ell\leq\sum(1-a_\ell)\) gives the exact
pointwise estimate

\[
 \boxed{
 |R_{n,N}(r)-1|
 \leq {r\over D}
 +r(r-1)\left({1\over n}+{1\over2A}\right),
 \qquad0\leq r\leq n.}                                   \tag{2.2}
\]

For \(r>n\), extend \(R_{n,N}(r)=0\), so the error is one.

## 3. Explicit seven-moment bounds

Fix rational \(0<\delta<M<\infty\) and suppose
\(\delta\leq x\leq M\).  Define

\[
 \nu_N=\max\left(4,left\lceil
 \sqrt{\delta(62N+1)}\right\rceil\right).                  \tag{3.1}
\]

Since \(n^2=xA\geq\delta(62N+1)\), one has \(n\geq\nu_N\).
Also set

\[
 S_k(M)=\sum_{r\geq0}{r^kM^r\over(r!)^2},                 \tag{3.2}
\]

\[
 T_j(M)=\sum_{r\geq0}{r^j r(r-1)M^r\over(r!)^2}
 =S_{j+2}(M)-S_{j+1}(M),                                  \tag{3.3}
\]

and

\[
 U_j(\nu;M)=\sum_{r>\nu}{r^jM^r\over(r!)^2}.              \tag{3.4}
\]

Equations (2.2), \(A\geq62N+1\), \(D\geq114N\), and
\(n\geq\nu_N\) imply

\[
 \boxed{
 |q_j(n,N)-b_j(x)|\leq E_j(N;\delta,M),}                   \tag{3.5}
\]

where

\[
 \boxed{
 E_j={S_{j+1}(M)\over114N}
 +\left({1\over\nu_N}+{1\over2(62N+1)}\right)T_j(M)
 +U_j(\nu_N;M),quad0\leq j\leq6.}                       \tag{3.6}
\]

Every quantity in (3.6) is effectively computable.  The positive series
can be truncated after an index at which the term ratio is below a chosen
rational \(q<1\); the remainder is at most the first omitted term divided
by \(1-q\).  No asymptotic notation remains in (3.6).

## 4. An explicit determinant perturbation bound

Let

\[
 B=(b_{i+j}(x))_{0\leq i,j<4},\qquad
 Q=(q_{i+j}(n,N))_{0\leq i,j<4}.
\]

Since \(|b_k(x)|\leq S_k(M)\), the Leibniz formula gives

\[
 |\det Q-\det B|\leq\mathcal D_N(\delta,M),                 \tag{4.1}
\]

with the completely explicit bound

\[
 \boxed{
 \mathcal D_N=
 \sum_{\pi\in S_4}
 \left\{
 \prod_{i=0}^3\bigl(S_{i+\pi(i)}(M)+E_{i+\pi(i)}\bigr)
 -\prod_{i=0}^3S_{i+\pi(i)}(M)
 \right\}.}                                               \tag{4.2}
\]

This retains the seven different error sizes and is sharper than replacing
all entries by one maximum.

Let

\[
 h_*(\delta,M)=\min_{\delta\leq x\leq M}H_4^{\rm Bes}(x)>0. \tag{4.3}
\]

Then the effective positivity criterion is simply

\[
 \boxed{\mathcal D_N(\delta,M)<h_*(\delta,M).}              \tag{4.4}
\]

The left side is nonincreasing in \(N\): \(\nu_N\) is nondecreasing and
every displayed coefficient and tail decreases.  Hence the first \(N\)
satisfying (4.4) is an effective \(N_0(\delta,M)\).

## 5. Certifying the Bessel minimum

Formula

\[
 H_4^{\rm Bes}(x)=x^2
 \left[4x(xF^2+FG+G^2)^2+G^4\right],
 \quad F=J_0(2\sqrt x),\quad G=\theta F,                    \tag{5.1}
\]

proves that the minimum in (4.3) is strictly positive, but an effective
test needs a certified numerical lower bound.

There is a terminating rational-interval algorithm for this:

1. subdivide the rational interval \([\delta,M]\);
2. enclose \(F=\sum(-1)^rx^r/(r!)^2\) and
   \(G=\sum(-1)^rrx^r/(r!)^2\) by rational interval arithmetic;
3. bound each omitted tail by the same geometric term-ratio estimate used
   for (3.2);
4. substitute the enclosures in (5.1), subdividing any interval whose
   lower endpoint is not yet positive.

Because (5.1) is continuous and strictly positive on the compact interval,
the natural interval extensions converge under subdivision, so this
procedure eventually returns a rational \(0<h_*^{\rm cert}\leq h_*\).
Using \(h_*^{\rm cert}\) in (4.4) gives a fully certified algorithm for
\(N_0\).

## 6. One fully rational, deliberately crude example

On

\[
 {2\over3}\leq x\leq1,                                    \tag{6.1}
\]

the alternating series for \(-G=\sqrt xJ_1(2\sqrt x)\) has decreasing
terms and gives

\[
 -G\geq x-{x^2\over2}\geq{4\over9}.                       \tag{6.2}
\]

Therefore (5.1) yields the elementary certified lower bound

\[
 \boxed{H_4^{\rm Bes}(x)\geq
 \left({2\over3}\right)^2\left({4\over9}\right)^4
 ={1024\over59049}.}                                       \tag{6.3}
\]

Using rational term-ratio upper bounds for all \(S_k,T_j\), the checker
verifies

\[
 \mathcal D_N(2/3,1)<{1024\over59049}
 \quad\text{at}\quad
 \boxed{N=3\cdot10^{12}}.                                  \tag{6.4}
\]

For this value

\[
 \nu_N=11135529,
\]

and each Bessel tail \(U_j\), \(j\leq6\), is bounded by \(N^{-2}\).
Indeed, beyond this \(\nu_N\) one has \(r^j\leq r!\), so
\(U_j\leq2/(\nu_N+1)!\leq2^{1-\nu_N}<N^{-2}\); the final comparison is
checked by integer bit lengths.
Monotonicity then proves (6.4), and hence compact-band positivity, for every
larger \(N\).

This enormous threshold is a proof-of-effectivity, not a useful final
bound.  It measures the loss in the entrywise Leibniz estimate; correlated
Hankel perturbation bounds should reduce it drastically.

## 7. What the small-tail theorem removes from finite checking

The exact small-tail condition of Note 1992 is

\[
 \bar x={n^2\over66N-n+1}\left(1+{1\over118N-n}\right)<\log2. \tag{7.1}
\]

For fixed \(N\), \(\bar x\) is strictly increasing in \(n\), so its
integer cutoff is found by binary search.  Every point below that cutoff is
already proved and must be removed before any exact enumeration.

At the extreme endpoint,

\[
 \bar x(1,4)<0.69,\qquad \bar x(2,8)<0.69,\qquad
 \bar x(3,12)>0.69.                                       \tag{7.2}
\]

Since \(0.69<\log2\), the small-tail theorem settles the complete target
triangles for \(N=1,2\), but not for every \(N<N_0\).  Thus it genuinely
removes low cases, yet it does **not** make the finite check associated
with the crude threshold (6.4) practical.

For a chosen band and certified \(N_0\), the remaining finite algorithm is
precise:

1. for each \(N<N_0\), find the largest small-tail cutoff from (7.1);
2. retain only integers \(n\) above it and inside \(\delta\leq x\leq M\);
3. generate the seven rational moments from the adjacent coefficient ratio;
4. evaluate the `4 x 4` determinant by fraction-free elimination.

This is a finite proof algorithm.  Claiming the full band is completed
would still be inappropriate until either this enumeration is performed or
the threshold is made realistically small.

## 8. Reproducibility

Run

```text
python tools/check-note1995-effective-compact-band.py
```

The checker audits (2.2), constructs rational majorants for (3.6)--(4.2),
proves the explicit certificate (6.4), and verifies exactly which complete
low-\(N\) triangles are covered by the small-tail theorem.
