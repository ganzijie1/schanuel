# Note 2054. The derangement moments recover the block index modulo \(p^2\)

## 1. Why the second prime layer matters

For the exact \(e+\pi\) mixed moments, write

\[
 D_n={!n},\qquad
 \mu_n(S)=(-1)^n(D_nS-n!).
 \tag{1.1}
\]

Note 2050 observed that, for an odd prime \(p\), \(1\le m<p\), and
\(0\le r<p\),

\[
 D_{mp+r}\equiv(-1)^mD_r\pmod p,\qquad
 \mu_{mp+r}(S)\equiv(-1)^rD_rS\pmod p.                \tag{1.2}
\]

The first residue layer forgets the block index \(m\), so it cannot by
itself imitate the prime-scale nonvanishing block of the Catalan proof.
This note computes the next layer exactly and shows that \(m\) reappears
linearly modulo \(p^2\).

## 2. The correction sequence

The derangements satisfy

\[
 D_0=1,\qquad D_n=nD_{n-1}+(-1)^n.                    \tag{2.1}
\]

For a fixed odd prime \(p\), define \(C_{p,r}\in\mathbf F_p\) by

\[
 C_{p,0}=-D_{p-1},\qquad
 C_{p,r}=D_{r-1}+rC_{p,r-1}\quad(1\le r<p).           \tag{2.2}
\]

Equivalently, if \(H_r=\sum_{j=1}^rj^{-1}\) in \(\mathbf F_p\), then

\[
 C_{p,r}
 =H_rD_r-r!D_{p-1}
  -r!\sum_{t=1}^r{(-1)^tH_t\over t!}.                 \tag{2.3}
\]

The recurrence (2.2) is the more useful form: it uses only integral
derangement data and one residue \(D_{p-1}\).

## 3. Exact block expansion

The all-order block formula is

\[
 \boxed{
 D_{mp+r}\equiv(-1)^m\bigl(D_r+mp\,C_{p,r}\bigr)
 \pmod {p^2}}
 \tag{3.1}
\]

for \(1\le m<p\) and \(0\le r<p\).

To prove it, start at \(r=0\).  Equation (2.1) gives

\[
 D_{mp}=mpD_{mp-1}+(-1)^m.
\]

Using the mod-\(p\) formula (1.2) at
\(mp-1=(m-1)p+(p-1)\) yields

\[
 D_{mp}\equiv(-1)^m
 \bigl(1-mpD_{p-1}\bigr)\pmod {p^2},
\]

which is (3.1) with (2.2) at \(r=0\).  If (3.1) holds at \(r-1\), then
(2.1) gives

\[
\begin{aligned}
 D_{mp+r}
 &\equiv (mp+r)(-1)^m
       \bigl(D_{r-1}+mpC_{p,r-1}\bigr)+(-1)^{m+r}\\
 &\equiv(-1)^m\bigl(D_r+
       mp(D_{r-1}+rC_{p,r-1})\bigr)\pmod {p^2},
\end{aligned}
\]

and (2.2) closes the induction.

## 4. The mixed moment has two block profiles

For \(1\le m<p\), Legendre's formula gives

\[
 (mp+r)!\equiv
 \begin{cases}
 -p\,r! \pmod {p^2},&m=1,\\
 0 \pmod {p^2},&m\ge2.
 \end{cases}                                          \tag{4.1}
\]

Combining (1.1), (3.1), and (4.1) gives

\[
 \boxed{
 \mu_{mp+r}(S)\equiv
 (-1)^r\left((D_r+mpC_{p,r})S
             -p\,r!\,\mathbf1_{\{m=1\}}\right)
 \pmod {p^2}.}                                        \tag{4.2}
\]

After subtracting the collapsed mod-\(p\) row and dividing by \(p\), the
first digit is therefore

\[
 \boxed{
 {\,\mu_{mp+r}(S)-(-1)^rD_rS\,\over p}
 \equiv(-1)^r
 \left(mC_{p,r}S-r!\mathbf1_{\{m=1\}}\right)\pmod p.} \tag{4.3}
\]

Thus the second layer has two explicit block profiles:

1. the linear profile \(m\);
2. the exceptional first-block profile \(\mathbf1_{\{m=1\}}\).

This is the first exact analogue, for the \(e+\pi\) derangement kernel, of
the layered prime information used in the Catalan determinant proof.

## 5. A universal nonzero \(2\) by \(2\) block

Let the normalized first digit be

\[
 G_{m,r}(S)=(-1)^r
 \left(mC_{p,r}S-r!\mathbf1_{\{m=1\}}\right)\in\mathbf F_p[S].
 \tag{5.1}
\]

The first two correction residues satisfy

\[
 C_{p,0}=-D_{p-1},\qquad C_{p,1}=1+C_{p,0}.            \tag{5.2}
\]

Hence the block with row indices \(m=1,2\) and column indices \(r=0,1\)
has the parameter-free determinant

\[
\begin{aligned}
 \det\begin{pmatrix}
  C_{p,0}S-1&1-C_{p,1}S\\
  2C_{p,0}S&-2C_{p,1}S
 \end{pmatrix}
 &=2S(C_{p,1}-C_{p,0})\\
 &=\boxed{2S}\qquad\text{in }\mathbf F_p[S].           \tag{5.3}
\end{aligned}
\]

Therefore, under a hypothetical rationality relation \(S=a/b\), this fixed
block is nonzero for every odd prime \(p\nmid ab\).  Unlike the collapsed
mod-\(p\) row, the first \(p\)-adic correction supplies a genuine uniform
pivot.

## 6. What this does and does not prove

Formula (4.3) repairs the rank collapse visible modulo \(p\), but it does
not by itself prove the full determinant nonzero.  Formula (5.3) proves its
first fixed finite-field block.  A successful prime-scale
packet must arrange its row and column filters so that the \(D_r\),
\(C_{p,r}\), and \(r!\) residue vectors produce a fixed nonzero block
determinant after the required eliminations.

The next exact target is consequently to extend (5.3):

\[
 \text{embed the universal \(2\) by \(2\) pivot into a full filtered
 prime-scale block, using higher \(p\)-adic digits when more block rank is
 required.}                                           \tag{6.1}
\]

This addresses only Catalan module three, prime-scale nonvanishing.  Real
negative energy and the full paired-Ferrers divisor remain separate gates.

## 7. Reproducibility

The checker verifies (2.2)--(4.3) and the universal determinant (5.3) for
every odd prime \(p\le43\), every \(1\le m<p\), and every \(0\le r<p\),
using exact integer arithmetic.

Run

    python tools/check-note2054-derangement-p2-blocks.py
