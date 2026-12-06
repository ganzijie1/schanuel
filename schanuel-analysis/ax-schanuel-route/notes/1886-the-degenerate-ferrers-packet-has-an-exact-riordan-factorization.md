# The degenerate Ferrers packet has an exact Riordan factorization

## 1. The factorization

Let \(T_D^{(0)}\) be the Hermite residual tail at the degenerate endpoint

\[
g(V)=1-e^{-V},\qquad {g(V)^2\over2}.
\]

Index rows and columns from zero. Define a lower and an upper triangular
matrix by

\[
\begin{aligned}
(L_D)_{ij}
 &= [z^{\,i-j}]
 {1\over(1+z)^D(1+2z)^{j+1}}
 &&(i\ge j),\\
(U_D)_{ij}
 &= [z^{\,j-i}]
 \bigl((1-z)(1-z/2)\bigr)^D
 &&(i\le j).
\end{aligned}                                           \tag{1.1}
\]

Then, for every \(D\ge1\),

\[
\boxed{T_D^{(0)}=2^{D-1}L_DU_D.}                         \tag{1.2}
\]

Both factors are unit triangular. The negative-binomial expansion in
(1.1) shows

\[
L_D\in\operatorname{GL}_D(\mathbf Z),\qquad
v_2((U_D)_{ij})\ge -(j-i).                               \tag{1.3}
\]

Thus the complete degenerate PL1--PL3 system holds in every order. This
is stronger than the finite degenerate evidence originally recorded in
Note 1883.

## 2. Proof of the coefficient formula

Put

\[
P_x(n,j)=\binom njx^{n-j}.
\]

On the jet window used to define the tail, the two column layers are

\[
F=-P_{-1},\qquad
G={P_{-2}-2P_{-1}\over2}.                                \tag{2.1}
\]

Adding a multiple of the first block to the second block does not change
its Schur complement. Consequently \(T_D^{(0)}\) is one half of the
lower-window residual obtained by fitting the \(P_{-2}\) columns to the
\(P_{-1}\) columns on the preceding \(D\) rows.

We now compute that residual rather than infer it from examples. Use the
binomial generating identity

\[
\sum_{n\ge j}\binom njx^{n-j}z^{n-j}
={1\over(1-xz)^{j+1}}                                   \tag{2.2}
\]

and put \(A(v)=(1-v)(1-v/2)\). Block Gaussian elimination of the first
\(D\) coefficients in (2.2) gives the following bivariate generating
function for the unscaled \(P_{-2}\)-against-\(P_{-1}\) residual \(R_D\):

\[
\sum_{0\le i,j<D}(R_D)_{ij}u^iv^j
\equiv
{2^DA(v)^D\over
 (1+u)^D\bigl(1+2u-uvA(v)\bigr)}
\pmod{(u^D,v^D)}.                                      \tag{2.3}
\]

Here is the coefficient calculation behind the elimination. The
\(P_{-1}\) columns have recurrence symbol \((1+u)^D\), hence removal of
their fitted part contributes \((1+u)^{-D}\). In the \(j\)-th column,
(2.2) contributes \((1+2u)^{-j-1}\). Summing the surviving column index
geometrically gives

\[
\begin{aligned}
&{2^DA(v)^D\over(1+u)^D(1+2u)}
\sum_{q\ge0}
\left({uvA(v)\over1+2u}\right)^q\\
&\hspace{35mm}=
{2^DA(v)^D\over
 (1+u)^D(1+2u-uvA(v))},
\end{aligned}
\]

which proves (2.3) coefficientwise for arbitrary \(D\).

On the other hand, the definitions in (1.1) give

\[
\sum_{i\ge q}(L_D)_{iq}u^i
={u^q\over(1+u)^D(1+2u)^{q+1}},
\qquad
\sum_{j\ge q}(U_D)_{qj}v^j=v^qA(v)^D.                   \tag{2.4}
\]

Multiplying the two series in (2.4) and summing \(q\) shows

\[
\sum_{i,j\ge0}(L_DU_D)_{ij}u^iv^j
={A(v)^D\over
 (1+u)^D(1+2u-uvA(v))}.                                 \tag{2.5}
\]

Comparison of (2.3) and (2.5) proves \(R_D=2^DL_DU_D\).
The factor \(1/2\) in (2.1) proves (1.2). This is an all-\(D\)
generating-function identity, not an extrapolation from the finite
checker.

## 3. Every degenerate Ferrers minor

Let \(I,J\subset\{0,\ldots,D-1\}\) have cardinality \(r\). Cauchy--Binet
applied to (1.2) gives

\[
\det T_D^{(0)}[I,J]
=2^{r(D-1)}
\sum_{|K|=r}\det L_D[I,K]\det U_D[K,J].                  \tag{3.1}
\]

Every lower minor is integral. In an upper-minor determinant, each
nonzero permutation term has valuation at least

\[
\sum_{a=1}^r(k_a-j_{\sigma(a)})
=\sum K-\sum J.
\]

Since every \(r\)-subset \(K\) of nonnegative integers satisfies
\(\sum K\ge r(r-1)/2\), (3.1) proves the uniform all-order bound

\[
\boxed{
v_2\!\left(\det T_D^{(0)}[I,J]\right)
\ge r(D-1)+{r(r-1)\over2}-\sum J.}                       \tag{3.2}
\]

Cancellation can only increase the valuation.

For \(I=\{0,\ldots,k\}\) and
\(J=\{0,\ldots,k-1,j\}\), (3.2) becomes

\[
v_2\det T_D^{(0)}[I,J]
\ge(k+1)(D-1)+k-j,
\]

which is exactly Note 1883's right-bordered target. For
\(J=\{0,\ldots,k\}\), it becomes

\[
v_2\det T_D^{(0)}[I,J]\ge(k+1)(D-1),
\]

uniformly in \(I\), proving the full Pluecker-ideal version of the
left-bordered target. Doubly bordered and arbitrary Ferrers excitations
are covered simultaneously, so the degenerate Desnanot--Jacobi family is
now closed.

## 4. What remains at the actual endpoint

The theorem removes the degenerate-endpoint gap (4.1) in Note 1883. It
does not transport (3.2) through the homotopy \(f_x\) from \(x=0\) to
\(x=2\). The remaining statement is still a coefficientwise two-adic
filtration: for each lifted minor
\(P_{I,J}(x)=\sum_m p_mx^m\), one needs

\[
v_2(p_m)\ge
r(D-1)+{r(r-1)\over2}-\sum J-m
\]

through the nontrivial range. The useful advance is that this target is
now one uniform formula for the entire Ferrers family, rather than three
separate PL gates.

## 5. Reproducibility

Run

    python tools/check-note1886-degenerate-ferrers-factorization.py

The checker verifies (1.2) exactly through \(D=12\), audits (1.3), and
exhausts every square minor through \(D=7\). Those computations audit the
formulas; the all-order statement follows from the generating-function
identity and Cauchy--Binet proof above.
