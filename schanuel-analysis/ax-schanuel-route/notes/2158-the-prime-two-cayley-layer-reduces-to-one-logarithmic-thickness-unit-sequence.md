# Note 2158. The prime-two Cayley layer reduces to one logarithmic-thickness unit sequence

## 1. Cleared half-logarithm

Let \(M=2N-1=2^m-1\), let \(L_N\) be the odd lcm, and write
\[
A_N=2B_N,qquad
B_N=\sum_{\substack{1\le j\le M\\j\ {m odd}}}
a^jc^{M-j}{L_N\over j}.                                \tag{1.1}
\]
Assume \(\gcd(a,c)=1\).

## 2. Exact parity trichotomy

### Even denominator

If \(2\mid c\), every term except \(j=M\) contains \(c^2\), while the
last term is odd. Hence
\[
\boxed{v_2(B_N)=0.}                                    \tag{2.1}
\]

### Even numerator

If \(2\mid a\) and \(c\) is odd, the term \(j=1\) has valuation
\(v_2(a)\), while every later odd exponent has strictly larger valuation.
Thus
\[
\boxed{v_2(B_N)=v_2(a).}                               \tag{2.2}
\]

### Odd numerator and denominator

Put \(r=a/c\in\mathbf Z_2^\times\) and
\[
S_m(r)=\sum_{\substack{1\le j<2^m\\j\ {m odd}}}{r^j\over j}. \tag{2.3}
\]
Then
\[
\boxed{S_m(r)\equiv0\pmod{2^m}\qquad(m\ge2).}        \tag{2.4}
\]

For the induction, pair \(j\) with \(j+2^{m-1}\). For odd \(r\),
\(r^{2^{m-1}}\equiv1\pmod{2^m}\), and
\[
{1\over j+2^{m-1}}\equiv {1\over j}-{2^{m-1}\over j^2}pmod{2^m}.
\]
Therefore
\[
S_m(r)\equiv2S_{m-1}(r)-2^{m-1}
\sum_{j<2^{m-1},\ j\ {m odd}}{r^j\over j^2}pmod{2^m}. \tag{2.5}
\]
The first term vanishes by induction; the last sum is even because it has
\(2^{m-2}\) odd summands. The case \(m=2\) is immediate. Since
\(B_N=c^ML_NS_m(a/c)\),
\[
\boxed{v_2(B_N)\ge m.}                                \tag{2.6}
\]

## 3. Consequence for IDD

The first two cases have fixed valuation and a leading unit given by a pure
power times a common odd-lcm unit. They reduce to the power-orbit theorem of
Note 2156 after homogenization, just as at odd primes.

The odd/odd case contributes only
\[
m=\log_2(M+1)=O(\log M)                                \tag{3.1}
\]
extra valuation, not a new linear denominator slope. After dividing by
\(2^m\), however, its residual unit can vary with \(m\). The last missing
two-adic statement is:

**2-adic unit noncancellation (TUNC).** In a homogeneous initial-form
exponential polynomial, coefficients built from
\(2^{-m}S_m(r)\) cannot create valuation \(\kappa2^m\) infinitely often
unless the pure-power eigenvalues have a root-of-unity coincidence.

TUNC would complete the finite-place IDD. The parity theorem above reduces
the entire prime-two complication to this logarithmic-thickness sequence.

Run `python tools/check-note2158-two-adic-half-log.py`.

