# Note 1697. Multiplicative moments prove the logarithmic fallback event

## 1. Statement

Use the positive ensemble of Notes 1683--1694:

\[
 d\mu(\mathbf s)=Z^{-1}\Delta(\mathbf s)
 \det(s_i^{\beta_j})\prod_{i=1}^d
 \prod_{m=1}^S(x_m+s_i)^{-q_m}\,d\mathbf s                 \tag{1.1}
\]

on $0<s_1<\cdots<s_d$, where

\[
 Q=\sum_mq_m=N+d,\quad
 0\le\beta_1<\cdots<\beta_d\le B\sqrt T,\quad
 d\le C T,\quad N\asymp T,                                  \tag{1.2}
\]

the nodes lie in a fixed compact subset
$0<x_-\le x_m\le x_+<\infty$, and the frequency gaps are at least
$T^{-A}$.  Then there is a fixed $K$ such that, for all large $T$,

\[
 \boxed{
 \Pr\left\{s_{\max}\le T^K,
 \ \log(1+\|\log\mathbf s\|_2)\le K\log T\right\}
 \ge 1-e^{-cT\log T}.}                                      \tag{1.3}
\]

This is stronger than the $e^{-O(T\log T)}$ mass required in (5.3) of
Note 1694.  It permits particles as small as $\exp(-T^K)$ and does not imply
polynomial compact mass.

## 2. The exact coalesced partition function

First take all nodes equal to $x$.  Scaling reduces to $x=1$.  Andreief and
the beta integral give

\[
 Z_{Q,1}(\boldsymbol\beta)
 =\det\left(B(i+\beta_j,Q-i-\beta_j)\right)_{i,j=1}^d.
\]

Writing $N=Q-d$ and evaluating the polynomial determinant yields

\[
 \boxed{
 Z_{Q,1}(\boldsymbol\beta)=
 \frac{C_d(Q)}{\Gamma(Q)^d}\Delta(\boldsymbol\beta)
 \prod_{j=1}^d\Gamma(1+\beta_j)\Gamma(N-\beta_j),}          \tag{2.1}
\]

where

\[
 C_d(Q)=\prod_{h=1}^{d-1}(Q-h)^{d-h}.                        \tag{2.2}
\]

Only ratios of (2.1) will be used.

Uniformly shifting every frequency is exactly a multiplicative moment:

\[
 \mathbb E\left(\prod_i s_i^{-a}\right)
 =\frac{Z_{Q,1}(\boldsymbol\beta-a\mathbf1)}
        {Z_{Q,1}(\boldsymbol\beta)}.                         \tag{2.3}
\]

For $a=1/2$, this is legal even when $\beta_1=0$, since the lower integrability
condition is $\beta_1-a>-1$.  Formula (2.1) gives

\[
 \log\mathbb E\left(\prod_i s_i^{-1/2}\right)
 \le C d\log T.                                              \tag{2.4}
\]

The Vandermonde is unchanged.  This is precisely why a uniform negative
shift is economical.

## 3. General nodes are stochastically sandwiched

We use the following standard compound-kernel lemma in its strict form:
if $\gamma_1<\cdots<\gamma_d$, then

\[
 (t_1,\ldots,t_d)\longmapsto
 \det(e^{t_i\gamma_j})_{i,j=1}^d
\]

is MTP2 on $t_1<\cdots<t_d$.  It follows by checking the adjacent
two-coordinate lattice inequality with the Desnanot--Jacobi identity;
the required minors are positive because the exponential kernel is strictly
totally positive.  Coordinatewise increasing changes of variables preserve
the lattice inequality.  Applying the lemma once with
$\gamma_j=j-1$ and once with $\gamma_j=\beta_j$ shows that the density core

\[
 \Delta(\mathbf s)\det(s_i^{\beta_j})
\]

is multivariate totally positive of order two on the ordered chamber.
Multiplication by one-variable weights preserves MTP2.

Relative to the coalesced $x_-$ ensemble, the likelihood ratio of (1.1) is

\[
 \prod_{i,m}\left(\frac{x_-+s_i}{x_m+s_i}\right)^{q_m},     \tag{3.1}
\]

which is coordinatewise increasing.  Relative to the coalesced $x_+$
ensemble, the analogous ratio is coordinatewise decreasing.  The MTP2
association inequality therefore gives the stochastic sandwich

\[
 \mu_{x_-}\preceq_{\rm st}\mu_{\mathbf x}
 \preceq_{\rm st}\mu_{x_+}.                                 \tag{3.2}
\]

Consequently decreasing observables, such as $(\prod s_i)^{-1/2}$, are
bounded above by their expectation under $x_-$; increasing observables are
bounded above under $x_+$.  Scaling $s_i=x t_i$ adds only $O(d)$ to the
logarithm of (2.4).  Thus for the original ensemble

\[
 \boxed{
 \log\mathbb E\left(\prod_i s_i^{-1/2}\right)
 \le C d\log T.}                                             \tag{3.3}
\]

This is the only place where total positivity, rather than a pointwise
comparison of weights, is needed.  A pointwise comparison would cost
$O(Qd)=O(T^2)$ and would not prove the theorem.

## 4. The maximum uses a one-column shift, not a uniform shift

For an integer $c>0$, let $p_c(\mathbf s)=\sum_i s_i^c$.  Alternant
multilinearity gives the exact identity

\[
 p_c(\mathbf s)A_{\boldsymbol\beta}(\mathbf s)
 =\sum_{j=1}^d
 A_{\boldsymbol\beta+c e_j}(\mathbf s).                    \tag{4.1}
\]

Terms on the right may vanish or acquire a sorting sign.  Taking absolute
values after integration and using (2.1) is nevertheless legitimate.

Choose

\[
 c=\left\lfloor\frac{N-\beta_d}{2}\right\rfloor\asymp T.   \tag{4.2}
\]

Every shifted exponent remains below $N$.  In the ratio associated with the
$j$-th term, only the $j$-th gamma factors and the $d-1$ Vandermonde factors
involving $\beta_j$ change.  The polynomial gap hypothesis gives

\[
 \log\frac{|Z_{Q,1}(\boldsymbol\beta+ce_j)|}
                 {Z_{Q,1}(\boldsymbol\beta)}
 \le C T\log T.                                              \tag{4.3}
\]

After summing $d$ terms, scaling to $x_+$, and using (3.2),

\[
 \boxed{\log\mathbb E\,p_c(\mathbf s)\le C T\log T.}       \tag{4.4}
\]

This is the decisive saving.  A uniform positive shift would change every
column and can have an $O(T^2)$ logarithmic cost.  The maximum requires only
the one-column identity (4.1).

Since $s_{\max}^c\le p_c(\mathbf s)$, Markov gives

\[
 \Pr\{s_{\max}>T^K\}
 \le\exp\{-cK\log T+CT\log T\}
 \le e^{-c_1T\log T}                                        \tag{4.5}
\]

once the fixed $K$ is large enough.

## 5. The product moment gives the permitted exponential lower edge

By (3.3) and Markov,

\[
 \Pr\left\{\prod_i s_i<e^{-T^K/4}\right\}
 \le\exp\{-T^K/8+CT\log T\}.                                \tag{5.1}
\]

On the complement of (4.5) and (5.1), put

\[
 L_+=\sum_i\log^+s_i,qquad L_-=\sum_i\log^-s_i.
\]

Then

\[
 L_+\le Kd\log T,qquad
 L_-=L_+-\sum_i\log s_i
 \le Kd\log T+T^K/4.                                       \tag{5.2}
\]

For $K>1$ and large $T$,

\[
 \|\log\mathbf s\|_2\le L_++L_-<T^K/2.                   \tag{5.3}
\]

Hence $1+\|\log\mathbf s\|_2<T^K$, which proves (1.3).  Notice that
(5.1) controls only the product.  Combined
with the upper maximum, that is enough for the logarithmic norm; no separate
negative moment for each particle and no polynomial lower edge are required.

## 6. Exact scope

The proof uses four quantitative inputs:

1. fixed compact node bounds $x_-,x_+$;
2. $N-\beta_d\asymp T$, needed for the large one-column shift;
3. polynomial frequency gaps, needed only in the shifted Vandermonde ratio;
4. positivity and MTP2 of the ordered generalized alternant ensemble.

The exact partition formula (2.1) applies only to a coalesced node.  General
nodes enter through stochastic sandwich (3.2), not through a falsely claimed
closed partition formula.  The negative shift is fixed at $1/2$ because
$\beta_1$ may be zero.  The conclusion is exactly the fallback event (5.3)
of Note 1694 and does not restore the stronger polynomial compact-mass box.

`tools/check-logarithmic-fallback-event.py` verifies the coalesced partition
factorization, both shift identities, the one-column power-sum identity,
finite instances of the MTP2 inequality, and the resulting moment ledgers.
The finite MTP2 checks are regression tests; the proof of that input is the
compound-kernel lemma above, not numerical sampling.
