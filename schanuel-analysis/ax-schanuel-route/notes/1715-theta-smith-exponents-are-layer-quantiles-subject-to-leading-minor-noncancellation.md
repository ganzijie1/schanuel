# Note 1715. \(\Theta\)-Smith exponents are layer quantiles, subject to leading-minor noncancellation

## 1. Setup and answer

For \(S=2\), \(q_0=q_1=T\), take any \(2T\) economic columns
\(c=(i,j)\).  Over the DVR \(K[[\Theta]]\), the square evaluation matrix
has blocks
\[
 M(\Theta)=
 \begin{pmatrix}
  (\beta_c^t)\\
  (b^{i_c}\beta_c^t\Theta^{j_c})
 \end{pmatrix}_{0\le t<T},\qquad \beta_c=i_c+\alpha j_c.       \tag{1.1}
\]
Write the selected \(Y\)-levels in increasing order
\[
 j_{(1)}\le\cdots\le j_{(2T)}.
\]

The tropical candidate for the Smith exponents is
\[
 \boxed{0,\ldots,0,\ j_{(1)},\ldots,j_{(T)}.}                 \tag{1.2}
\]
Thus the total torsion can be \(\Theta(T^{3/2})\), while the largest
individual exponent is only
\[
 a_{\max}=j_{(T)}.                                            \tag{1.3}
\]
For the lowest-frequency \(2T\) columns in an \(r\times r\) box, with
fixed positive \(\alpha\) and \(r^2\asymp T\),
\[
 j_{(T)}=O_\alpha(T/r+1)=O_\alpha(\sqrt T).                  \tag{1.4}
\]

Equation (1.2) is unconditional as a tropical lower bound on determinantal
divisors and becomes the exact Smith distribution under the explicit
leading-minor noncancellation condition below.  That condition is not yet
proved uniformly for the fixed algebraic \((\alpha,b)\).

## 2. Determinantal-divisor bounds

Let \(d_k\) be the minimum \(\Theta\)-valuation of a nonzero \(k\times k\)
minor, with \(d_0=0\).  Any \(k\le T\) columns have a nonzero minor in the
top Vandermonde block, so
\[
 d_k=0\qquad(0\le k\le T).                                   \tag{2.1}
\]

For \(k=T+\ell\), every row choice contains at least \(\ell\) lower-block
rows.  In every determinant term these rows contribute \(\ell\) distinct
column levels.  Hence
\[
 d_{T+\ell}\ge\sum_{\nu=1}^{\ell}j_{(\nu)}
 \qquad(1\le\ell\le T).                                      \tag{2.2}
\]

Assume for every \(\ell\) that some \((T+\ell)\)-minor has a nonzero
coefficient at precisely the right side of (2.2).  Then equality holds
throughout.  Since Smith exponents satisfy \(a_k=d_k-d_{k-1}\), equations
(2.1)--(2.2) give exactly (1.2).

This criterion isolates the issue: neither total \(\Theta\)-content nor
the long Newton staircase forces a large individual denominator.  Only
cancellation of all tropical-leading minors can raise it.

## 3. Why the lowest base has a small quantile

Let \(\beta_*\) be the \(2T\)-th smallest frequency.  A rectangle
\[
 0\le i<r,\qquad0\le j\le J
\]
contains \(r(J+1)\) columns.  Taking \(J\asymp T/r\), with constants
depending on \(\alpha\) and the aspect ratio \(r^2/T\), supplies enough
frequencies below a cutoff \(O_\alpha(r+T/r)\).  Conversely, among the
lowest \(2T\) frequencies, at least \(T\) have
\[
 j=O_\alpha(T/r+1).
\]
This proves (1.4).  It is a quantile statement, not a bound for the
largest \(j\) among all selected columns.

## 4. Noncancellation and special-parameter risk

Laplace expansion along the top block expresses every relevant leading
coefficient as a signed sum of products of two generalized Vandermonde
minors, with weights \(b^{\sum i_c}\).  Over formal independent
parameters these coefficients are generically nonzero, and exact small
examples realize (1.2).  For fixed algebraic \(b,\alpha\), however,
different minimal assignments can have the same \(\Theta\)-weight and
their coefficients may cancel.

Distinctness of the \(\beta_c\) proves the pure top minors are nonzero,
but does not by itself prove all mixed leading coefficients nonzero.
Total positivity at the selected specialization
\(\Theta=b^\alpha>0\) proves the full determinant is nonzero there; it
does not prevent cancellation of its lowest \(\Theta\)-coefficient.

Therefore the current rigorous alternatives are:

1. prove a sign-regular or unique-\(b\)-weight term theorem for the
   lowest-frequency set, which would make (1.2) unconditional;
2. allow a finite exceptional algebraic locus in \((b,\alpha)\);
3. use a weaker bound from explicit Smith saturation.

Claiming (1.2) uniformly without one of these steps would be unjustified.

## 5. Consequence if noncancellation is closed

Under the criterion, Laurent normalization of a saturated kernel basis
needs at most \(\Theta^{-j_{(T)}}\) per invariant direction, hence only
\[
 O_\alpha(\sqrt T)
\]
degree width in the balanced economic regime.  This is far below
\(O(T\log T)\), despite the sum of all exponents being
\(\Theta(T^{3/2})\).  Thus Note 1714's total-content obstruction does not
by itself block individually short saturated kernel vectors.

The checker computes all determinantal-divisor valuations exactly in
small examples, verifies (1.2), and separately checks the tropical
formula and lowest-frequency layer quantile.

## 6. Direct CRT powers and displacement rank

Use the local coordinate \(h=e^s-1\).  After removing the node value
\(\Theta^n\), the \(Y\)-coordinate is
\[
 (1+h)^\alpha.
\]
Its \(j\)-th power modulo \(h^T\) is obtained directly:
\[
 (1+h)^{\alpha j}\bmod h^T
 =\sum_{k<T}\binom{\alpha j}{k}h^k.                           \tag{6.1}
\]
Thus one must not estimate its height by iterating a multiplication
matrix \(j\) times.  Standard height bounds for generalized binomial
coefficients give
\[
 h\!\left(\binom{\alpha j}{k}\right)
 =O_\alpha(k\log(j+k+2)),                                    \tag{6.2}
\]
which is \(O_\alpha(T\log T)\) throughout the economic box.

There is also an exact rank-one displacement description.  Let
\[
 C_{k,j}=\binom{\alpha j}{k},\qquad
 (M_\alpha)_{k,\ell}=
 \begin{cases}\binom{\alpha}{k-\ell},&\ell\le k,\\0,&\ell>k.
 \end{cases}
\]
Vandermonde convolution gives
\[
 C_{\bullet,j+1}=M_\alpha C_{\bullet,j}.                      \tag{6.3}
\]
Hence \(CZ-M_\alpha C\) has only the boundary column: its displacement
rank is at most one.  This supplies the desired low-displacement
generation of all orthogonal powers.

Combining (6.1)--(6.3) with the conditional Smith formula separates the
two costs cleanly: direct CRT power generation costs
\(O_\alpha(T\log T)\) coefficient height, while Laurent saturation adds
only the largest Smith exponent \(j_{(T)}=O_\alpha(\sqrt T)\).  The
remaining unproved step is still the uniform leading-minor
noncancellation, not accumulation of the \(j\)-th power.
