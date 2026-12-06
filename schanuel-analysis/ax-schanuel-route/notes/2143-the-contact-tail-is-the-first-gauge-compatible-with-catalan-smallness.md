# Note 2143. The contact tail is the first gauge compatible with Catalan smallness

## 1. Exact contact residual

Put
\[
f(t)=\sqrt{1-t^2},\qquad w={t\over1+f},\qquad
R_r=(1-t)^ht^{C-1}w^{r-g}.
\]
With
\[
P_r={R_r+R_r^*\over2},\qquad
D_r={t(R_r^*-R_r)\over2f},
\]
the Catalan identity is
\[
\boxed{{tP_r\over f}-D_r={tR_r\over f}.}              \tag{1.1}
\]
For a right row \(d=r-g\ge0\), the right side has Taylor order
\[
\operatorname{ord}_{t=0}{tR_r\over f}=C+d.             \tag{1.2}
\]
Thus the cancellation is coefficientwise and exact, not an asymptotic
saddle statement.

## 2. Finite contact-tail gauge

Let \(L_r=C+d\), and for \(T\ge1\) define
\[
J_{r,T}(t)=\sum_{j=L_r}^{L_r+T-1}
[t^j]\left({tP_r(t)\over\sqrt{1-t^2}}-D_r(t)\right)t^j. \tag{2.1}
\]
This is a rational polynomial supported entirely beyond the contact wall.
For beta parameters \(b,q\ge0\), put
\[
H_{rk}^{(T)}(t)=t^{b+k}(1-t)^qJ_{r,T}(t).              \tag{2.2}
\]
Note 2141 then gives the exact admissible arctangent numerator
\[
\boxed{
\mathcal R_{rk}^{(T)}(u)=4A(P_{rk})+(1+u^2)H_{rk}^{(T)}(u).} \tag{2.3}
\]
No \(\log2\) term is introduced, and the coefficients of \(e\) and
\(\pi\) remain equal to \(A(P_{rk})\).

The rational gauge contribution is the explicit beta tail
\[
\int_0^1H_{rk}^{(T)}(t)\,dt
=\sum_{j=L_r}^{L_r+T-1}c_{rj}
B(j+b+k+1,q+1).                                      \tag{2.4}
\]
This is the first gauge in the enlarged period lattice whose analytic
channel begins only after the Catalan contact order.

## 3. Arithmetic charge

The coefficients of \((1-t^2)^{-1/2}\) are
\[
[t^{2m}](1-t^2)^{-1/2}=4^{-m}{2m\choose m}.           \tag{3.1}
\]
Hence a power of two clears every coefficient of \(J_{r,T}\); the exact
valuation is obtained coefficientwise, while the safe bound
\[
4^{L_r+T}J_{r,T}\in\mathbf Z[t]                       \tag{3.2}
\]
is immediate.  Equation (2.4) adds the ordinary beta denominators.  Both
must be included in the same columnwise lcm before primitive content is
removed.

This makes the construction compatible with the Catalan machine: its
special prime-2 smoothing is relevant to (3.1), and its beta/Pascal module
is relevant to (2.4).  The raw \(D\)-gauge of Note 2142 had neither high
contact nor this alignment.

## 4. Remaining gate

The next computation is now sharply bounded: optimize proportional
\(T,b,q\) for the complete determinant built from (2.3), first at scales
one and two, using exact rational arithmetic through primitive reduction.
If its charged energy remains positive, this contact-tail family is
discarded.  If it turns negative, the required theorem is an all-order
prime-2/beta content bound and infinite-subsequence nonvanishing.

No irrationality conclusion is claimed here.

Run `python tools/check-note2143-contact-tail-gauge.py`.

