# Note 1705. Two-node colon support from a rational shift obstruction

## 1. Result

Take \(S=2\), balanced old rows \(0\leq t<T\) at \(n=0,1\), and the
rectangular packet \(0\leq i,j<r\):

\[
 A_{(n,t),(i,j)}=(i+j\alpha)^t b^{in}\Theta^{jn},
 \qquad \alpha\notin\mathbf Q,\quad b\ne0,1.                  \tag{1.1}
\]

Let \(N=2T\), let \(B_0\) be any \(N\)-column base with determinant
\(D_0(\Theta)\), and append either first edge \((0,T)\) or \((1,T)\).
For every outside column \(e\), let \(G_e\) be the bordered determinant.
Assume

\[
 T>r,\qquad r(r-1)>2T-1.                                     \tag{1.2}
\]

Then

\[
 D_0(\tau)\ne0\quad\Longrightarrow\quad
 \text{not all }G_e(\tau)\text{ vanish}.                      \tag{1.3}
\]

Consequently, over any characteristic-zero coefficient field containing
\(\alpha,b\),

\[
 \operatorname{rad}\gcd_{e\notin B_0}G_e
 \mid \operatorname{rad}D_0.                                 \tag{1.4}
\]

The base need not be changed; in particular (1.4) applies to the lowest
frequency chart.  This proves support, not multiplicity.

## 2. From borders to a grid identity

If \(D_0(\tau)\ne0\), the appended row has a unique interpolant in the
old row span on \(B_0\).  If all outside borders vanish, the same
interpolant agrees on the entire packet.  A nontrivial dependence of the
augmented rows therefore has the form

\[
 P(i+\alpha j)+b^i\tau^jQ(i+\alpha j)=0
 \quad(0\leq i,j<r),                                         \tag{2.1}
\]

where for edge \((0,T)\),
\(\deg P\leq T,\deg Q<T\), with the coefficient of \(z^T\) in \(P\)
nonzero; for edge \((1,T)\) the roles are reversed.  Hence

\[
 \deg P+\deg Q\leq2T-1.                                      \tag{2.2}
\]

## 3. The shift obstruction

First \(\tau\ne0\).  Indeed at \(\tau=0\), all \(T\) old rows at node
one are supported on the \(r\) columns with \(j=0\).  Since \(T>r\),
they are dependent, forcing \(D_0(0)=0\).

Put \(z=i+\alpha j\).  Eliminating \(b^i\tau^j\) between (2.1) at
\((i,j)\) and \((i+1,j)\) gives

\[
 K(z):=P(z+1)Q(z)-bP(z)Q(z+1)=0.                             \tag{3.1}
\]

There are \(r(r-1)\) such values of \(z\), and they are distinct because
\(\alpha\) is irrational.  By (1.2) and (2.2), \(K\equiv0\).

Neither \(P\) nor \(Q\) can vanish identically.  If one did, (2.1),
\(\tau\ne0\), and the \(r^2>T\) distinct grid frequencies would force
the polynomial carrying the nonzero edge coefficient to vanish.
Thus \(R=P/Q\) is a nonzero rational function and (3.1) says

\[
 R(z+1)=bR(z).                                                \tag{3.2}
\]

But \(R(z+1)/R(z)\to1\) at infinity, contradicting \(b\ne1\).
This proves (1.3).

For (1.4), if an irreducible \(p\) divided every \(G_e\) but not \(D_0\),
then at a root \(\tau\) of \(p\) one would have \(D_0(\tau)\ne0\) and
all borders zero, contradicting (1.3).

## 4. Scope and the zero-specialisation warning

The root count (1.2) is only a mild oversampling condition, but it is
real: the proof does not cover the minimally sized rectangle when
\(r(r-1)\leq2T-1\).  The restriction \(T>r\) cleanly removes
\(\tau=0\) for the balanced shape.

For an arbitrary unbalanced shape, support at \(\tau=0\) can fail.  If
the node-one multiplicity equals \(r\), its old rows already span every
sequence on the \(j=0\) slice, so its next jet may lie in their span
while an old base remains nonsingular.  Any general Ferrers theorem must
either saturate by \(\Theta\), impose the actual multiplicity regime, or
treat this boundary component separately.

The checker verifies the shift polynomial and exact small symbolic
border gcds for \(T=2,r=3\).
