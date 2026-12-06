# Note 2141. The period-projection lattice gives an exact gauge-completed \(e+\pi\) kernel

## 1. The old mixed kernel is only one gauge

For \(P\in\mathbf Z[x]\), put
\[
Q_P(x)=\sum_{j=0}^{\deg P}(-1)^jP^{(j)}(x),\qquad
A(P)=Q_P(1),\quad B(P)=Q_P(0).
\]
Since \(Q_P'+Q_P=P\),
\[
\int_0^1P(x)e^x\,dx=A(P)e-B(P).                       \tag{1.1}
\]
Note 1888 used the constant arctangent numerator \(4A(P)\).  We now
classify every polynomial numerator having the same exact period
coordinates.

## 2. Exact arctangent-period projection

For every \(R\in\mathbf Z[u]\), Euclidean division gives unique
\(H\in\mathbf Z[u]\) and \(a,b\in\mathbf Z\) such that
\[
\boxed{R(u)=(1+u^2)H(u)+au+b.}                       \tag{2.1}
\]
If \(R(u)=\sum_{k\ge0}r_ku^k\), then
\[
a=\sum_{j\ge0}(-1)^jr_{2j+1},\qquad
b=\sum_{j\ge0}(-1)^jr_{2j}.                          \tag{2.2}
\]
Consequently
\[
\boxed{\int_0^1{R(u)\over1+u^2}\,du
=\int_0^1H(u)\,du+{a\over2}\log2+{b\over4}\pi.}    \tag{2.3}
\]
Thus
\[
a(R)=0,qquad b(R)=4A(P)                               \tag{2.4}
\]
are necessary and sufficient for the arctangent integral to have
\(\pi\)-coefficient \(A(P)\) and no nuisance \(\log2\)-coefficient.

## 3. Gauge-completed mixed identity

Combining (1.1) and (2.3) proves:

**Theorem 3.1.** If \(P,R\in\mathbf Z[t]\) satisfy (2.4), and
\(H=(R-4A(P))/(1+u^2)\), then
\[
\boxed{
\begin{aligned}
\mathcal L(P,R)
&:=\int_0^1P(x)e^x\,dx+\int_0^1{R(u)\over1+u^2}\,du\\
&=A(P)(e+\pi)-B(P)+\int_0^1H(u)\,du .
\end{aligned}}                                        \tag{3.1}
\]
Equivalently, every admissible numerator has the unique form
\[
\boxed{R(u)=4A(P)+(1+u^2)H(u),\qquad H\in\mathbf Z[u].} \tag{3.2}
\]
The old kernel is \(H=0\).  The polynomial \(H\) is a zero-period
deformation: it changes only the rational part while the coefficients of
\(e\) and \(\pi\) remain exactly equal.

## 4. Exact finite-place charge

If \(H(u)=\sum_{j=0}^d h_ju^j\), then
\[
\int_0^1H(u)\,du=\sum_{j=0}^d{h_j\over j+1},\qquad
\ell_{d+1}\int_0^1H(u)\,du\in\mathbf Z,              \tag{4.1}
\]
where \(\ell_m=\operatorname{lcm}(1,\ldots,m)\).

For an \(n\times n\) packet \((P_{rk},H_{rk})\), define
\[
\delta_k=\operatorname{lcm}_{0\le r<n}
\operatorname{den}\!\left(\int_0^1H_{rk}(u)\,du\right). \tag{4.2}
\]
Then
\[
Z_{rk}(S)=\delta_k\left(A(P_{rk})S-B(P_{rk})
+\int_0^1H_{rk}\right)\in\mathbf Z[S].               \tag{4.3}
\]
If hypothetically \(S=e+\pi=c/q\) in lowest terms, then
\[
q^n\det Z(c/q)\in\mathbf Z.                           \tag{4.4}
\]
After removing polynomial content, \(n\) can be replaced by the actual
degree as in Note 1999.  This is the mandatory cost of the gauge; it may
not be treated as a free rational correction.

## 5. Catalan determinant realization

Choose integer feature packets
\[
P_{rk}(x)=\sum_m p_{rm}\psi_{mk}(x),\qquad
H_{rk}(u)=\sum_m\epsilon_{rm}h_{rm}\chi_{mk}(u),      \tag{5.1}
\]
and put
\[
R_{rk}(u)=4A(P_{rk})+(1+u^2)H_{rk}(u).                 \tag{5.2}
\]
Every entry is exactly
\[
\mathcal L_{rk}=A(P_{rk})(e+\pi)-B(P_{rk})
+\int_0^1H_{rk}(u)\,du,                               \tag{5.3}
\]
while \(\epsilon_{rm}\) may carry a nonseparable Catalan phase.
Cauchy--Binet may therefore pair the exponential endpoint minor with the
gauge minor before absolute values are taken.

This is broader than the positive Laguerre packet, whose gauge is zero.
It is also not exhausted by the audited one- and two-jump packets, which
tie both channels to the same \(\Lambda_S\) moment family.  No result in
Notes 1888--2140 proves that all bounded-height gauge packets (5.1) have
nonnegative primitive energy.

There is a strict warning: arbitrary unbounded \(H_{rk}\) is merely
ordinary rational approximation.  A valid proportional family must prove
simultaneously:

1. negative real-place free energy for the full signed determinant;
2. a bound for \(\prod_k\delta_k\), coefficient height, and content;
3. nonvanishing on an infinite subsequence.

## 6. Next concrete packet

The smallest unexcluded experiment is the **gauge-completed two-phase
packet**:

- retain the reflected Catalan \(P/D\) core, its Ferrers signs, and the
  proved \(2^{g^2}\) content mechanism;
- put one common core phase in \(H_{rk}\), but a row-dependent
  positive-density moving phase only on the one-sided tail;
- use beta/Cauchy columns \(\chi_{mk}(u)=u^{m+b+k}(1-u)^q\), so (4.2) is
  explicit;
- optimize the full signed paired-minor free energy only after subtracting
  exact column denominators and complete content.

This is a concrete route not ruled out by the bounded low-complexity
scans.  It does not yet prove \(e+\pi\notin\mathbf Q\); the missing theorem
is negative all-order primitive free energy plus infinite-subsequence
nonvanishing.

Run `python tools/check-note2141-period-projection-lattice.py`.

