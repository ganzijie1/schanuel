# The page-two actual right-wall borders over `Q`

## 1. Exact pivot chart

This note computes the first actual right-wall borders from the defining
chart and Stirling formulas, over the rationals rather than a finite field.
Put

\[
 s=2,\qquad B=11,\qquad R=18.
\]

In the declared lower-row order `(q,d)` and source order `(u,a,r,v)`, let
`I` be the deterministic RREF independent-row set and `J` the deterministic
RREF pivot-column set of the common lower matrix `P`.  A good prime is used
only to locate these index sets.  Reconstructing the same entries over `Q`
gives

\[
 P\in\mathbf Q^{198\times198},\qquad
 \operatorname{rank}P=128,\qquad
 \dim\ker P=70.                                           \tag{1}
\]

The exact lower pivot is

\[
 A=P[I,J]\in\mathbf Q^{128\times128},
\]

with

\[
 \boxed{
 \det A={29\over2^{68}3^{48}5^{23}7^7}\ne0.}             \tag{2}
\]

Let `U=J^c`.  Every free source column in `U` belongs to the active chart
`C_2^sharp`; neither `(0,0,0)` nor `(1,0,0)` occurs.  Thus the kernel chart

\[
 Y_U=I_{70},\qquad Y_J=-A^{-1}P[I,U]                       \tag{3}
\]

is an explicit rational realization of the active `D`-block inverse
system, and exact multiplication gives `PY=0`.

The checker is the complete specification of `I,J`: it derives them from
the stated row/column orders and emits every selected wall row and free
source column of the witnesses below.  No modular coefficient enters
(2)--(8).

## 2. The two actual Schur matrices

Let `W_m` be the true normalized Ferrers wall at level `m`, including the
source mask, and put

\[
 S_m=W_mY
 =W_m[:,U]-W_m[:,J]A^{-1}P[I,U].                          \tag{4}
\]

For both `m=0,1`,

\[
 W_m\in\mathbf Q^{36\times198},
 \qquad S_m\in\mathbf Q^{36\times70}.                     \tag{5}
\]

The exact ranks are

\[
\begin{array}{c|c|c|c}
m&r_m&\operatorname{rank}S_m&
\operatorname{rank}S_m[\text{rows}\ne r_m]\\ \hline
0&(11,2)&31&30\\
1&(12,2)&34&33.
\end{array}                                                \tag{6}
\]

Consequently the vanishing part of the coloop criterion is also exact:
every `31 x 31`, respectively `34 x 34`, minor avoiding the target is
zero because the corresponding deleted matrix has rank `30`, respectively
`33`.  The checker also exhibits a nonzero minor of each deleted rank.

## 3. Smallest full-rank witnesses and actual factors

At level zero the target Schur row has support one:

\[
 S_0[(11,2),(10,0,0,1)]=1.                                \tag{7}
\]

The deterministic witness has the minimal possible full-rank order `31`
(minimal here means that its order equals the rank; the row/column choice is
the declared greedy/RREF choice, not an optimization of coefficient size) and
determinant

\[
 \boxed{
 \Delta_0={1\over2^{50}3^{28}5^{16}7^8}.}                 \tag{8}
\]

The deleted-target rank-`30` witness selected by the same ordering has the
same determinant.  Thus the base target is visibly a unit pivot after the
other wall directions are eliminated, in agreement with the terminal
logarithm.

At level one the target row is genuinely dense in this rational kernel
chart: it has `47` nonzero entries among the `70` free columns.  The
deterministic witness has the minimal possible full-rank order `34` in the
same sense, and has exact determinant

\[
 \boxed{
 \Delta_1=
 {251493034078961987\over
 24765456075821494724852711424000000}
 ={13\cdot19345618006073999\over
  2^{74}3^{10}5^6 7^2 29}.}                               \tag{9}
\]

This is the first extracted **actual** higher-level right-wall border
factor for a fully specified lower pivot chart.  It is not `-1/2`, and its
large numerator shows concretely why the reciprocal-factorial model cannot
be substituted for the actual Schur matrix without proving the missing
triangular equivalence.

For the deleted target, the deterministic rank-`33` witness is

\[
 \boxed{
 \Delta_1^-=
 {-882659013032826367\over
 10834887033171903942123061248000000000}\ne0.}             \tag{10}
\]

Equations (6), (9), and (10) are exactly the three coloop conditions of
Note 1135:

1. an order-`34` minor containing `(12,2)` is nonzero;
2. every order-`34` minor avoiding `(12,2)` is zero;
3. an order-`33` minor avoiding `(12,2)` is nonzero.

Individual determinant values depend on the declared pivot chart, whereas
the rank drop and coloop statement do not.  Here the chart is fixed
canonically by the existing row/source order, so (9) is a reproducible
actual factor rather than an existential modular certificate.

## 4. Verification

Run

```text
python tools/check-s2-actual-right-wall-exact.py
```

The script rebuilds all exponential and Stirling coefficients as exact
rational numbers, certifies the modularly selected lower pivot over `Q`,
forms (3)--(4), and computes all ranks and displayed determinants over
`Q`.  Its output includes the complete row and source-column labels of the
two nonzero full-rank witnesses.
