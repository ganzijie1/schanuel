# A Pascal LDU criterion would give a linear actual Smith bound

## 1. Exact conditional theorem

Let \(T_D\) be the actual Hermite-residual tail of Note 1870. Suppose its
natural-order elimination exists and write

\[
T_D=L_DP_DQ_D,                                           \tag{1.1}
\]

where \(L_D\) is unit lower triangular, \(P_D\) diagonal, and \(Q_D\)
unit upper triangular. Consider the **Pascal LDU criterion**

\[
\begin{aligned}
v_2((P_D)_{ii})&=D-1,                                    \tag{PL1}\\
L_D&\in\operatorname {GL}_D(\mathbf Z_2),                \tag{PL2}\\
v_2((Q_D)_{ij})&\ge -(j-i)\quad(i<j).                    \tag{PL3}
\end{aligned}
\]

If (PL1)--(PL3) hold, then \(T_D\) is nonsingular and its largest
two-adic Smith exponent satisfies

\[
\boxed{q_D\le 2D-2.}                                    \tag{1.2}
\]

The implication is an all-order theorem. It is not yet proved all-order
that the actual \(T_D\) satisfies the criterion. Exact computation verifies
it through \(D=12\). Thus this note reduces the broad \(O(D\log D)\) inverse
problem to three explicit bordered-minor congruence families, but does not
claim the final unconditional bound.

## 2. Proof

Put \(N_D=Q_D-I\). Since \(N_D\) is strictly upper triangular,

\[
Q_D^{-1}=I-N_D+N_D^2-\cdots+(-1)^{D-1}N_D^{D-1}.         \tag{2.1}
\]

An entry of \(N_D^r\) from \(i\) to \(j\) is a sum over increasing paths
\(i=i_0<i_1<\cdots<i_r=j\). By (PL3), every product on such a path has
valuation at least

\[
-\sum_s(i_s-i_{s-1})=-(j-i).                             \tag{2.2}
\]

The ultrametric inequality preserves this bound under summation. Hence

\[
2^{D-1}Q_D^{-1}\in\operatorname {Mat}_D(\mathbf Z_2).   \tag{2.3}
\]

By (PL1), \(2^{D-1}P_D^{-1}\) is integral; by (PL2), \(L_D^{-1}\)
is integral. Therefore

\[
2^{2D-2}T_D^{-1}=
(2^{D-1}Q_D^{-1})(2^{D-1}P_D^{-1})L_D^{-1}
\in\operatorname {Mat}_D(\mathbf Z_2),                  \tag{2.4}
\]

proving (1.2). Note 1870 transfers the same bound to the full actual
three-layer matrix.

## 3. Determinantal form

Let \(T_D[k]\) be the leading \(k\times k\) submatrix and
\(\Delta_k=\det T_D[k]\), \(\Delta_0=1\). Fraction-free elimination gives

\[
(P_D)_{kk}=\Delta_{k+1}/\Delta_k.                        \tag{3.1}
\]

Thus (PL1) is exactly

\[
v_2(\Delta_k)=k(D-1)\quad(1\le k\le D),                 \tag{3.2}
\]

the Note 1868 flag formula after \(T_D=S_D/2\). The entries of \(L_D\)
and \(Q_D\) are ratios of adjacent bordered leading minors, so (PL2)--(PL3)
are the missing codimension-one information which a determinant alone
cannot provide.

## 4. Finite structure and the sharper formula

For \(1\le D\le12\), exact rational elimination verifies (PL1)--(PL3),
and also

\[
v_2((Q_D^{-1})_{ij})\ge -(j-i).                          \tag{4.1}
\]

The latter follows formally from (PL3), but is checked independently.
The observed exact largest exponent remains

\[
q_D=D-1+v_2((D-1)!).                                    \tag{4.2}
\]

The factorization separates its visible contributions: \(D-1\) is the
common pivot valuation, while computation gives

\[
\min_{i,j}v_2((Q_D^{-1})_{ij})=-v_2((D-1)!)             \tag{4.3}
\]

through the audit range. Formula (4.3) is not proved all-order. A
factorially normalized Pascal formula for \(Q_D^{-1}\) would explain
(4.2); (PL3) already suffices for the required linear theorem.

## 5. Boundary interpretation

The formal change \(f=\phi(g)=(e^{2g}-1)/2\) is an automorphism of
\(\mathbf Z_2[[g]]\), with inverse

\[
g={1\over2}\log(1+2f)\in\mathbf Z_2[[f]].               \tag{5.1}
\]

It preserves a complete triangular jet lattice. The rectangle
\(0\le i\le2, 0\le j<D\) is not preserved because powers \(g^r\), \(r\ge3\),
cross its upper boundary. Note 1870's Schur tail \(T_D\) is precisely where
this boundary leakage survives after the interior Pascal block is removed.
The triangular path loss in (PL3) is therefore the concrete candidate for
controlling that boundary quotient. Proving stable integral equivalence
of this quotient with the degenerate quotient would prove still more:
equality of their Smith forms. That equivalence remains a target, not a
conclusion of the formal coordinate automorphism alone.

## 6. Reproducibility

Run `python tools/check-note1873-pascal-ldu-criterion.py`. The checker
verifies exact LDU reconstruction, (PL1)--(PL3), the path-bound conclusion,
and the sharper formula through \(D=12\). Finite checks are not an all-order
proof of the criterion.
