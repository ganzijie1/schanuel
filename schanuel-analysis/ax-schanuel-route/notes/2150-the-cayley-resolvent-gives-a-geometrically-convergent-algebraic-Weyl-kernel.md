# Note 2150. The Cayley resolvent gives a geometrically convergent algebraic Weyl kernel

## 1. Exact Cayley representation

Let \(E\) be the shift operator and assume its relevant eigenvalue
\(b>0\).  Define
\[
X=(E-I)(E+I)^{-1}.                                    \tag{1.1}
\]
On the exponential eigenline its eigenvalue is
\[
x={b-1\over b+1},\qquad |x|<1.                       \tag{1.2}
\]
The exact functional-calculus identity is
\[
\boxed{
\log E=2\operatorname{artanh}X
=2\int_0^1X(I-u^2X^2)^{-1}\,du
=2\sum_{k\ge0}{X^{2k+1}\over2k+1}.}                 \tag{1.3}
\]
Every finite truncation is an algebraic rational function of the shift.
Unlike a direct expansion of \(\log E\) around \(E=I\), the scalar series
converges geometrically for every positive algebraic \(b\).

## 2. Exact scalar tail

For \(x\in(-1,1)\), put
\[
R_N(x)=2\sum_{k=0}^{N-1}{x^{2k+1}\over2k+1}.         \tag{2.1}
\]
Then
\[
\boxed{
\log b-R_N(x)
=2x^{2N+1}\int_0^1{u^{2N}\over1-x^2u^2}\,du,}       \tag{2.2}
\]
and therefore
\[
|\log b-R_N(x)|
\le {2|x|^{2N+1}\over(2N+1)(1-x^2)}.                 \tag{2.3}
\]
The denominator of the truncated series divides
\(\operatorname{lcm}(1,3,\ldots,2N-1)\), apart from the fixed algebraic
denominator of \(X\).

## 3. Finite polynomial-exponential blocks

On \(V_r(b)=\{q(h)b^h:\deg q\le r\}\), the Cayley operator has one
eigenvalue \(x\) and a nilpotent part of order at most \(r+1\).  For every
fixed \(r\), analytic functional calculus gives
\[
\left\|\log E-2\sum_{k<N}{X^{2k+1}\over2k+1}\right\|
\le C_{b,r}N^r|x|^{2N},                               \tag{3.1}
\]
for a fixed constant \(C_{b,r}\).  The factor \(N^r\) is the usual
Jordan derivative loss; the decay remains geometric.

Thus a Ferrers block of fixed thickness can be represented by algebraic
shift-resolvent columns plus an explicitly controlled analytic tail.  This
is the quantitative form of WPR that the raw integral in Note 2149 did not
yet provide.

## 4. Multivariate Weyl operator

For positive algebraic bases \(\beta_i^s\), form commuting Cayley operators
\[
X_i=(E_i-I)(E_i+I)^{-1}.                               \tag{4.1}
\]
Replacing each \(\partial_{h_i}\) in Note 2139 by the exact series
\(2\operatorname{artanh}X_i\) realizes
\[
\mathscr P_s=\sum_\alpha f_\alpha s^{d-|\alpha|}
\partial_h^\alpha                                    \tag{4.2}
\]
as a convergent multiple algebraic-kernel series.  Truncating every
coordinate at \(N\) gives:

1. algebraic entries in the original number field;
2. odd-lcm denominator cost \(O(N)\) per logarithmic operator;
3. analytic error \(O_{b,r,d}(N^{rd}|x_{\max}|^{2N})\).

The true relation \(P(L)=0\) cancels the infinite-limit operator exactly.
Hence the truncated algebraic operator is itself exponentially small on
the selected pure-exponential/Ferrers sector.

## 5. Remaining arithmetic comparison

This does not by itself prove a product-formula contradiction.  Clearing
the odd lcm and the denominators of \((E_i+I)^{-1}\) creates an exponential
height cost.  The required RDC inequality is now concrete:
\[
2\log|x_{\max}|^{-1}
\quad\text{must exceed the normalized odd-lcm, resolvent-height,
Pluecker, and label costs}.                              \tag{5.1}
\]
For \((2,3)\), the scalar Cayley radii are \(1/3\) and \(1/2\).  The
single-entry truncation rates are therefore explicit, but the determinant
and number-field norm multiply the costs.  Catalan-style collective
denominator/content estimates are still needed before (5.1) can be judged.

Run `python tools/check-note2150-cayley-weyl-kernel.py`.

