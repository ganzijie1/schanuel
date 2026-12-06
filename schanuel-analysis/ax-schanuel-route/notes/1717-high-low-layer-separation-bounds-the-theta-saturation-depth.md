# Note 1717. High--low layer separation bounds the local \(\Theta\)-saturation depth

## 1. Setup

Keep the balanced two-node full box of Note 1716.  Thus the columns are
\(c=(i,j)\), \(0\le i,j<r\), with frequency
\(\beta_c=i+\alpha j\), and there are \(T\) jets at each node.  Put

\[
 q=\left\lfloor {T-1\over r}\right\rfloor,
 \qquad h_0=r-\left\lceil {T\over r}\right\rceil .          \tag{1.1}
\]

For \(1\le\ell\le T\), let \(L=L_\ell\) be \(\ell\) globally
lowest-layer columns.  Then \(j_c\le q\) on \(L\).  Choose \(H\) to be
any \(T\) columns among the highest \(\lceil T/r\rceil\) layers.  Hence
\(j_c\ge h_0\) on \(H\).  Assume

\[
 d:=h_0-q>0.                                                 \tag{1.2}
\]

The point of taking the *highest* available columns, rather than merely
columns above layer \(q\), is that \(d\) has square-root size in the
positive-slack regime.

## 2. Exact Schur-complement factorization

Let \(V_Z^{(m)}=(\beta_c^t)_{0\le t<m,c\in Z}\), and let

\[
 D_Z=\operatorname {diag}(b^{i_c}\Theta^{j_c}:c\in Z).
\]

Use all \(T\) upper rows and the first \(\ell\) lower rows on the columns
\(H\cup L\), ordered with \(H\) first.  Its matrix is

\[
 M_\ell=
 \begin{pmatrix}
 V_H^{(T)}&V_L^{(T)}\\
 V_H^{(\ell)}D_H&V_L^{(\ell)}D_L
 \end{pmatrix}.                                             \tag{2.1}
\]

The frequencies are distinct, so both \(V_H^{(T)}\) and
\(V_L^{(\ell)}\) are invertible.  Eliminating the upper-left block gives

\[
 S=A-B=A(I-E),                                               \tag{2.2}
\]

where

\[
 A=V_L^{(\ell)}D_L,
\quad
 B=V_H^{(\ell)}D_H(V_H^{(T)})^{-1}V_L^{(T)},
\quad
 E=A^{-1}B.                                                  \tag{2.3}
\]

Every entry in row \(c\in L\) of \(E\) is a sum of monomials
\(\Theta^{j_h-j_c}\), \(h\in H\).  Consequently

\[
 \boxed{\nu_\Theta(E)\ge d.}                                \tag{2.4}
\]

This is stronger than the mere fact that \(I-E\) is a unit over the
\(\Theta\)-local DVR.

## 3. Only boundedly many Neumann layers affect the principal part

Let

\[
 K=\left\lceil {q+1\over d}\right\rceil-1.
\]

The finite geometric identity gives

\[
 (I-E)\sum_{k=0}^{K}E^k=I-E^{K+1},
 \qquad \nu_\Theta(E^{K+1})\ge q+1.                         \tag{3.1}
\]

Therefore

\[
 (I-E)^{-1}\equiv\sum_{k=0}^{K}E^k
 \pmod {\Theta^{q+1}}                                      \tag{3.2}
\]

in the local power-series ring.  Since Note 1716 shows that no Smith
direction requires a negative power below \(-q\), the displayed finite sum
contains every coefficient of this particular **Schur-unit correction**
which can affect that principal-part range.  This does not yet distribute
the Smith factors among a basis of the whole kernel, and it does **not**
assert that \((I-E)^{-1}\) is a polynomial globally.

If \(r^2\ge(2+\delta)T\) for fixed \(\delta>0\), then

\[
 d\ge {\delta\over2+\delta}r-1,
 \qquad q+1\le {r\over2+\delta}+1.                          \tag{3.3}
\]

Thus, for sufficiently large \(r\), \(K+1=O_\delta(1)\).  The feared
\(O(\sqrt T)\) iteration is absent when the box has fixed proportional
slack.

## 4. Height consequence

Over the fixed number field containing \(b,\alpha\), inverse Vandermonde
entries on at most \(T\) nodes \(i+\alpha j\), \(0\le i,j<r\), have
logarithmic height \(O(T\log(T+r+2))\).  This follows directly from the
Lagrange formula: each denominator is a product of at most \(T-1\)
frequency differences, and each numerator is an elementary symmetric
polynomial of the remaining frequencies.  The large height of the full
Vandermonde determinant is therefore not paid by each inverse entry.

Equations (2.3) then give

\[
 h(E)=O_{b,\alpha}(T\log(T+r+2)).                            \tag{4.1}
\]

Because (3.2) uses only \(O_\delta(1)\) powers, its truncated inverse has
the same scale:

\[
 h\!\left(\sum_{k=0}^{K}E^k\right)
 =O_{b,\alpha,\delta}(T\log(T+r+2)).                         \tag{4.2}
\]

This removes repeated height from this one local Schur-unit inversion in the
fixed-slack regime.  It is an ingredient for saturation, not a saturated
basis theorem.

## 5. What remains

The theorem is deliberately local.  The matrices \(I-E\) can have
nonconstant factors away from \(\Theta=0\), and replacing their inverse by
a global polynomial inverse would be false.  Notes 1707--1709 show that all
non-\(\Theta\) prime multiplicities disappear only after passing to the
whole saturated kernel module, not inside one chart.

There is already a local acceptance condition before global patching.  If
\(D\) is the chart determinant, \(\Delta\) the maximal-minor divisor, and
\(E_c\) the free-column set, the constructed lattice must satisfy

\[
 \det C_{E_c}\sim D/\Delta.                                 \tag{5.1}
\]

As Note 1718 records, the raw adjugate circuits instead have index
\(D^{L-1}\Delta\) when the kernel rank is \(L\); a short chart inverse or a
short principal part alone does not prove (5.1).  Once (5.1) is achieved,
one must still combine compatible charts into a global polynomial saturated
basis (or directly one lifted residual vector) without paying the input
height once per chart.  The residual Bezout certificate then needs the same
additive height control.  Neither the determinant criterion, that patching
theorem, nor Schanuel's conjecture is claimed here.

`tools/check-high-low-theta-saturation.py` verifies the exact Schur
factorization, the valuation gap, the truncated inverse identity, and the
fixed-slack depth numerically and symbolically in finite packets.
