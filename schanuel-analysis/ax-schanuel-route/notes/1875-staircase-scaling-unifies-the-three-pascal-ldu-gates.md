# Staircase scaling unifies the three Pascal LDU gates

## 1. Exact reformulation

Let \(T_D\) be the actual residual tail and set

\[
C_D=\operatorname {diag}(2^{D-1},2^{D-2},\ldots,2,1),
\qquad Z_D=T_DC_D^{-1}.                                 \tag{1.1}
\]

The three conditions of Note 1873 are equivalent to the following
staircase-normalized LDU statement:

\[
Z_D=L_D\Pi_DU_D,                                        \tag{1.2}
\]

where

\[
L_D,U_D\in\operatorname {GL}_D(\mathbf Z_2),qquad
v_2((\Pi_D)_{ii})=i.                                    \tag{1.3}
\]

Both triangular factors are unit triangular. In particular, if (1.2)--
(1.3) hold in every order, then Note 1873 gives

\[
q_D\le2D-2.                                             \tag{1.4}
\]

This is an exact algebraic reformulation, not an all-order proof that
\(Z_D\) has the asserted integral LDU. Exact computation now verifies it
through \(D=20\), with no counterexample.

## 2. Proof of equivalence

Suppose \(Z_D=L_D\Pi_DU_D\). Since \(T_D=Z_DC_D\), its normalized LDU is

\[
T_D=L_DP_DQ_D,
\quad (P_D)_{ii}=(\Pi_D)_{ii}2^{D-1-i},
\quad (Q_D)_{ij}=(U_D)_{ij}2^{i-j}.                     \tag{2.1}
\]

Thus (1.3) gives \(v_2((P_D)_{ii})=D-1\), integrality of \(L_D\) is PL2,
and integrality of \(U_D\) is exactly PL3. Conversely, rescale the PL
factorization by \(C_D^{-1}\) in (2.1). This proves the equivalence.

The new form explains the upper-path loss: it is not intrinsic to the
upper cardinal solve. It is exactly the difference between adjacent
column weights in the staircase \(C_D\).

## 3. A single bordered-minor target

Write

\[
\delta_k=\det Z_D[0{:}k,0{:}k],\qquad\delta_0=1.        \tag{3.1}
\]

For (0\le k<i<D) and (k<j<D), define the two bordered leading minors

\[
\begin{aligned}
B^-_{i,k}&=\det Z_D[\{0,\ldots,k-1,i\},\{0,\ldots,k\}],\\
B^+_{k,j}&=\det Z_D[\{0,\ldots,k\},\{0,\ldots,k-1,j\}]. \tag{3.2}
\end{aligned}
\]

Standard fraction-free elimination gives

\[
(\Pi_D)_{kk}={\delta_{k+1}\over\delta_k},\qquad
(L_D)_{ik}={B^-_{i,k}\over\delta_{k+1}},\qquad
(U_D)_{kj}={B^+_{k,j}\over\delta_{k+1}}.                \tag{3.3}
\]

Consequently the entire PL1--PL3 problem is equivalent to

\[
\boxed{
\begin{aligned}
v_2(\delta_k)&={k(k-1)\over2},\\
v_2(B^-_{i,k})&\ge{k(k+1)\over2},\\
v_2(B^+_{k,j})&\ge{k(k+1)\over2}.
\end{aligned}}                                          \tag{3.4}
\]

This is the requested bordered-leading-minor formulation. It removes the
ambient \(D\) from every target valuation; only the border size \(k\)
remains.

## 4. Desnanot--Jacobi induction interface

For any square matrix and adjacent row and column deletions,
Desnanot--Jacobi gives

\[
\det M\det M_{ij}^{ij}
=\det M_i^i\det M_j^j-\det M_i^j\det M_j^i.             \tag{4.1}
\]

Applied to successive leading/bordered packets of \(Z_D\), (4.1) expresses
the size-\((k+1)\) target in terms of size-\(k\) leading and bordered
targets. The valuation ledger in (3.4) is stable under multiplication:
both products on the right have the required triangular lower bound.

What remains nonformal is the unit assertion in the first line of (3.4):
the two right-hand products may cancel modulo the next power of two.
Thus Desnanot--Jacobi propagates the lower bounds for bordered packets once
the neighboring packet is available, but exact leading valuation requires
a mod-two noncancellation invariant. Finding that invariant is now the
sole sharp part of the induction; it is the same determinant obstruction
already visible in Notes 1868--1869.

## 5. Relation with the formal coordinate boundary

The coordinate change

\[
f={e^{2g}-1\over2},\qquad g={1\over2}\log(1+2f)
\]

is integral over \(\mathbf Z_2\) in both directions. On a complete
triangular divided-power lattice it is unimodular. The weights in \(C_D\)
measure the distance of a rectangular column from its missing upper
boundary. Hence \(Z_D\) is the natural candidate for the integral boundary
quotient map. Proving (3.4) would make this interpretation rigorous and
would give a linear actual Smith bound. Proving that this boundary map is
stably equivalent to the degenerate one would additionally explain the
observed equality of the complete Smith forms.

Neither stable equivalence nor (3.4) is claimed here as an all-order
theorem.

## 6. Reproducibility

Run `python tools/check-note1875-staircase-bordered-minors.py`. The checker
verifies the equivalent LDU conditions and exact reconstruction through
\(D=20\), and directly checks the bordered minors through \(D=10\).
These computations are evidence, not a proof of the all-order
bordered-minor congruences.
