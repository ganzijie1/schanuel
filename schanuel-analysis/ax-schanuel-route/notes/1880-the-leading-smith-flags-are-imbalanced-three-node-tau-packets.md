# The leading Smith flags are imbalanced three-node tau packets

## 1. Exact unification

Fix integers \(D\ge1\) and \(1\le k\le D\). With

\[
 g=1-e^{-V},\qquad f_x={e^{xg}-1\over x},
\]

let \(K_{D,k}(x)\) be the first \(2D+k\) ordinary jets of

\[
 {V^j\over j!}\ (0\le j<D),\qquad
 f_x{V^j\over j!}\ (0\le j<D),\qquad
 {f_x^2\over2}{V^j\over j!}\ (0\le j<k).          \tag{1.1}
\]

There is an integral, translation-invariant three-node polynomial
\(\tau_{D,k}\) such that

\[
 \boxed{\det K_{D,k}(x)=\tau_{D,k}(0,x,2x).}        \tag{1.2}
\]

At the degenerate point,

\[
 \boxed{v_2(\det K_{D,k}(0))=k(D-1).}              \tag{1.3}
\]

At \(x=2\), elimination of the layer-zero identity block gives

\[
 \det K_{D,k}(2)=\det(A_D)\det(T_D[k]),             \tag{1.4}
\]

where \(A_D\) is the odd Pascal block of Note 1868 and \(T_D[k]\) is
the leading \(k\times k\) block of Note 1870's actual residual tail.
Consequently

\[
 v_2(\det T_D[k])=k(D-1)
 \iff
 v_2(\tau_{D,k}(0,2,4))=k(D-1).                    \tag{1.5}
\]

Thus the entire leading-unit line of Note 1875 is exactly one family of
imbalanced three-node tau congruences. This is an unconditional reduction,
not yet a proof of those congruences at \(x=2\).

## 2. The imbalanced reduced alternant

Change the jet coordinate from \(V\) to \(g\); the jet substitution is
lower unitriangular. Define

\[
 W_{D,k}(\lambda_0,\lambda_1,\lambda_2)
 =\det\left[
 \left(e^{\lambda_i g}{V(g)^j\over j!}\right)^{(n)}_{g=0}
 \right],                                                \tag{2.1}
\]

using \(0\le n<2D+k\), the \(D\) columns \(0\le j<D\) at each of
\(\lambda_0,\lambda_1\), and the \(k\) columns \(0\le j<k\) at
\(\lambda_2\). Its coefficients are integers because the jets of
\(V(g)^j/j!\) are unsigned Stirling numbers.

When two nodes collide, matched columns can be subtracted. Hence

\[
 (\lambda_1-\lambda_0)^D
 (\lambda_2-\lambda_0)^k
 (\lambda_2-\lambda_1)^k\mid W_{D,k}                 \tag{2.2}
\]

in the integral polynomial ring. Put

\[
 \tau_{D,k}(\lambda)=
 {W_{D,k}(\lambda)\over
  (\lambda_1-\lambda_0)^D
  (\lambda_2-\lambda_0)^k
  (\lambda_2-\lambda_1)^k}.                         \tag{2.3}
\]

This proves integrality. Common translation of the nodes multiplies every
column function by the same unit \(e^{cg}\), whose initial-jet matrix is
lower unitriangular, proving translation invariance.

At the nodes \((0,x,2x)\), the first \(k\) column triples undergo the
Newton change

\[
 1,\quad {E-1\over x}=f_x,\quad
 {E^2-2E+1\over2x^2}={f_x^2\over2},\qquad E=e^{xg},
\]

while the remaining \(D-k\) pairs undergo \((1,E)\mapsto(1,f_x)\).
The total denominator is \(2^k x^{D+2k}\), exactly the specialization
of the collision divisor in (2.2). This proves (1.2).

The parameter degree satisfies

\[
 \deg\tau_{D,k}(0,x,2x)\le(D-1)(D+2k).              \tag{2.4}
\]

Indeed the numerator degree is at most \(D^2+2Dk\), while the collision
divisor has degree \(D+2k\).

## 3. Uniform solution at the degenerate point

At \(x=0\), the columns in (1.1) are
\(V^j/j!\), \(gV^j/j!\), and \(g^2V^j/(2j!)\). For \(j<k\), change
the three layers to the exponential nodes \(0,-1,-2\); for
\(k\le j<D\), change the first two layers to nodes \(0,-1\). The
layer-change determinant has two-primary valuation \(-k\).

The resulting confluent exponential Vandermonde has node multiplicities
\((D,D,k)\), so its determinant has two-primary valuation

\[
 v_2\left(
 (0-(-1))^{D^2}(0-(-2))^{Dk}((-1)-(-2))^{Dk}
 \right)=Dk.                                             \tag{3.1}
\]

Subtracting the \(k\) powers contributed by the layer change proves
(1.3) for every \(D,k\).

## 4. The remaining coefficient packet

Write

\[
 \det K_{D,k}(x)=\sum_{m\ge0}P_{D,k,m}x^m,\qquad
 N_{D,k}=k(D-1).                                         \tag{4.1}
\]

Integrality and (1.3) reduce the desired congruence to

\[
 \boxed{
 v_2(P_{D,k,m})\ge N_{D,k}-m+1
 \quad(1\le m\le N_{D,k}).}                             \tag{4.2}
\]

Equivalently, after fixing the sign of the constant term,

\[
 2^{-N_{D,k}}\det K_{D,k}(2z)
 \in \{1,-1\}+2z\mathbf Z_2[z].                         \tag{4.3}
\]

For \(k=D\), symmetry of the equal-multiplicity alternant removes the odd
powers and recovers Note 1874. For \(k<D\), odd packets are present, so
(4.2) is strictly stronger than merely reusing the balanced evenness.

Exact computation verifies (4.2) for \(D\le5\), all \(1\le k\le D\).
The tight margin is already zero, so a proof cannot spend an additional
power of two. An all-order proof of (4.2) for every \(k\) proves all leading
valuations in Note 1875 and, at \(k=D\), the actual determinant theorem.
The bordered-minor bounds needed for the Smith inverse remain additional
conditions.

## 5. Reproducibility

Run

```text
python tools/check-note1880-imbalanced-tau-flags.py
```

The checker verifies the mixed Schur-complement identity, exact degenerate
valuation, degree bound, and coefficient inequalities through the stated
finite range. It does not promote (4.2) to an all-order theorem.
