# Note 2177. A Cayley-border corank transfers exact theta content

## 1. The asymmetric theta matrix

Note 2176 proves that a separable matrix ([QB\mid pB]) cannot create
theta content.  The first genuinely different architecture is

\[
 A=[QB_0\mid pB_1],\qquad \gcd(p,Q)=1,                 \tag{1.1}
\]

where (B_0,B_1\in M_{r,K}(\mathbf Z)) are the two Hasse-coordinate
transforms.  Let (ell\mid Q), put (e=v_\ell(Q)), and assume (p) is
an (ell)-adic unit.

If the Smith invariant factors of (B_1) over (mathbf Z_ell) have
valuations

\[
 0\le s_1\le\cdots\le s_{r-d}<\infty,
 \qquad s_{r-d+1}=\cdots=s_r=\infty,                  \tag{1.2}
\]

then every maximal minor of (A) must use at least (d) columns from
(QB_0).  Consequently

\[
 v_\ell(\Delta_r(A))\ge de+\sum_{i=1}^{r-d}s_i.       \tag{1.3}
\]

If a mixed minor using exactly (d) (B_0)-columns and (r-d)
(B_1)-columns is a unit after division by the right side, equality holds.
This is the local, sharp **border-corank transfer criterion**.

## 2. Exact model and the saved kernel power

The normal form is

\[
 B_0=I_r,
 \qquad B_1=J_d:=\operatorname {diag}
 (\underbrace{1,\ldots,1}_{r-d},\underbrace{0,\ldots,0}_{d}). \tag{2.1}
\]

Then

\[
 \boxed{\Delta_r([QI_r\mid pJ_d])=Q^d}.               \tag{2.2}
\]

Moreover

\[
 AA^T=\operatorname {diag}
 (\underbrace{Q^2+p^2,\ldots,Q^2+p^2}_{r-d},
  \underbrace{Q^2,\ldots,Q^2}_{d}),                  \tag{2.3}
\]

and hence

\[
 \boxed{
 \operatorname {covol}(\ker A)
 =(Q^2+p^2)^{(r-d)/2}.}                               \tag{2.4}
\]

Compared with the separable cost
((Q^2+p^2)^{r/2}\asymp Q^r), the corank-(d) channel saves exactly
(Q^d) at leading order.  Combining this with the (Q^{-r}) theta
determinant of Note 2173 leaves a genuine (Q^{-d}) strict factor after
saturated completion.

## 3. Why the filtered Cayley pencil has the right shape

After the integral row differences of Note 2171, an (m\times m)
filtered Cayley Hankel pencil is one logarithmic border over an
((m-1)\times m) rational beta--Cauchy block:

\[
 \begin{pmatrix}
   \text{affine Cayley border in }L_q\\
   \hline
   \text{rational beta block}
 \end{pmatrix}.                                      \tag{3.1}
\]

Thus deletion of the unique border has corank one.  Equations
(1.3)--(2.4) show that the following realization would be sufficient:

> **BCCTR (border-channel Cayley--theta realization).**  After the common
> integral row/column operations, the (P_x) Hasse alternative has access
> to the full bordered block (B_0), while the (P_y) alternative factors
> through the border-deleted beta block (B_1); and the mixed minor using
> the unique (P_x) border column is primitive modulo every prime dividing
> (Q), after removal of Note 2172's common Cauchy divisor.

BCCTR gives (d=1) and hence one uncancelled (Q^{-1}) per independent
Cayley border.  Taking exterior products of (b) independent bordered
blocks would give (Q^{-b}).  This is precisely the sort of linear gain
which the Chudnovsky labelled collision estimate can amplify.

## 4. What is and is not proved

The border-corank transfer theorem (1.3) and its exact normalization
(2.2)--(2.4) are unconditional.  The one-border form (3.1) is the theorem
of Note 2171.

BCCTR itself is not yet proved.  It requires tracing the two Hasse
coordinates through the *entry-level* Cayley row differences.  It cannot
be inferred merely by differentiating the final scalar determinant with
respect to (L_q): determinant differentiation and construction of the
rectangular coefficient module are different operations.  The next
calculation is therefore sharply specified—construct those two entry-level
matrices and test whether the (P_y) channel loses exactly the logarithmic
border while retaining full beta rank.

Run

    python tools/check-note2177-border-corank-transfer.py

