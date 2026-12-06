# The three-layer homotopy is an integral translation-invariant tau polynomial

## 1. Result and remaining congruence

Put
\[
 g=1-e^{-V},\qquad f_x={e^{xg}-1\over x},
\]
and let \(K_D(f_x)\) be the first \(3D\) jets of
\[
 {V^j\over j!},\qquad f_x{V^j\over j!},\qquad
 {f_x^2\over2}{V^j\over j!}\quad(0\le j<D).
\]
There is an integral polynomial
\(\tau_D(\lambda_0,\lambda_1,\lambda_2)\) which is symmetric and invariant
under common translation of its three arguments, such that
\[
 \boxed{\det K_D(f_x)=\tau_D(0,x,2x).}             \tag{1.1}
\]
This gives a finite Grassmannian/tau interpretation of Note 1869's
homotopy without invoking infinite-dimensional KP theory.

Write
\[
 \det K_D(f_x)=\sum_{m=0}^{3D(D-1)}P_{D,m}x^m,
 \qquad N=D(D-1).                                  \tag{1.2}
\]
Then, for every \(D\),
\[
 P_{D,m}\in\mathbf Z,\quad P_{D,2m+1}=0,
 \quad P_{D,0}=2^N.                                \tag{1.3}
\]
Consequently Note 1869's coefficientwise target is exactly the finite set
of inequalities
\[
 \boxed{v_2(P_{D,m})\ge N-m+1
 \quad(0<m\le N, m\ {\rm even}).}                 \tag{1.4}
\]
Indeed terms with \(m>N\) acquire enough powers of two from substituting
\(x=2z\) by integrality alone.  If (1.4) holds, then
\[
 2^{-N}\det K_D(f_{2z})\in1+2z^2\mathbf Z_2[z],    \tag{1.5}
\]
and \(z=1\) proves the actual determinant valuation.

Formula (1.4) is not proved here.  Exact coefficient computation through
\(D=7\) finds no counterexample; in that range every positive coefficient
of (1.5) is in fact divisible by \(4\).  This is finite evidence only.

## 2. The reduced three-node alternant

Change the jet coordinate from \(V\) to \(g\).  Since \(g'(0)=1\), the
change-of-coordinate matrix on the first \(3D\) jets is lower unitriangular
and does not change the determinant.  Define
\[
 W_D(\lambda_0,\lambda_1,\lambda_2)=
 \det\left[
 \left(e^{\lambda_i g}{V(g)^j\over j!}\right)^{(n)}_{g=0}
 \right]_{0\le n<3D,\ 0\le i\le2,\ 0\le j<D}.     \tag{2.1}
\]
The coefficients are integral polynomials in the \(\lambda_i\).  Indeed
the ordinary jets of \(V(g)^j/j!\), where
\(V(g)=-\log(1-g)\), are the unsigned Stirling numbers of the first kind.

If \(\lambda_k=\lambda_\ell\), the corresponding \(D\)-column blocks
coincide.  Subtracting matched columns shows that
\((\lambda_\ell-\lambda_k)^D\) divides \(W_D\).  The three distinct linear
forms are relatively prime in the polynomial UFD, so
\[
 \Delta(\lambda)^D
 =\prod_{0\le k<\ell\le2}(\lambda_\ell-\lambda_k)^D
 \quad\hbox{divides }W_D\hbox{ in }\mathbf Z[\lambda_0,\lambda_1,\lambda_2].
\]
Set
\[
 \tau_D(\lambda)={W_D(\lambda)\over\Delta(\lambda)^D}. \tag{2.2}
\]
This proves integrality.

Swapping two node blocks changes \(W_D\) by
\((-1)^{D^2}=(-1)^D\), exactly the sign acquired by \(\Delta^D\).
Therefore \(\tau_D\) is symmetric.  Replacing every \(\lambda_i\) by
\(\lambda_i+c\) multiplies every function in (2.1) by the common analytic
unit \(e^{cg}\).  Common multiplication acts on initial jets by a lower
triangular matrix with diagonal one.  Hence
\[
 \tau_D(\lambda_0+c,\lambda_1+c,\lambda_2+c)
 =\tau_D(\lambda_0,\lambda_1,\lambda_2).            \tag{2.3}
\]

## 3. Newton divided differences prove the specialization

Take the three parameter nodes \(0,x,2x\), so their exponential blocks are
\(1,E,E^2\), where \(E=e^{xg}\).  The Newton divided differences are
\[
 1,\qquad {E-1\over x}=f_x,\qquad
 {E^2-2E+1\over2x^2}={f_x^2\over2}.                \tag{3.1}
\]
For each \(j\), this column transformation has determinant
\(1/(2x^3)\).  But
\[
 \Delta(0,x,2x)^D=(2x^3)^D.
\]
Thus all denominators cancel against the collision factor and (1.1)
follows exactly.

Symmetry and translation invariance give
\[
 \tau_D(0,-x,-2x)=\tau_D(2x,x,0)=\tau_D(0,x,2x),
\]
which proves the vanishing of all odd coefficients in (1.3).  In a
determinant term, row \(n\) contributes parameter degree at most \(n-j\)
to a column with index \(j\).  Thus the numerator degree is at most
\[
 \sum_{n=0}^{3D-1}n-3\sum_{j=0}^{D-1}j=3D^2.
\]
Subtracting the degree \(3D\) of \(\Delta^D\) gives the tight upper bound
\(3D(D-1)\) in (1.2); the checker verifies that the top coefficient is
nonzero in its stated range.  Finally at \(x=0\), (3.1)
becomes the confluent basis \(1,g,g^2/2\), and Note 1863 gives
\(P_{D,0}=2^{D(D-1)}\) in the present column order.

## 4. Exact Cauchy--Binet packets

In the divided-power \(g\)-coordinate,
\[
 f_x=\sum_{e\ge0}x^e g^{[e+1]},\qquad
 {f_x^2\over2}=\sum_{e\ge0}(2^{e+1}-1)x^e g^{[e+2]}. \tag{4.1}
\]
Hence \(P_{D,m}\) is the finite sum over all choices of excesses
\(e_{1,j},e_{2,j}\ge0\) with total \(m\), of the jet determinant of
\[
 {V^j\over j!},\quad
 g^{[e_{1,j}+1]}{V^j\over j!},\quad
 g^{[e_{2,j}+2]}{V^j\over j!},                    \tag{4.2}
\]
multiplied by
\[
 \prod_{j=0}^{D-1}(2^{e_{2,j}+1}-1).               \tag{4.3}
\]
This is the exact correlated Plücker packet: every weight in (4.3) is
odd, and cancellation inside the fixed-total-excess packet is essential.
The \(D=5\) generic filtered counterexample of Note 1863 does not preserve
these packets.

The missing all-order lemma is now precise: the total packet (4.2)--(4.3)
must lie in \(2^{N-m+1}\mathbf Z\) for every positive even
\(m\le N\).  It is not enough to prove the bound term by term.

## 5. Relation to normalized-frame tau expansions

Nakayashiki's normalized-frame construction writes a big-cell tau function
as a constant term plus positive-weight Schur terms, with coefficients
given by Plücker coordinates and controlled algebraically by Giambelli
determinants.  This supports the interpretation of (2.2) and (4.2) as a
finite normalized-frame tau expansion.  However the cited construction is
over complex coefficients and does not give a two-adic content estimate
for these Plücker coordinates.  Therefore it does not prove (1.4); an
additional integral rim-shift or Fitting-ideal lemma is still required.

Reference: A. Nakayashiki, *Tau Functions of (n,1) Curves and Soliton
Solutions on Non-Zero Constant Backgrounds*, arXiv:2011.10691, especially
the normalized Schur expansion and Plücker/Giambelli construction.

## 6. Reproducibility

Run

```text
python tools/check-note1874-three-node-tau-packets.py
```

The default audit checks all coefficients through \(D=6\); `--extended`
also checks \(D=7\).  These computations are evidence for (1.4), not its
proof.
