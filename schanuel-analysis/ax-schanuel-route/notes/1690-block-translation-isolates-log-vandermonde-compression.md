# Note 1690. Block translation isolates logarithmic-Vandermonde compression

## 1. Conditional block and the one-shot map

Continue with the positive density of Notes 1685 and 1688.  Condition on
the outside particles

\[
 6\varepsilon\leq r_1<\cdots<r_{d-k},
\]

and let \(0<y_1<\cdots<y_k<\varepsilon\).  Translate the entire hard-edge
cluster once,

\[
 \Phi_a(\mathbf y)=(y_1+a,\ldots,y_k+a),\qquad a=2\varepsilon. \tag{1.1}
\]

This map is injective, has Jacobian one, preserves every ordinary
Vandermonde factor internal to the block, and sends the block into
\((2\varepsilon,3\varepsilon)^k\).

Write the alternant through HCIZ as

\[
 \det(s_i^{\beta_j})=c_d\Delta(\log\mathbf s)
 \Delta(\boldsymbol\beta)H(\log\mathbf s),
\quad
 H(\mathbf t)=\int_{U(d)}e^{\operatorname{tr}(TUBU^*)}\,dU.     \tag{1.2}
\]

Because every \(\beta_j\geq0\),

\[
 \partial_{t_i}\log H
 =\mathbb E_T (UBU^*)_{ii}\in[\beta_1,\beta_d].                 \tag{1.3}
\]

All first \(k\) logarithmic coordinates increase under (1.1), so

\[
 H(\log\mathbf y,\log\mathbf r)
 \leq H(\log(\mathbf y+a),\log\mathbf r).                       \tag{1.4}
\]

The weights cost only

\[
 \prod_{i=1}^k\frac{w(y_i)}{w(y_i+a)}
 \leq e^{kQa/x_-}.                                               \tag{1.5}
\]

For every ordinary cross factor,

\[
 \frac{r_j-y_i}{r_j-y_i-a}\leq2,                                \tag{1.6}
\]

so the complete conditional-density comparison is

\[
 \boxed{\quad
 \frac{F(\mathbf y\mid\mathbf r)}
      {F(\mathbf y+a\mid\mathbf r)}
 \leq 2^{k(d-k)}e^{kQa/x_-}\,\mathcal C_a(\mathbf y,\mathbf r),
 \quad}                                                          \tag{1.7}
\]

where the sole uncontrolled term is the exact logarithmic compression

\[
 \mathcal C_a=
 \prod_{1\leq i<j\leq k}
 \frac{\log(y_j/y_i)}{\log((y_j+a)/(y_i+a))}
 \prod_{i\leq k,\,j\leq d-k}
 \frac{\log(r_j/y_i)}{\log(r_j/(y_i+a))}.                        \tag{1.8}
\]

Thus a block move avoids \(k\) separate HCIZ tube charges.  No
unproved integration has occurred in (1.7).

## 2. A rigorous regular-layer theorem

Fix \(A,K_0,K_1>0\), put \(\varepsilon=T^{-K_0}\), and restrict the
cluster to the regular layer

\[
 y_1\geq\varepsilon T^{-A}.                                     \tag{2.1}
\]

Assume also that all nodes \(x_m\) stay in a fixed compact subset of
\((0,\infty)\) and \(r_j\leq T^{K_1}\).  The mean-value theorem gives,
for internal pairs,

\[
 \frac{\log(y_j/y_i)}{\log((y_j+a)/(y_i+a))}
 \leq \frac{y_j+a}{y_i}
 \leq 3T^A.                                                      \tag{2.2}
\]

For cross pairs, the denominator is at least \(\log2\), while the
numerator is at most \((A+K+1)\log T+O(1)\).  Hence

\[
 \log\mathcal C_a
 \leq \binom{k}{2}(A\log T+\log3)
 +k(d-k)\{\log\log T+O_{A,K_0,K_1}(1)\}.                       \tag{2.3}
\]

Combining (1.7)--(2.3) proves the one-shot regular-layer comparison

\[
 \log\frac{F(\mathbf y\mid\mathbf r)}
               {F(\Phi_a\mathbf y\mid\mathbf r)}
 \leq O(k(d-k)\log\log T)+O_A(k^2\log T)+O(kQ\varepsilon).      \tag{2.4}
\]

For every fixed cluster size \(k\), this is \(O(d\log\log T+\log T)\),
strictly within the required \(O(T\log T)\) budget.  More generally it
removes the extra factor \(\log T\) from the \(k(d-k)\) cross charge;
the price depending on the internal cluster is only \(O_A(k^2\log T)\).

Because (1.1) maps the regular layer injectively and has unit Jacobian,
(2.4) may be integrated over any measurable subset of that layer with
no product-integral or anti-concentration assumption.

There is also a complementary one-shot estimate for a uniformly deep
block.  If \(y_k\leq\varepsilon T^{-A}\), use the dilation
\(z_i=T^Ay_i\).  Internal ordinary Vandermonde factors gain
\(T^{A k(k-1)/2}\), internal logarithmic Vandermonde factors are
unchanged, and HCIZ again increases.  The Jacobian contributes
\(T^{-Ak}\).  Since \(z_i\leq\varepsilon\) and \(r_j\geq6\varepsilon\),
the ordinary cross factors cost at most \(2^{k(d-k)}\), while

\[
 \frac{\log(r_j/y_i)}{\log(r_j/z_i)}
 =1+\frac{A\log T}{\log(r_j/z_i)}
 \leq1+\frac{A\log T}{\log6}.                                  \tag{2.5}
\]

Thus every measurable uniformly deep layer has the integrated bound

\[
 \log\frac{\int_EF(\mathbf y\mid\mathbf r)d\mathbf y}
               {\int_{T^AE}F(\mathbf z\mid\mathbf r)d\mathbf z}
 \leq O(k(d-k)\log\log T)+O(kQ\varepsilon)
 -A\left\{\binom{k}{2}+k\right\}\log T.                        \tag{2.6}
\]

The negative term is genuine repulsion gain.  Hence the unbounded
compression in Section 3 is not an obstruction when the *whole* block
is deep; it occurs in mixed-scale clusters, where \(y_1\) is extremely
small but \(y_k\) is not.

## 3. Why the singular layers cannot be discarded pointwise

There is no configuration-uniform replacement of (2.3) when the lower
floor in (2.1) is removed.  Already take
\(d=k=2\), \(\boldsymbol\beta=(0,h)\) with \(0<h<1\), and
\((y_1,y_2)=(\rho,2\rho)\).  Then

\[
 \frac{\det(y_i^{\beta_j})}
      {\det((y_i+a)^{\beta_j})}
 =\frac{(2^h-1)\rho^h}
 {(a+2\rho)^h-(a+\rho)^h}
 \sim\frac{2^h-1}{ha^{h-1}}\rho^{h-1}\longrightarrow\infty.   \tag{3.1}
\]

This is precisely logarithmic-Vandermonde compression; the HCIZ factor
itself has the favourable sign (1.4).  Consequently a complete block
proof must integrate the singular layers using their small volume and
the original alternant vanishing.  A uniform pointwise block bound is
false even before distinct nodes or outside particles enter.

The remaining target is now exact:

> sum the mixed-scale layers where
> \(y_1<\varepsilon T^{-A}<y_k\), retaining the
> alternant's vanishing, with total cost \(e^{O(d\log d)}\) uniformly
> for \(k\leq d\), and remove or amortise the
> \(k(d-k)\log\log T\) cross entropy for growing clusters.

Iterating the one-particle estimate of Note 1688 does not supply this;
nor does (2.4) when \(k\asymp d\), since its regular cross term can then
be quadratic.  This note therefore proves a fixed-\(k\) block theorem
and identifies the two quantitative issues for growing clusters:
the extreme lower-floor layers and the \(k(d-k)\) cross entropy.

## 4. Checks

`tools/check-block-hard-edge-translation.py` checks the exact factor
decomposition (1.7), the bounds (2.2)--(2.3), HCIZ coordinate
monotonicity on sampled convex combinations, and the asymptotic
counterexample (3.1), as well as the logarithmic-Vandermonde invariance
and cross bound for the deep dilation (2.5).  It does not claim to sum
the mixed-scale layers.
