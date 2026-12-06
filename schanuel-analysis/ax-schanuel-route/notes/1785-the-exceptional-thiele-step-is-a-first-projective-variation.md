# Note 1785. The exceptional Thiele step is a first projective variation

## 1. Exact reduction

The remaining even-to-odd interface in Note 1782 does not require the
whole next filtered matrix.  It requires one projective first variation.
Write the normalized leading first column at even stage `2h` as

\[
 f(\Theta,t)=F(t)+\Theta f_1(t)+O(\Theta^2),\qquad
 g(\Theta,t)=G(t)+\Theta g_1(t)+O(\Theta^2),          \tag{1.1}
\]

and put

\[
 R(\Theta,t)={f(\Theta,t)\over g(\Theta,t)}
 =R_0(t)+\Theta R_1(t)+O(\Theta^2),
 \qquad
 R_1={f_1G-Fg_1\over G^2}.                           \tag{1.2}
\]

At this parity Note 1782 proves that `F` is affine and `G` is constant,
so `R_0=F/G` is affine.  Apply the exact adjacent-remainder identity of
Note 1777 at the new nodes `q,q+1`:

\[
 \mathcal T_qR(t)=R(t)-R(q)-(t-q)\{R(q+1)-R(q)\}.    \tag{1.3}
\]

Since `mathcal T_q` kills every affine function, (1.2) gives the exact
first nonzero filtered term

\[
 \boxed{
 [\Theta]\,\mathcal T_qR(\Theta,t)
 =R_1(t)-R_1(q)-(t-q)\{R_1(q+1)-R_1(q)\}.}          \tag{1.4}
\]

The right side vanishes at `t=q,q+1`; whenever `R_1` has polynomial
numerator after the already recorded gauges, it is divisible by
`(t-q)(t-q-1)`.  Thus the exceptional lower-left coefficient is a
divided first variation, not an uncontrolled higher matrix coefficient.

## 2. Compatibility with the tropical filtration

For `s=2h`, the entrywise valuation matrix of Note 1774 is

\[
 E_{2h}=\begin{pmatrix}h^2&h^2-h\\h^2+h&h^2\end{pmatrix}.
\]

The primitive Darboux factor has tropical matrix

\[
 \begin{pmatrix}h&0\\2h&h\end{pmatrix}.
\]

In its lower-left product the two paths both have order `h^2+2h`.
Their coefficient is (1.3) applied to `R_0`, hence zero.  Formula (1.4)
is exactly the coefficient at order `h^2+2h+1=(h+1)^2`, the target
valuation.  For every `h>=1` the second physical column enters the pivot
only at relative order `h+1>=2`, so it cannot affect this first variation.

## 3. The remaining identity

Let `L_(h+1)` be the explicit affine residual in (3.5) of Note 1782.
After the known endpoint gauges and collision products are removed, the
whole all-depth noncancellation theorem is reduced to

\[
 {\mathcal T_{(2h+1)\alpha}R_1(t)
  \over (t-(2h+1)\alpha)(t-(2h+1)\alpha-1)}
 =c_h L_{h+1}(t),                                   \tag{3.1}
\]

with the explicit nonzero orientation gauge `c_h`.  The missing input is
therefore a formula for the single projective variation `R_1`, or an
equivalent recurrence for its divided remainder.  Proving (3.1) gives
the two-state update (4.1) of Note 1782 and hence `J_h>0` for all `h`.

This note proves the reduction (1.4), not (3.1).

## 4. Checker

`tools/check-exceptional-thiele-first-variation.py` verifies (1.2)--(1.4)
symbolically and checks that the affine zero-order term vanishes before
the first variation is extracted.
