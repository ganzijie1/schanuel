# Note 1681. The two-centre Schur tower has only linear exponential cost at fixed depth

## 1. Result

Let
\[
 0<x_1<x_2,\qquad N=2T,
\]
and define
\[
 R_k(n,\beta)=[x_1^T,\ldots,x_n^{T+k+1},\ldots,x_2^T]X^\beta .
 \tag{1.1}
\]
For fixed \(L\), take \(0<\beta_1<\cdots<\beta_{2L}<N\), with no
\(\beta_j\) integral, and put
\[
 \Delta_L=\det(R_k(n,\beta_j))_{
 1\leq n\leq2,\ 0\leq k<L;\ 1\leq j\leq2L}.
 \tag{1.2}
\]
The legal base-pivot column normalization is
\[
 \widehat\Delta_L={\Delta_L\over
 \prod_{j=1}^{2L}\binom{\beta_j}{N}}.
 \tag{1.3}
\]
Then
\[
\boxed{
 |\widehat\Delta_L|\geq
 {\{\prod_j(N-\beta_j)\}(x_2-x_1)^{L^2}\Delta(\beta)
 \over
 2^{2L}(4L)^{L(2L-1)}
 \{\prod_{r=1}^{2L-1}r!\}
 (x_2+4L)^{4LT+4L^2}}.}
 \tag{1.4}
\]
Thus, at fixed \(L,x_1,x_2\),
\[
 -\log|\widehat\Delta_L|
 =O_{L,x_1,x_2}\!\left(
 T-\log\Delta(\beta)-\sum_j\log(N-\beta_j)\right).
 \tag{1.5}
\]
The normalized analytic tower has linear exponential cost, not
\(T^2\) cost.

## 2. Exact Stieltjes formulas

For \(q\geq1\), \(-1<\beta<q\), and positive repeated knots,
\[
 {[y_0,\ldots,y_q]X^\beta\over\binom\beta q}
 ={\Gamma(q+1)\over\Gamma(q-\beta)\Gamma(\beta+1)}
 \int_0^\infty {s^\beta\,ds\over\prod_{a=0}^q(y_a+s)}.
 \tag{2.1}
\]
With
\[
 W_T(s)=\{(x_1+s)(x_2+s)\}^{-T},
\]
this gives
\[
 {R_k(n,\beta)\over\binom\beta{N+k}}
 ={\Gamma(N+k+1)\over
 \Gamma(N+k-\beta)\Gamma(\beta+1)}
 \int_0^\infty{s^\beta W_T(s)\over(x_n+s)^{k+1}}\,ds.
 \tag{2.2}
\]
Multiplication by the binomial and reflection give the cleaner raw
identity
\[
\boxed{
 R_k(n,\beta)=
 {(-1)^{N+k+1}\sin(\pi\beta)\over\pi}
 \int_0^\infty{s^\beta W_T(s)\over(x_n+s)^{k+1}}\,ds.}
 \tag{2.3}
\]
Thus columns contribute \(\sin(\pi\beta)\), rows contribute a confluent
Cauchy kernel, and every entry uses the same weight.

For (1.3), (2.3) becomes
\[
 {R_k(n,\beta)\over\binom\beta N}
 =(-1)^k A_N(\beta)
 \int_0^\infty{s^\beta W_T(s)\over(x_n+s)^{k+1}}\,ds,
 \tag{2.4}
\]
where
\[
 A_N(\beta)={\Gamma(N+1)\over
 \Gamma(N-\beta)\Gamma(\beta+1)}
 ={1\over B(\beta+1,N-\beta)}.
 \tag{2.5}
\]
Since
\[
 B(\beta+1,N-\beta)
 \leq\int_0^1(1-u)^{N-\beta-1}du={1\over N-\beta},
\]
we have
\[
 A_N(\beta)\geq N-\beta.
 \tag{2.6}
\]

## 3. Andreief and confluent Cauchy

Put \(m=2L\). Andreief applied to (2.4) yields, up to the known row
sorting sign,
\[
 \widehat\Delta_L=
 \{\prod_jA_N(\beta_j)\}
 \int_{0<s_1<\cdots<s_m}
 \det C(s)\det(s_a^{\beta_j})
 \prod_{a=1}^mW_T(s_a)\,ds_a,
 \tag{3.1}
\]
where \(C_{(n,k),a}=(x_n+s_a)^{-k-1}\).
The signs \((-1)^k\) occur twice for every \(k\), hence multiply to
\((-1)^{L(L-1)}=+1\); interleaving centre blocks adds only a known
permutation sign.

Confluence of the Cauchy determinant gives
\[
 |\det C(s)|={(x_2-x_1)^{L^2}\Delta(s)\over
 \prod_{n=1}^2\prod_{a=1}^{2L}(x_n+s_a)^L}.
 \tag{3.2}
\]
The exponent \(L^2\) is the product of the two row multiplicities.
There are no missing factorials because
\[
 (x+s)^{-k-1}={(-1)^k\over k!}\partial_x^k(x+s)^{-1}.
\]
For ordered \(s_a\geq1\), HCIZ gives
\[
 \det(s_a^{\beta_j})\geq
 {\Delta(\beta)\Delta(\log s)\over\prod_{r=1}^{m-1}r!}.
 \tag{3.3}
\]

Restrict (3.1) to
\[
 I_a=[2a-1,\,2a-\tfrac12]\qquad(1\leq a\leq m).
 \tag{3.4}
\]
This box has volume \(2^{-m}\), all pairwise gaps are at least one, and
\(s_a<4L\). Hence
\[
 \Delta(s)\geq1,\qquad
 \Delta(\log s)\geq(4L)^{-L(2L-1)}.
 \tag{3.5}
\]
The denominators from \(W_T\) and (3.2) are at most
\((x_2+4L)^{4LT+4L^2}\). Equations (2.6) and (3.2)--(3.5)
prove (1.4). This is a rigorous fixed-box estimate.

## 4. Explicit \(L=2\)

For \(0<\beta_1<\cdots<\beta_4<2T\),
\[
\boxed{
 {|\Delta_2|\over\prod_{j=1}^4|\binom{\beta_j}{2T}|}
 \geq
 {(x_2-x_1)^4\Delta(\beta)\prod_{j=1}^4(2T-\beta_j)
 \over192\,8^6\,(x_2+8)^{8T+16}}.}
 \tag{4.1}
\]
This holds for every \(T\).

As an independent check, for \(T>1\), integration by parts puts the
four rows against one \({\rm Beta}(T,T)\) measure. Their row functions
span \(\{1,t,t^{-1},(1-t)^{-1}\}\), and their collocation determinant is
\[
 -{16(T-1)^2\over(x_2-x_1)^2(T+1)^2}
 {\Delta(t)\over\prod_a t_a(1-t_a)}.
 \tag{4.2}
\]
Thus the four-particle integrand contains two Vandermondes, and
concentration at scale \(T^{-1/2}\) costs only a power of \(T\).

## 5. Schur ratios, growing depth, and primitive content

Let the frequency pairs be \(\Gamma_0,\ldots,\Gamma_{L-1}\), as in
Note 1678, and normalize each \(\Delta_\ell\) by all its base-pivot
binomials. Then
\[
 {\det K_\ell(\Gamma_\ell)\over
 \prod_{\beta\in\Gamma_\ell}\binom\beta N}
 ={\widehat\Delta_{\ell+1}\over\widehat\Delta_\ell}.
 \tag{5.1}
\]
At fixed \(L\), (1.4), the integral upper bound and Hadamard show that
every normalized adjacent ratio also has \(O_L(T)\), hence
\(O_L(T\log T)\), logarithmic cost.

The fixed-depth qualification is essential. In the Schneider--Lang
packet, \(L\) can satisfy \(L\asymp T\). Then the Cauchy factor
\((x_2-x_1)^{L^2}\), the Barnes factor in (3.3), and the two
Vandermonde energies have \(O(L^2\log L)\) bulk. The fixed-box bound is
then genuinely quadratic. The remaining analytic target is to prove
that this common bulk cancels in the adjacent Bareiss/Schur quotient
\(\widehat\Delta_{L+1}/\widehat\Delta_L\), leaving \(O(T\log T)\).
Identity (2.3) supplies the exact common-measure ensemble, but the
growing-depth edge-ratio estimate is not proved here.

There is nevertheless an exact solvable model for the required bulk
cancellation. Put \(d=SL\), \(A=S(T+L)=N+d\), and replace the
\(S\)-node weight by the single-node beta-prime weight
\((x+s)^{-A}\). Its ordered Andreief partition function is
\[
 Z_d(x;\beta)=\int_{0<s_1<\cdots<s_d}
 \Delta(s)\det(s_a^{\beta_j})
 \prod_{a=1}^d(x+s_a)^{-A}\,ds_a.
 \tag{5.2}
\]
The moments are
\[
 \begin{split}
 \mu_i(\beta)
 &=\int_0^\infty s^{\beta+i}(x+s)^{-A}ds\\
 &=x^{\beta+i-A+1}
 {\Gamma(\beta+1)\Gamma(A-d-\beta)\over\Gamma(A)}
 (\beta+1)_i(A-d-\beta)_{d-i-1}.
 \end{split}
 \tag{5.3}
\]
The coefficient determinant of the \(d\) polynomials
\[
 (\beta+1)_i(A-d-\beta)_{d-i-1},\qquad0\leq i<d,
\]
is exactly
\[
 \prod_{r=1}^{d-1}(A-r)^{d-r}.
 \tag{5.4}
\]
Consequently
\[
\boxed{
 Z_d=
 x^{\sum_j\beta_j-dN-d(d-1)/2}
 \Delta(\beta)
 \left\{\prod_{r=1}^{d-1}(N+d-r)^{d-r}\right\}
 \prod_{j=1}^d
 {\Gamma(\beta_j+1)\Gamma(N-\beta_j)\over\Gamma(N+d)}.}
 \tag{5.5}
\]
Equivalently, the middle product is
\(\prod_{r=1}^{d-1}(N+r)^r\). The key cancellation is now visible:
\(A-d=N=ST\) is independent of \(L\). When one layer is added,
\(d\) increases only by \(S\); the quotient of the middle products,
the Gamma denominators, and the new frequency-gap factors has
logarithm \(O_S(T\log T+q\log q)\) for \(d\asymp T\), under the usual
gap-height control. The model therefore has precisely the desired
edge, rather than bulk, cost.

For the genuine multi-node weight one has the positive sandwich
\[
 (x_S+s)^{-A}\leq\prod_{n=1}^S(x_n+s)^{-(T+L)}
 \leq(x_1+s)^{-A}.
 \tag{5.6}
\]
This proves comparison of each partition function, but it does **not**
yet prove the adjacent-ratio estimate: using different endpoints in
the numerator and denominator pays
\(\log(x_S/x_1)\,O(dN+d^2)=O(T^2)\). A same-weight free-energy
increment or Christoffel/biorthogonal norm formula is still required to
transfer the exact cancellation in (5.5) to distinct centres.

Finally, three arithmetic distinctions remain.

1. The proof uses \(0<\beta<N\). Frequencies outside this chamber need
   a shifted polynomial pivot or continuation argument.
2. The binomials in (1.3) are field-valued column normalizations.
   Re-inserting them has the usual \(O(T\log T+B)\) height cost.
3. Neither Andreief nor Bareiss identifies the field ratio with the
   primitive integral numerator. The gcd of all maximal minors remains
   a Fitting-content problem.

Thus Note 1681 proves the fixed-depth quantitative analytic theorem,
but not the \(L\asymp T\) Schur-ratio theorem, the selected-place
Liouville estimate, or Schanuel's conjecture.

The checker tools/check-two-centre-schur-tower-bound.py verifies
(2.1)--(2.4), the confluent Cauchy determinant through \(L=3\), (4.2),
the beta-prime product (5.4)--(5.5), and numerical instances of (4.1).
