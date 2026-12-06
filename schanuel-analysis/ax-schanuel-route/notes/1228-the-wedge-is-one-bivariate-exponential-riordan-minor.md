# The wedge is one bivariate exponential-Riordan minor

The stretched-Ferrers coordinates of Note 1227 turn every primitive entry
into a coefficient of one common bivariate function family.  The depth
variable is an actual divided-power coordinate, not merely an elimination
label.

## 1. Common row functionals

For `(u,d)` in `Omega_m`, put

\[
 C=s+4+u+d,
 \qquad K=2s-6-u-2d,                                \tag{1}
\]

and retain the row normalization `L=L(u,d)` from Note 1227.  Define

\[
 \Lambda_{u,d}(F)=L!\,[Y^Cz^K]F(Y,z),               \tag{2}
\]

where Laurent powers are allowed in the column functions.

## 2. Common column functions

Return temporarily to `(delta,beta,P,X)` and put `x=1+z`.  For `beta=0`
define

\[
 \Phi_{\delta,0,P,X}
 ={e^Y\over P!}
 Y^{P-X+\delta}z^{2X-\delta}
 x^{,2s+1-\delta-2P}.                              \tag{3}
\]

For `beta=1` define

\[
 \Phi_{\delta,1,P,X}
 ={e^Y\over P!}
 Y^{P+2+2X+\delta}z^{-2-2X-\delta}
 x^{,2s-1-2X-\delta-2P}.                           \tag{4}
\]

Then the whole primitive matrix is exactly

\[
 \boxed{U_{(u,d),(\delta,\beta,P,X)}
       =\Lambda_{u,d}(\Phi_{\delta,\beta,P,X}).}    \tag{5}
\]

Indeed the `Y` coefficient contributes `1/(c_beta-P)!`, while the `z`
coefficient contributes the Pascal factor in Note 1226.  The outside
factor is precisely `L!/P!`.

## 3. Depth is a divided-power coordinate

Set

\[
                         W={Y\over(1+z)^2}.           \tag{6}
\]

Equations (3)--(4) factor as

\[
 \Phi_{\delta,\beta,P,X}
 =e^Y B_{\delta,\beta,X}(Y,z){W^P\over P!},          \tag{7}
\]

where

\[
 B_{\delta,0,X}
 =Y^{-X+\delta}z^{2X-\delta}(1+z)^{2s+1-\delta},    \tag{8}
\]

\[
 B_{\delta,1,X}
 =Y^{2+2X+\delta}z^{-2-2X-\delta}
  (1+z)^{2s-1-2X-\delta}.                           \tag{9}
\]

Thus the Ferrers depth `P` is exactly the divided-power degree in one
coordinate `W`.  The face filtration in Notes 1224--1225 is the
`W`-adic filtration of this finite coefficient pairing.

## 4. Why the Newton endpoint factor appears

At fixed row factorial level, passing from the divided powers in (7) to
Newton differences replaces successive powers of `(1+z)^(-2)` by their
finite differences.  The associated-graded factor is

\[
 \left(1-(1+z)^{-2}\right)^P
 ={z^P(z+2)^P\over(1+z)^{2P}}.                      \tag{10}
\]

This recovers the two-endpoint factor of Note 1226 directly from the
single coordinate (6).  The fold of Note 1227 orders the coefficients at
the two endpoints `z=0` and `z=-2`.

## 5. Exact remaining lemma

The all-order primitive wedge theorem now reduces to the following
coefficient-pairing statement.

> On the stretched Ferrers board `Omega_m`, the `W`-adic associated
> graded of the pairing (2), (7), ordered by the fold of Note 1227, has
> the block diagonals of Note 1225.

The common invertible factor `e^Y`, the divided powers `W^P/P!`, and the
endpoint factor (10) are now explicit.  What remains is a finite boundary
calculation for the two walls in (5), rather than an unidentified Schur
complement.

Every coefficient identity in (3)--(5), including Laurent shifts and
factorials, is checked independently by

```text
python tools/check-primitive-wedge-coefficient-model.py 3 4 5 6 7 8 9 10
```
