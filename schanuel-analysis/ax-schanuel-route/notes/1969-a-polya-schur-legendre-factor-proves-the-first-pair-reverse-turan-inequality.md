# Note 1969. A Polya--Schur--Legendre factor proves the first-pair reverse Turan inequality

## 1. The first-pair polynomial

Use the notation of Note 1966:

\[
 n=m+1,\qquad K=A-1=66N,\qquad c=2L=118N.
\]

The three alternating moments are

\[
 B_d=(\theta^dQ)(1),\qquad \theta=z{d\over dz},              \tag{1.1}
\]

where

\[
 Q(z)=\left(1-{\theta\over c}\right)H(z),
 \qquad
 H(z)=\sum_{k=0}^n(-1)^k\binom nk^2(K)_k^{\rm fall}z^k.      \tag{1.2}
\]

This is exactly the terminating hypergeometric polynomial in Note 1966,
because `(1-A)_k=(-1)^k(K)_k^{fall}`.  The required first-pair factor is
positive precisely when

\[
 \boxed{B_1^2>B_0B_2.}                                      \tag{1.3}
\]

## 2. The unweighted polynomial is a Legendre transform

Start with

\[
 F_n(z)=\sum_{k=0}^n(-1)^k\binom nk^2z^k.
\]

The classical Legendre identity is

\[
 F_n(z)=(1+z)^nP_n\!\left({1-z\over1+z}\right).             \tag{2.1}
\]

The zeros of `P_n` are simple and belong to `(-1,1)`.  Under
`z=(1-x)/(1+x)`, they become `n` simple positive zeros of `F_n`.

Now apply the diagonal coefficient multiplier

\[
 \gamma_k=(K)_k^{\rm fall}\quad(0\leq k\leq K),
 \qquad \gamma_k=0\quad(k>K).
\]

Its exponential generating polynomial is

\[
 \sum_{k\geq0}{\gamma_kz^k\over k!}=(1+z)^K.                 \tag{2.2}
\]

Thus `gamma` is a Polya--Schur multiplier sequence.  The strict finite
form is visible without relying on the repeated zero of (2.2): its
degree-`n` symbol is the reciprocal Laguerre polynomial

\[
 \sum_{k=0}^n\binom nk(K)_k^{\rm fall}z^k
 =n!z^nL_n^{(K-n)}(-1/z).                                   \tag{2.3}
\]

When `K>=n`, the Laguerre parameter is `K-n>=0`, so this symbol has
`n` simple negative zeros.  The strict finite Schur--Szego composition
theorem therefore says that its diagonal action takes a polynomial
with simple same-sign zeros to one with simple same-sign zeros.  All
multipliers through degree `n` are strictly positive, so the degree and
the alternating coefficient signs are unchanged.  Consequently

\[
 \boxed{H\text{ has }n\text{ simple positive zeros}.}        \tag{2.4}
\]

The non-strict Polya--Schur statement alone would only give real roots;
the strict same-sign form is needed below to exclude a multiple root at
the evaluation point.

## 3. The Euler factor preserves positivity and gives strict interlacing

Let the roots of `H` be

\[
 0<r_1<\cdots<r_n
\]

and suppose `c>n`.  Away from these roots,

\[
 {Q(z)\over H(z)}
 =1-{1\over c}\sum_{i=1}^n{z\over z-r_i}=:g(z),
 \qquad
 g'(z)={1\over c}\sum_{i=1}^n{r_i\over(z-r_i)^2}>0.          \tag{3.1}
\]

On each interval `(r_i,r_{i+1})`, the function `g` increases from
minus infinity to plus infinity.  On `(r_n,infinity)` it increases from
minus infinity to `1-n/c>0`.  Hence `Q` has exactly one root in every
one of these `n` intervals.  In particular,

\[
 \boxed{Q\text{ has }n\text{ simple positive zeros and strictly
 interlaces }H.}                                             \tag{3.2}
\]

For the target range,

\[
 K=66N\geq n=m+1,
 \qquad c=118N>m+1=n
 \qquad(1\leq m\leq4N),                                     \tag{3.3}
\]

so both zero theorems apply uniformly.

## 4. Logarithmic curvature proves the reverse Turan inequality

Write the positive roots of `Q` as `s_1,...,s_n`.  If `Q(1)` is
nonzero, then

\[
 \theta^2\log Q(1)
 =-\sum_{i=1}^n{s_i\over(1-s_i)^2}<0.                        \tag{4.1}
\]

Since

\[
 \theta^2\log Q(1)
 ={Q(1)\theta^2Q(1)-(\theta Q(1))^2\over Q(1)^2},            \tag{4.2}
\]

equations (1.1) and (4.1) give

\[
 B_1^2-B_0B_2=-Q(1)^2\theta^2\log Q(1)>0.                   \tag{4.3}
\]

There is no exceptional zero-denominator case.  If `Q(1)=0`, (3.2)
makes `1` a simple root, so `B_0=0` and

\[
 B_1^2-B_0B_2=(\theta Q(1))^2=(Q'(1))^2>0.                  \tag{4.4}
\]

This proves the first-pair inequality (3.6) of Note 1966 for every
scale and every required order.  It proves only the first paired
Neville block; the later kernel-dependent blocks remain open.

## 5. Why the parameter inequalities matter

The root proof actually gives a clean general chamber:

\[
 K\geq n,\qquad c>n.                                        \tag{5.1}
\]

At `c=n`, the leading coefficient of `Q` vanishes and its degree drops.
For `0<c<n`, equation (3.1) produces one negative root instead of the
last positive root, so the logarithmic-curvature argument is no longer
valid.  The reverse Turan inequality genuinely fails inside that wider
continuous parameter region.  For example, at `n=2,K=4`, direct exact
calculation gives

\[
 B_1^2-B_0B_2={16(2c-3)(5c-8)\over c^2},                    \tag{5.2}
\]

which is negative for `3/2<c<8/5`.  Thus the target inequality
`c=2L>n` is a structural positive-root condition, not a disposable
numerical margin.

The checker verifies all polynomial identities, root/interlacing
claims at representative exact parameters, the counterexample (5.2),
and expands the former finite evidence to all `N<=60`, `m<=4N`.

Run

    python tools/check-note1969-polya-schur-first-pair.py
