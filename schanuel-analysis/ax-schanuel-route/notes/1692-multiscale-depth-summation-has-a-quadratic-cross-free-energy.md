# Note 1692. Exact multiscale summation leaves a quadratic cross free energy

## 1. Outcome

The proposed amortization in Note 1690 is false if it uses only ordinary
Vandermonde repulsion and hard-edge volume.  Passing to depths and integrating
the whole ordered cone exactly does improve substantially on pairwise
pointwise maximization, but a balanced cluster still retains a positive
$\Theta(k(d-k))$ free energy from the cross
$\Delta(\log)$ factors.  In particular it is not reduced to
$O(d\log d)$ by these two mechanisms alone.

The counterexample below is an exact integrated computation, first in the
confluent frequency limit and then for polynomially separated frequencies by
a quantitative HCIZ comparison.  It is not merely a configuration at which
the pointwise compression is large.  The separated example is not asserted to
be an actual orbit-grid subset; it shows that frequency gaps and the bound
$\beta_d=O(\sqrt T)$ alone do not rescue this transport.  Additional
orbit-grid structure or a different global determinant argument could still
prove compact mass.

## 2. Depth variables and the exact model integral

Scale $\varepsilon$ to one and write

\[
 x_i=\frac{y_i}{\varepsilon}=T^{-u_i}=e^{-v_i},
 \qquad v_i=u_i\log T.
\]

The order $0<x_1<\cdots<x_k<1$ becomes
$v_1>\cdots>v_k>0$.  In the confluent frequency limit,

\[
 \frac{\det(x_i^{\beta_j})}{\Delta(\boldsymbol\beta)}
 \longrightarrow c_k\Delta(\log\mathbf x),
\]

and the HCIZ factor tends to one.  If there are $q=d-k$ outside particles,
the leading deep cross factor is $v_i^q$.  The ordinary Vandermonde, the
logarithmic Vandermonde, and the volume therefore give the exact positive
partition function

\[
 Z_{k,q}=\int_{v_1>\cdots>v_k>0}
 |\Delta(e^{-\mathbf v})|\,\Delta(\mathbf v)
 \prod_{i=1}^k e^{-v_i}v_i^q\,d\mathbf v.                  \tag{2.1}
\]

This is already the requested non-pairwise multiscale sum.  The factor
$e^{-v_i}$ is precisely the volume cost $dx_i$, while
$\Delta(e^{-\mathbf v})$ is the full ordinary-Vandermonde energy.

Andreief evaluates (2.1) without an estimate.  Since

\[
 \int_0^\infty e^{-av}v^{q+b-1}\,dv
 =\frac{\Gamma(q+b)}{a^{q+b}},
\]

one gets

\[
 Z_{k,q}=\frac1{k!}
 \det\left(\frac{\Gamma(q+b)}{a^{q+b}}\right)_{a,b=1}^k.
                                                                    \tag{2.2}
\]

Factoring columns and rows and dividing by the $q=0$ value gives

\[
 \boxed{
 \frac{Z_{k,q}}{Z_{k,0}}
 =\frac{\displaystyle\prod_{b=1}^k\Gamma(q+b)/\Gamma(b)}
        {(k!)^q}
 =\prod_{b=1}^k\prod_{\ell=0}^{q-1}
   \left(1+\frac{\ell}{b}\right).}                         \tag{2.3}
\]

Thus the ordinary Vandermonde and volume have already been summed exactly;
there is no unused repulsion with which to cancel the product in (2.3).

The same integral remains exact after an HCIZ penalty.  Put

\[
 Z_{k,q}(\eta)=\int_{v_1>\cdots>v_k>0}
 |\Delta(e^{-\mathbf v})|\Delta(\mathbf v)
 \prod_i e^{-(1+\eta)v_i}v_i^q\,d\mathbf v.
\]

Replacing $a$ by $a+\eta$ in (2.2), and using the Vandermonde in
$1/(a+\eta)$, gives another exact identity:

\[
 \boxed{
 \frac{Z_{k,q}(\eta)}{Z_{k,q}(0)}
 =\prod_{a=1}^k\left(\frac{a}{a+\eta}\right)^{q+k}.}       \tag{2.4}
\]

## 3. Balanced clusters have quadratic cost

Put $k=q=m$.  Then

\[
 \log\frac{Z_{m,m}}{Z_{m,0}}
 =\sum_{b=1}^m\sum_{\ell=0}^{m-1}
   \log\left(1+\frac\ell b\right).                          \tag{3.1}
\]

For every $b\le m$ and $\ell\ge m/2$, the summand is at least
$\log(3/2)$.  Hence

\[
 \log\frac{Z_{m,m}}{Z_{m,0}}
 \ge m\lfloor m/2\rfloor\log(3/2).                         \tag{3.2}
\]

Conversely, summing
$\log(1+m/b)$ shows that (3.1) is $O(m^2)$.  More precisely, its Riemann-sum
limit is

\[
 \lim_{m\to\infty}\frac1{m^2}
 \log\frac{Z_{m,m}}{Z_{m,0}}
 =\int_0^1\!\int_0^1\log(1+y/x)\,dy\,dx
 =2\log2-\frac12.                                           \tag{3.3}
\]

The residual is therefore genuinely quadratic, not an artifact of a crude
upper bound.

## 4. Embedding the exact sum in the block translation

This free energy survives bounded cross denominators.  Condition on $q$
distinct outside particles

\[
 6\varepsilon\le r_1<\cdots<r_q\le6.1\varepsilon
\]

and translate the $k$-cluster by $2\varepsilon$.  After scaling
$\varepsilon=1$, for $x_i=e^{-v_i}$ one has

\[
 \log(r_j/x_i)=v_i+\log r_j\ge v_i,
 \qquad
 \log\frac{r_j}{x_i+2}\leq\log(6.1/2)<\frac65.              \tag{4.1}
\]

Internal ordinary Vandermondes are unchanged by translation, while

\[
 \log(x_j/x_i)
 \ge\log\frac{x_j+2}{x_i+2}.                               \tag{4.2}
\]

The ordinary cross factors and the decreasing weight both favour the
untranslated cluster.  In the confluent-frequency model the HCIZ factor is
one.  Consequently the ratio of the integrated untranslated conditional
mass to its translated mass is bounded below by

\[
 \frac{Z_{k,q}}{(6/5)^{kq}Z_{k,0}}.                         \tag{4.3}
\]

For even $k=q=m$, (3.2) makes this at least

\[
 \left(\frac{\sqrt{3/2}}{6/5}\right)^{m^2}
 =\left(\frac{25}{24}\right)^{m^2/2}.                      \tag{4.4}
\]

Since $d=2m$, (4.4) is $e^{c d^2}$.  This is an integrated lower bound on
the cost of the block move, not a pointwise singular configuration.

There is also a genuinely separated version.  Take
$\beta_j=(j-1)\delta$ for $1\le j\le d$ and put
$\eta=\beta_d=(d-1)\delta$.  Along the translation, the HCIZ derivative
bound gives

\[
 \frac{H(\log\mathbf x,\log\mathbf r)}
      {H(\log(\mathbf x+2),\log\mathbf r)}
 \ge \exp\left\{-\eta\sum_{i=1}^k(v_i+\log3)\right\}.       \tag{4.5}
\]

Thus (4.3) remains valid with $Z_{k,q}$ replaced by
$e^{-\eta k\log3}Z_{k,q}(\eta)$.  Formula (2.4) shows that the additional
logarithmic loss is at most

\[
 (q+k)\eta\sum_{a=1}^k\frac1a+\eta k\log3.                 \tag{4.6}
\]

For $k=q=d/2$ and $\delta=d^{-A}$, this is
$O(d^{2-A}\log d)$, whereas (4.4) supplies $c d^2$.  Hence for every fixed
$A>0$ the same block translation has cost $e^{\Theta(d^2)}$ for all
sufficiently large even $d$, despite distinct polynomially separated
frequencies.  Taking, for example, $A\ge1$ and $T=d$ also keeps
$\beta_d=O(1)\subset O(\sqrt T)$.

## 5. What the counterexample does and does not say

The depth substitution correctly identifies the cancellation that occurs:
for separated depths, the factor
$T^{-\sum_i i u_i}$ coming from volume and ordinary Vandermonde absorbs the
linear-in-depth part of internal logarithmic compression.  Formula (2.3)
shows what remains after this cancellation.  The cross polynomial has degree
$q$ in each depth, and its Gamma moments leave a balanced
$\Theta(kq)$ entropy.

Therefore a successful $e^{O(d\log d)}$ hard-edge theorem cannot come from
ordinary Vandermonde/volume amortization alone.  It must use at least one
additional input, for example:

1. a quantitative HCIZ penalty for the actual separated frequencies;
2. a global determinant or truncated-moment comparison that cancels the
   cross partition ratio before taking absolute values; or
3. a different transport whose target retains the cross logarithmic moments.

Equations (2.4)--(4.6) avoid a continuity argument and make the separated
counterexample uniform on the whole depth cone.  They disprove an
$e^{O(d\log(d/h))}$ block-translation estimate based only on a gap
$h=d^{-A}$, the frequency range, ordinary repulsion, and volume.  They do not
show that the special two-dimensional orbit grid contains these arithmetic
progressions, and therefore do not disprove every possible economical-grid
compact-mass theorem.

`tools/check-multiscale-depth-partition.py` verifies the Andreief determinant,
the product formulas (2.3)--(2.4), the balanced quadratic lower bound, and the
constant in (4.4) in exact arithmetic.
