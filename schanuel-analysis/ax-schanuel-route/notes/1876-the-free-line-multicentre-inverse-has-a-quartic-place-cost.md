# Note 1876. The free-line multicentre inverse has a quartic place cost

## 1. Exact multicentre comparison matrix

Retain Note 1872's no-ACE prototype

\[
 B:Y_1+Y_2=1,\qquad b=(t,1-t),\qquad B_r=[r]B.               \tag{1.1}
\]

For total-degree cutoff \(D\), the normal-form basis of
\(Q_{r,D}\) is indexed by

\[
 S_{r,D}=\{(i,j):0\le i<r,\ i+j\le D\},qquad
 M=|S_{r,D}|.                                                \tag{1.2}
\]

Write a remainder as

\[
 R(U,V)=\sum_{a=(i,j)\in S_{r,D}}\eta_aU^iV^j.              \tag{1.3}
\]

At the standard-exponential dilation centres \(b^{rq}\), put

\[
 y_q=R(t^{rq},(1-t)^{rq}),\qquad
 w_{i,j}=t^{ri}(1-t)^{rj}.                                  \tag{1.4}
\]

Then

\[
 y_q=\sum_{a\in S_{r,D}}\eta_aw_a^q.                        \tag{1.5}
\]

Taking \(q=0,\ldots,M-1\) gives the square Vandermonde matrix

\[
 \mathcal V=(w_a^q)_{0\le q<M,\ a\in S_{r,D}},\qquad
 \det\mathcal V=\prod_{a<b}(w_b-w_a).                       \tag{1.6}
\]

The nodes are distinct in \(\mathbf Q(t)\), because distinct monomials
\(t^{ri}(1-t)^{rj}\) have different divisors at \(0,1,\infty\).  Thus
(1.6) is nonzero and gives an explicit positive result: exactly \(M\)
zeroth-order multicentre values reconstruct all \(M\) quotient coordinates.
Fewer scalar rows cannot do so.

## 2. The inverse is explicit

For \(a\in S_{r,D}\), set

\[
 d_a=\prod_{b\ne a}(w_a-w_b).                               \tag{2.1}
\]

The inverse formula is

\[
 \eta_a={1\over d_a}\sum_{q=0}^{M-1}
 (-1)^{M-1-q}e_{M-1-q}(\{w_b:b\ne a\})y_q.                  \tag{2.2}
\]

In particular the coefficient of \(y_{M-1}\) is exactly \(1/d_a\); no
common-factor cancellation can remove a zero of \(d_a\) from the whole
inverse row.

Since \(\deg w_a\le rD\) and
\(\log\|w_a\|_1\le rD\log2\), one obtains the uniform bounds

\[
 \begin{aligned}
 \deg d_a&\le(M-1)rD,\\
 \log\|d_a\|_1&\le(M-1)(rD+1)\log2,\\
 \deg e_k(\{w_b:b\ne a\})&\le krD,\\
 \log\|e_k\|_1&\le\log\binom{M-1}{k}+krD\log2.
 \end{aligned}                                               \tag{2.3}
\]

Thus one inverse row has rational-function degree and coefficient-height
\(O(MrD)\).  The determinant has the coarser global bounds
\(O(M^2rD)\).

## 3. Exact collision-place valuations

The upper bounds hide a forced loss.  Put

\[
 n_i=D-i+1\quad(0\le i\le L),\qquad L=\min(r-1,D).           \tag{3.1}
\]

For two nodes with first indices \(i,k\),

\[
 \operatorname {ord}_{t=0}(w_{i,j}-w_{k,l})=
 \begin{cases}
 r\min(i,k),&i\ne k,\\
 ri+1,&i=k, j\ne l.
 \end{cases}                                                 \tag{3.2}
\]

Therefore the exact zero-place valuation is

\[
 \nu_0(\det\mathcal V)=
 \sum_{i=0}^{L}\left\{
 \binom{n_i}{2}(ri+1)+ri\,n_i\sum_{k=i+1}^{L}n_k
 \right\}.                                                  \tag{3.3}
\]

At \(t=1\), put

\[
 m_j=\min(r,D-j+1)\quad(0\le j\le D).                       \tag{3.4}
\]

The symmetric formula is

\[
 \nu_1(\det\mathcal V)=
 \sum_{j=0}^{D}\left\{
 \binom{m_j}{2}(rj+1)+rj\,m_j\sum_{l=j+1}^{D}m_l
 \right\}.                                                  \tag{3.5}
\]

These are actual finite places of the function field \(\mathbf Q(t)\), not
archimedean estimates.

In the balanced window \(D=r\),

\[
 M={r(r+3)\over2},                                           \tag{3.6}
\]

and the sums simplify to

\[
 \nu_0(\det\mathcal V)=
 {r(3r^5+15r^4-5r^3-55r^2+122r+40)\over120},                \tag{3.7}
\]

\[
 \nu_1(\det\mathcal V)=
 {r(r-1)(3r^4+18r^3+33r^2+38r+80)\over120}.                 \tag{3.8}
\]

Both are \(r^6/40+O(r^5)\).  Since

\[
 \sum_a\operatorname {ord}_0d_a=2\nu_0(\det\mathcal V),    \tag{3.9}
\]

at least one inverse row has

\[
 \operatorname {ord}_0d_a\ge
 {2\nu_0(\det\mathcal V)\over M}
 ={r^4\over10}+O(r^3).                                      \tag{3.10}
\]

The same conclusion holds at \(t=1\).  Because \(1/d_a\) occurs explicitly
in (2.2), a uniform inverse over the parameter curve has unavoidable
place-complexity \(\Omega(r^4)\) per worst coordinate and
\(\Theta(r^6)\) on its determinant line.  This matches the upper scale
\(O(MrD)=O(r^4)\) for a row, so the quartic loss is sharp.

## 4. Genuine Hermite jets do not improve the algebraic packet

Let

\[
 \Phi(z)=R(t^{rz},(1-t)^{rz})=\sum_a\eta_aw_a^z.             \tag{4.1}
\]

A genuine derivative at an integer centre has entries

\[
 \Phi^{(k)}(q)=\sum_a\eta_aw_a^q(\log w_a)^k.                \tag{4.2}
\]

The logarithms leave \(\overline{\mathbf Q}(t)\), so these confluent rows do
not possess the algebraic conjugates and finite places required by Note 1866.
The algebraic substitute is the finite difference

\[
 \Delta^k\Phi(q)=\sum_a\eta_aw_a^q(w_a-1)^k.                \tag{4.3}
\]

Passing between values and finite differences is unitriangular over
\(\mathbf Z\).  Any square packet using the same \(M\) consecutive samples
therefore has the same determinant (1.6), the same collision divisors, and
the same quartic inverse cost.  Redistributing rows among centres and
algebraic finite-difference multiplicities does not remove (3.10).

## 5. Places and the exact feasibility threshold

If one specializes \(t=\tau\in\overline{\mathbf Q}\) away from the collision
divisor, (2.2) is an ordinary number-field identity.  Every archimedean
conjugate of \(d_a(\tau)\), every prime dividing it, and the denominators of
\(\tau\) enter the product formula.  A coefficientwise exactification theorem
must beat, for every row, the full height of the inverse coefficients in
(2.2), in addition to the heights of the data \(y_q\).  Uniformly in the
balanced family, the required surplus has the sharp scale

\[
                    S_{\rm selected}-A_{\rm data}=\Omega(r^4).\tag{5.1}
\]

Equation (5.1) is a feasibility threshold for any algebraic specialization
scheme, not a claim that every special \(\tau\) realizes the generic lower
bound.  The divisor calculation proves that no uniform rational inverse on
the parameter curve can have smaller complexity.

At the actual no-ACE anchor, \(t\) is transcendental.  Then (2.2) remains an
identity in \(\overline{\mathbf Q}(t)\), and (3.3)--(3.5) are function-field
places; they are not Galois conjugates or number-field places of the selected
complex value.  Thus multicentre interpolation succeeds algebraically but
still does not activate Note 1866's number-field product formula.  It makes
the missing bridge quantitative: one must both algebraize the selected
packet and supply a surplus exceeding the quartic inverse cost.

## 6. Verdict

For the free-line no-ACE prototype:

1. \(M_{r,D}\) consecutive dilation centres are sufficient and necessary to
   reconstruct every normal-form remainder coefficient;
2. the inverse is the explicit formula (2.2), with complete conjugate/place
   bookkeeping after algebraic specialization;
3. in the balanced window \(D=r\), the unavoidable worst-row place cost is
   \(\Theta(r^4)\), while the determinant-line cost is \(\Theta(r^6)\);
4. genuine analytic Hermite derivatives destroy algebraicity, and algebraic
   finite differences preserve the same Vandermonde loss.

This is a strict dimension/height deficit for the current multicentre idea,
not merely the observation that one point is insufficient.  A positive route
would need a structured packet with fewer collision divisors than the full
normal-form Vandermonde, or an independent arithmetic gain larger than
\(r^4\) per worst coordinate.

Run

```text
python tools/check-note1876-free-line-multicentre-inverse.py
```

The checker verifies exact reconstruction, the inverse formula, the two
collision-valuation sums, the balanced closed forms, and the quartic/sixth-
degree scales.  It does not construct the missing algebraic specialization or
prove ACE or Schanuel's conjecture.
.
