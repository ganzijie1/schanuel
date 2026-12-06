# The degenerate three-layer determinant is uniform, but filtered deformation is not

## 1. Verdict

Put
\[
 g=1-e^{-V},\qquad b^{g}_{i,j}={g^i\over i!}{V^j\over j!}
 \quad(0\leq i\leq2, 0\leq j<D),
\]
and let \(K_D^g\) be the first \(3D\) ordinary jets of these \(3D\)
columns.  For every \(D\geq1\),
\[
 \boxed{\det K_D^g=\pm2^{D(D-1)}}.                 \tag{1.1}
\]
Thus the degeneration mentioned in Note 1860 is uniformly nonsingular and
has exactly the conjectured two-adic valuation.

This does **not** yet prove the corresponding assertion for
\[
 f={e^{2g}-1\over2}.
\]
In fact, the apparently sufficient statement that the higher divided-power
coefficients have the same two-adic lower bounds is false.  Section 3 gives
an exact \(D=5\) counterexample.  Consequently a proof for the actual \(f\)
must use the exact exponential relation between its first two powers; a
generic filtered-deformation argument cannot work.

## 2. Uniform proof for the degeneration

For \(k=0,1,2\) and \(0\leq j<D\), set
\[
 E_{k,j}=e^{-kV}{V^j\over j!}.
\]
Since
\[
 {g^i\over i!}={1\over i!}\sum_{k=0}^i(-1)^k
 {i\choose k}e^{-kV},
\]
the change from the \(E_{k,j}\) to the \(b^g_{i,j}\), separately for every
\(j\), is triangular with diagonal \((1,-1,1/2)\).  Hence
\[
 \det K_D^g=\pm2^{-D}\det W_D,                    \tag{2.1}
\]
where \(W_D\) is the jet matrix of all \(E_{k,j}\).

Write \(\lambda_k=-k\).  Its entries are
\[
 E_{k,j}^{(n)}(0)={n\choose j}\lambda_k^{n-j}
 ={1\over j!}\left({\partial\over\partial\lambda}\right)^j
 \lambda^n\bigg|_{\lambda=\lambda_k}.             \tag{2.2}
\]
Thus \(W_D\) is the standard divided confluent Vandermonde matrix at the
three nodes \(0,-1,-2\), each of multiplicity \(D\).  The confluent
Vandermonde formula (with no internal factorials because of the \(1/j!\) in
(2.2)) gives
\[
 \det W_D=\pm\prod_{0\leq k<\ell\leq2}
 (\lambda_\ell-\lambda_k)^{D^2}
 =\pm2^{D^2}.                                      \tag{2.3}
\]
Combining (2.1) and (2.3) proves (1.1), including nonvanishing, for all
\(D\).

## 3. The filtered-deformation lemma is false

Work in the divided-power ring in the coordinate \(g\).  Consider
\[
 u_1=\sum_{r\geq1}2^{r-1}{g^r\over r!},\qquad
 u_2={g^2\over2}+\sum_{r\geq3}2^{r-2}{g^r\over r!}. \tag{3.1}
\]
These have exactly the coefficient bounds suggested by the actual system:
the excess-\(r\) coefficient in layer one is divisible by \(2^{r-1}\), and
that in layer two by \(2^{r-2}\).  Form the first \(15\) jets of
\[
 {V^j\over j!},\quad u_1{V^j\over j!},\quad
 u_2{V^j\over j!}\qquad(0\leq j<5).                 \tag{3.2}
\]
Exact integer arithmetic gives
\[
 \det(3.2)=432602654351005581312
 =2^{19}\cdot825124081327449,                       \tag{3.3}
\]
and the second factor is odd.  But \(D(D-1)=20\).  Therefore neither the
coefficient lower bounds nor the associated Ferrers weights imply even the
lower bound \(v_2(\det)\geq D(D-1)\).

The actual second layer has the stronger coherent formula
\[
 {f^2\over2}=\sum_{r\geq2}
 2^{r-2}(2^{r-1}-1){g^r\over r!},                    \tag{3.4}
\]
while
\[
 f=\sum_{r\geq1}2^{r-1}{g^r\over r!}.               \tag{3.5}
\]
The odd factor \(2^{r-1}-1\), and its correlation with (3.5), cannot be
discarded.

## 4. The exact remaining identity

Let \(N=3D\).  For a choice of layer indices
\(\rho=(r_{i,j})\), with \(r_{0,j}=0\), \(r_{1,j}\geq1\), and
\(r_{2,j}\geq2\), let \(M_D(\rho)\) denote the \(N\)-jet determinant of
\[
 {g^{r_{i,j}}\over r_{i,j}!}{V^j\over j!}
 \quad (i=0,1,2, 0\leq j<D).
\]
Terms with \(r_{i,j}\geq N\) vanish in the \(N\)-jet quotient.  Multilinearity
gives the finite, exact Cauchy--Binet expansion
\[
 \det K_D^{(3)}=
 \sum_\rho
 \left(\prod_j2^{r_{1,j}-1}\right)
 \left(\prod_j2^{r_{2,j}-2}(2^{r_{2,j}-1}-1)\right)
 M_D(\rho).                                         \tag{4.1}
\]
The base term \(r_{1,j}=1,r_{2,j}=2\) is precisely (1.1).  The missing
uniform theorem is the following exact cancellation statement:

* all terms of (4.1) whose apparent valuation is below \(D(D-1)\) cancel
  in correlated packets;
* after division by \(2^{D(D-1)}\), the surviving sum is odd.

The counterexample (3.3) proves that this cancellation cannot be obtained
from valuations term by term.  It must use either an explicit
sign-reversing/packet involution retaining the factors
\(2^{r-1}-1\), or an equivalent exact recurrence for (4.1).  Until that
identity is proved, uniform nonvanishing of the actual \(K_D^{(3)}\) remains
open; the finite computations in Note 1860 do not close it.

## 5. Reproducibility

Run

```text
python tools/check-note1863-degenerate-three-layer.py
```

The checker verifies the confluent Vandermonde formula for a range of exact
symbolic sizes, the closed determinant (1.1), the exact counterexample
(3.3), and the actual divided-power coefficient formula (3.4).
