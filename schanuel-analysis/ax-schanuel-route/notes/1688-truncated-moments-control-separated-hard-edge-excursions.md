# Note 1688. Truncated moments control separated hard-edge excursions

## 1. Exact truncated determinant

Use the notation of Notes 1683 and 1685.  Thus

\[
 w(s)=\prod_{m=1}^S(x_m+s)^{-q_m},\qquad
 Q=\sum_mq_m=N+d,
\]

and \(0\leq\beta _1<\cdots <\beta_d<N\).  For an interval
\(I\subset(0,\infty)\), put

\[
 \mu_I(a)=\int_I s^a w(s)\,ds,
 \qquad D_I=\det\bigl(\mu_I(i-1+\beta_j)\bigr)_{i,j=1}^d.
\]

Andreief, with both alternants given their positive order on
\(0<s_1<\cdots<s_d\), gives the exact identity

\[
 \boxed{\quad
 \Pr\{s_i\in I\ (1\leq i\leq d)\}=D_I/D_{(0,\infty)}.
 \quad}                                                        \tag{1.1}
\]

Consequently the missing compact-mass assertion of Note 1683 is
equivalent to

\[
 \det\left(\int_{T^{-K}}^{T^K}s^{i-1+\beta_j}w(s)\,ds\right)
 \geq e^{-CT\log T}
 \det\left(\int_0^\infty s^{i-1+\beta_j}w(s)\,ds\right).       \tag{1.2}
\]

This is a precise truncated-moment formulation; entrywise truncation
bounds are not enough because an inverse moment matrix can amplify them.

## 2. A rigorous separated hard-edge lemma

Let \(f_{\mathbf r}(y)\) denote the unnormalised conditional density of
the smallest particle \(y=s_1\), with
\(\mathbf r=(s_2,\ldots,s_d)\) fixed.  If

\[
 0<y<z\leq s_2/2,
\]

then

\[
 \frac{f_{\mathbf r}(y)}{f_{\mathbf r}(z)}
 \leq 2^{d-1}e^{Qz/x_-}
 \left(1+\frac{\log(z/y)}{\log2}\right)^{d-1}
 \left(\frac yz\right)^{\beta_1},                              \tag{2.1}
\]

where \(x_-=\min_mx_m\).

Here is a proof which does not use a peeling map.  Write
\(t_i=\log s_i\).  The positive HCIZ representation is

\[
 \det(e^{t_i\beta_j})=c_d\Delta(\mathbf t)\Delta(\boldsymbol\beta)
 H(\mathbf t),\qquad
 H(\mathbf t)=\int_{U(d)}e^{\operatorname{tr}(TUBU^*)}\,dU.
\]

Differentiating under this compact integral shows

\[
 \beta_1\leq\partial_{t_1}\log H\leq\beta_d.                  \tag{2.2}
\]

Thus, for \(y<z\), \(H(\log y,\mathbf t')/H(\log z,\mathbf t')
\leq(y/z)^{\beta_1}\).  The ordinary Vandermonde ratio is at most
\(2^{d-1}\).  The logarithmic Vandermonde ratio is at most

\[
 \prod_{i=2}^d
 \frac{\log(s_i/y)}{\log(s_i/z)}
 \leq\left(1+\frac{\log(z/y)}{\log2}\right)^{d-1}.
\]

Finally
\(w(y)/w(z)\leq\exp(Q(z-y)/x_-)\).  These four bounds prove (2.1).

The pointwise estimate cannot be integrated merely by integrating its
unbounded logarithmic factor: the shifted density could in principle be
concentrated where that factor is large.  The missing anti-concentration
input is elementary here.  For
\(2\varepsilon\leq z\leq3\varepsilon\) and
\(s_2\geq6\varepsilon\), direct logarithmic differentiation of the same
HCIZ factorisation gives

\[
 \left|\frac d{dz}\log f_{\mathbf r}(z)\right|
 \leq \frac{d-1}{s_2-z}
 +\frac{d-1}{z\log(s_2/z)}+\frac{\beta_d}{z}+\frac Q{x_-}
 \leq \frac{C(d+\beta_d)}{\varepsilon}+\frac Q{x_-}.            \tag{2.3}
\]

Indeed, the four terms respectively bound the ordinary Vandermonde,
the logarithmic Vandermonde, the HCIZ factor using (2.2), and the
weight.  Hence, with \(z_0=5\varepsilon/2\),

\[
 \int_{2\varepsilon}^{3\varepsilon}f_{\mathbf r}(z)\,dz
 \geq \varepsilon f_{\mathbf r}(z_0)
 \exp\{-C(d+\beta_d)-Q\varepsilon/x_-\}.                        \tag{2.4}
\]

For every \(0<y<\varepsilon\), apply (2.1) with this fixed \(z_0\),
which is at most \(s_2/2\).  Now the only density value on the right is
the fixed number \(f_{\mathbf r}(z_0)\), so integration is legitimate.
Using

\[
 \int_0^1(A+B|\log u|)^m\,du
 \leq e^{A/B}B^m m!\qquad(A,B>0),                              \tag{2.5}
\]

(expand the power and use
\(\int_0^1|\log u|^kdu=k!\)),

gives

\[
 \int_0^\varepsilon f_{\mathbf r}(y)\,dy
 \leq \exp\{C d\log(d+1)+C\beta_d+4Q\varepsilon/x_-\}
 \int_{2\varepsilon}^{3\varepsilon}f_{\mathbf r}(z)\,dz.      \tag{2.6}
\]

The constant is absolute (and harmlessly absorbs \(\log2\)); dropping
\((y/z_0)^{\beta_1}\leq1\) makes the estimate uniform down to
\(\beta_1=0\).  For \(d=O(T)\), \(\beta_d=O(\sqrt T)\), and
\(\varepsilon=T^{-K}\), (2.6) costs only \(\exp(O(T\log T))\).

Equivalently, if \(E_1\) is the event

\[
 s_1<\varepsilon,qquad s_2\geq6\varepsilon,
\]

and \(G_1\) is obtained by replacing the first condition by
\(2\varepsilon<s_1<3\varepsilon\), then

\[
 \Pr(E_1)\leq e^{C T\log T}\Pr(G_1).                           \tag{2.7}
\]

This proves the required scale for every isolated one-particle
hard-edge excursion.

## 3. What remains, exactly

The complement of the separated event contains

\[
 \boxed{\quad s_2<6T^{-K}.\quad}                               \tag{3.1}
\]

That is a genuine multi-particle hard-edge cluster.  Repeating (2.4)
one particle at a time can charge \(d\log d\) at each of \(d\) levels,
which is \(O(T^2\log T)\), too large.  A block HCIZ estimate must move
the whole terminal cluster with one \(O(d\log d)\) charge.  No such
uniform block estimate is proved here.

The same obstruction appears in (1.2) as the possible ill-conditioning
of the full moment matrix: scalar tail estimates control individual
entries, but not the smallest singular value of the truncated moment
operator.  The classical Jacobi/Jacobi--Pi\~neiro hard-edge kernels
handle arithmetic exponent strings or fixed multiplicities; they do
not directly provide a bound uniform for an arbitrary economical set
of \(d\asymp T\) frequencies with only polynomial gap control.

Thus the strongest unconditional conclusion is:

> all isolated hard-edge excursions already have the desired
> \(e^{O(T\log T)}\) comparison; compact mass is now reduced to a
> simultaneous multi-particle hard-edge cluster inequality, equivalently
> the determinant bound (1.2).

This does not revive the conditional dyadic peeling of Note 1685.

## 4. Finite checks

`tools/check-truncated-moment-hard-edge.py` verifies Andreief's
truncated determinant ratio in dimension two, the HCIZ derivative
interval by direct unitary sampling, inequality (2.1), the explicit
log-density derivative bound (2.3), the integrated comparison (2.6) on
finite generalised Vandermonde examples, and the factorial
logarithmic-moment bound (2.5).
