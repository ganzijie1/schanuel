# The actual three-layer determinant reduces to one Schur congruence

## 1. Verdict

Let
\[
 g=1-e^{-V},\qquad f={e^{2g}-1\over2},
\]
and let \(K_D^{(3)}\) be the first \(3D\) ordinary jets of
\[
 {f^i\over i!}{V^j\over j!},\qquad 0\leq i\leq2,\quad 0\leq j<D.
\]
The unresolved determinant in Notes 1860 and 1863 is equivalent to one
strictly smaller congruence.  Put
\[
 M_D=\left[
 \left(f{V^j\over j!}\right)^{(n)}(0),
 \left(f^2{V^j\over j!}\right)^{(n)}(0)
 \right]_{D\leq n<3D,\ 0\leq j<D}.                 \tag{1.1}
\]
Then the exact identity
\[
 \boxed{\det K_D^{(3)}=2^{-D}\det M_D}              \tag{1.2}
\]
holds.  Consequently the desired formula
\(v_2(\det K_D^{(3)})=D(D-1)\) is equivalent to
\[
 \boxed{v_2(\det M_D)=D^2}.                         \tag{1.3}
\]

Moreover the first \(D\)-row, first-layer block of \(M_D\) is a
two-adic unit.  Hence (1.3) is equivalent to a single \(D\times D\)
Schur-complement congruence stated in Section 4.  This is a genuine
reduction, not a proof of the remaining congruence.

## 2. Exact exponential-layer elimination

Write \(E=e^{2g}=1+2f\).  For every fixed \(j\), the change from
\[
 1,\ f,\ {f^2\over2}
 \quad\hbox{to}\quad
 1,\ E,\ E^2
\]
has determinant \(2^{-4}\).  If \(W_D\) is the jet determinant of
\(E^iV^j/j!\), \(0\leq i\leq2\), in the displayed layer order, then
\[
 \det K_D^{(3)}=2^{-4D}\det W_D.                   \tag{2.1}
\]
Now use the exact identities
\[
 E-1=2f,\qquad E^2-1=4(f+f^2).
\]
Subtract the layer-zero column with the same \(j\) from each of the other
two layers and extract \(2\) and \(4\), respectively.  The layer-zero
columns \(V^j/j!\) form the identity in rows \(0,\ldots,D-1\).  Expanding
along them leaves rows \(D,\ldots,3D-1\).  Finally subtract the \(f\)-block
from the \(f+f^2\)-block.  Therefore
\[
 \det W_D=2^{3D}\det M_D,                           \tag{2.2}
\]
and (2.1)--(2.2) prove (1.2).

Equivalently, (1.2) follows directly by expanding the layer-zero identity
block of \(K_D^{(3)}\): the remaining two blocks are \(fV^j/j!\) and
\(f^2V^j/(2j!)\) on rows \(D,\ldots,3D-1\).  The exponential calculation
explains how the same reduction appears in the proposed three-node basis.

This eliminates the correlated Cauchy--Binet sum of Note 1863 completely:
the actual correlation is now concentrated in the square relation between
the two layers of (1.1).

## 3. Every derivative of \(f\) is odd

Set \(a_n=f^{(n)}(0)\), with \(a_0=0\).  Differentiating the defining
identity gives
\[
 f'=e^{-V}(1+2f).
\]
Leibniz's rule therefore gives, for every \(n\geq0\),
\[
 a_{n+1}=(-1)^n+2\sum_{k=0}^n{n\choose k}
                 (-1)^{n-k}a_k.                    \tag{3.1}
\]
Thus
\[
 a_n\equiv1\pmod2\qquad(n\geq1).                  \tag{3.2}
\]

Let
\[
 b_m=(f^2)^{(m)}(0)=\sum_{k=0}^m{m\choose k}a_ka_{m-k}. \tag{3.3}
\]
Index the rows of \(M_D\) by \(n=D+r\), \(0\leq r<2D\).  Its two
blocks have the completely explicit entries
\[
 F_{rj}={D+r\choose j}a_{D+r-j},\qquad
 G_{rj}={D+r\choose j}b_{D+r-j}.                   \tag{3.4}
\]
For \(0\leq r,j<D\), (3.2) gives
\[
 F_{rj}\equiv{D+r\choose j}\pmod2.                \tag{3.5}
\]
The Pascal minor on the right has determinant one over \(\mathbf Z\):
successive row differences reduce it inductively to the corresponding
minor of size \(D-1\).  Hence the leading block
\[
 A_D=(F_{rj})_{0\leq r,j<D}                         \tag{3.6}
\]
has odd determinant for every \(D\).

## 4. The unique remaining identity

Split the two blocks in (3.4) after their first \(D\) rows:
\[
 M_D=\begin{pmatrix}A_D&B_D\\ C_D&E_D\end{pmatrix},
 \qquad
 S_D=E_D-C_DA_D^{-1}B_D.                            \tag{4.1}
\]
Because \(\det A_D\) is odd, \(A_D^{-1}\) has entries in
\(\mathbf Z_2\), and
\[
 v_2(\det M_D)=v_2(\det S_D).                       \tag{4.2}
\]
Thus the all-\(D\) three-layer theorem is now exactly the single determinant
congruence
\[
 \boxed{v_2(\det S_D)=D^2.}                         \tag{4.3}
\]
The stronger pattern found by exact computation is, if \(S_D[k]\) denotes
the leading \(k\times k\) submatrix,
\[
 v_2(\det S_D[k])=kD\qquad(1\leq k\leq D).          \tag{4.4}
\]
Equivalently, fraction-free elimination in this fixed order has \(D\)
successive two-adic pivot increments, each equal to \(D\).  Formula (4.4)
is a promising induction target, but it is finite evidence rather than an
all-\(D\) theorem.  In particular, the stronger-looking entrywise claim
\(S_D\in2^D\operatorname {Mat}_D(\mathbf Z_2)\) is false (already at
\(D=3\)); it must not be substituted for (4.3).

No termwise valuation argument proves (4.3): reduction modulo two makes
the two coherent layers collide, since (3.2)--(3.3) imply
\(b_m\equiv0\pmod2\).  One must retain the next \(D\) two-adic layers
through the Pascal elimination.  This explains both why the generic
filtered deformation in Note 1863 fails and why the exact square relation
still exhibits the observed extra \(D^2\).

The finite checker verifies (1.2), (3.1)--(3.6), and (4.4) for a modest
range.  Those finite instances are evidence only; uniform nonvanishing of
the actual determinant remains conditional on proving (4.3).

## 5. Reproducibility

Run

```text
python tools/check-note1868-actual-three-layer-schur.py
```
