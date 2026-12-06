# Bordered factorial-Schur blocks obey Jacobi isolation, not free gain

## 1. The saturated starting point

Note 1447 constructs the canonical integer remainder matrix

\[
                         M_D=H_D C_D,
 \qquad                 |\det C_D|=\Psi_D.             \tag{1.1}
\]

It therefore supersedes the provisional boundary in Section 4 of Note
1448: there is now a standalone integral matrix carrying the residual
factorial-Schur determinant.  The universal confluent factor `V_D` has
already been saturated out.  This note studies, over a DVR `O` with
uniformizer `pi`, the genuinely residual bordered block

\[
 \mathcal M=
 \begin{pmatrix}C_D&X\\Y&Q_c\end{pmatrix},
 \qquad
 Q_c=\begin{pmatrix}\mu&-c\\0&p\end{pmatrix}.          \tag{1.2}
\]

The verdict is:

* Smith and Jacobi formulas give exact finite conditions under which a
  valuation of `det M` transfers to `det C_D`;
* without those isolation conditions, an arbitrarily large Schur valuation
  can be produced while the local lattice contents of `X,Y` stay fixed;
* such a cancellation is not a proved arithmetic gain.  Globally its
  coefficient congruence or height must be charged separately.

## 2. Residual Smith coordinates

Apply unimodular row and column operations to `C_D`.  They carry `X,Y` with
them and reduce the problem to

\[
 C=\operatorname {diag}(\pi^{\alpha_1},\ldots,
                         \pi^{\alpha_N}),
 \qquad 0\leq\alpha_1\leq\cdots\leq\alpha_N.          \tag{2.1}
\]

Put

\[
 A=\sum_i\alpha_i=v_\pi(\Psi_D),                       \tag{2.2}
\]

write the `i`-th row of `X` as `x_i` and the `i`-th column of `Y` as
`y_i`, and set

\[
 \xi_i=\min_jv_\pi((x_i)_j),\qquad
 \eta_i=\min_jv_\pi((y_i)_j).                          \tag{2.3}
\]

The Schur correction over the fraction field is

\[
 T=YC^{-1}X=\sum_i\pi^{-\alpha_i}y_ix_i.               \tag{2.4}
\]

Termwise integrality follows from

\[
                         \xi_i+\eta_i\geq\alpha_i       \tag{2.5}
\]

for every `i`.  This condition is sufficient, not necessary: distinct
rank-one terms in (2.4) may cancel their denominators.  The exact condition
is simply the four finite congruences saying that every entry of the sum in
(2.4) lies in `O`.

If one starts before Note 1447, a diagonal model of a marked `V_D`
saturation would require an actual compatible factorization with integers

\[
 b_i=u_i+\alpha_i+w_i,qquad
 \sum_i(u_i+w_i)=v_\pi(V_D).                            \tag{2.6}
\]

Writing `P=diag(pi^{u_i})` and `R=diag(pi^{w_i})`, such an independently
proved factorization `M_D=P C R` would turn the full bordered matrix into

\[
 \begin{pmatrix}P&0\\0&I_2\end{pmatrix}
 \begin{pmatrix}C&P^{-1}X\\YR^{-1}&Q_c\end{pmatrix}
 \begin{pmatrix}R&0\\0&I_2\end{pmatrix}.             \tag{2.7}
\]

The determinant equality alone does not supply this simultaneous diagonal
Smith splitting.  If the displayed factorization has independently been
constructed, the border descends through it only if

\[
 P^{-1}X\in\operatorname {Mat}_{N,2}(O),
 \qquad YR^{-1}\in\operatorname {Mat}_{2,N}(O).         \tag{2.8}
\]

For the canonical `C_D` these costs have already been paid by construction;
one must not subtract `v_pi(V_D)` a second time.  Formula (2.8) is the
precise pre-saturation lattice test that the scalar colon ideal alone did
not provide.

## 3. The exact bordered Jacobi formula

For the `2 x 2` border, Schur expansion and Cauchy--Binet give the integral
identity

\[
\boxed{\begin{aligned}
 \det\mathcal M={}&\pi^A\det Q_c\\
 &-\sum_i\pi^{A-\alpha_i}
       x_i\operatorname {adj}(Q_c)y_i\\
 &+\sum_{i<j}\pi^{A-\alpha_i-\alpha_j}
       \det(y_i,y_j)\det\binom{x_i}{x_j}.
\end{aligned}}                                             \tag{3.1}
\]

All displayed exponents are nonnegative whenever the corresponding term
exists.  For the Yoneda block,

\[
 \operatorname {adj}(Q_c)=
 \begin{pmatrix}p&c\\0&\mu\end{pmatrix}.               \tag{3.2}
\]

Formula (3.1) is preferable to treating `YC^{-1}X` as an integral matrix:
it remains an identity even when the Schur correction has denominators.

Define the cross term

\[
 R_{X,Y,Q}=\det\mathcal M-\pi^A\det Q_c.                \tag{3.3}
\]

For a requested precision `L`, the **exact Jacobi isolation condition** is

\[
                         R_{X,Y,Q}\equiv0\pmod {\pi^L}. \tag{3.4}
\]

A cancellation-free sufficient version is the finite list

\[
 A-\alpha_i+v_\pi(x_i\operatorname {adj}(Q_c)y_i)\geq L
                                                               \tag{3.5}
\]

for every `i`, and

\[
 A-\alpha_i-\alpha_j
 +v_\pi\!\left(\det(y_i,y_j)\right)
 +v_\pi\!\left(\det\binom{x_i}{x_j}\right)\geq L       \tag{3.6}
\]

for every `i<j`.  These inequalities display exactly where row/column
lattice indices can pay for isolation.

If (3.4) holds and `v_pi(det M)>=L`, then

\[
                         A+v_\pi(\det Q_c)\geq L.        \tag{3.7}
\]

In particular, when `det Q_c` is a unit, the bordered divisibility transfers
to `Psi_D` through level `L`.  For the actual theta block
`v_pi(det Q_c)=v_pi(p mu)`, that already-known local length must first be
subtracted.  Without (3.4), (3.7) is false.

## 4. Smith interlacing gives no reverse transfer

Let

\[
 \gamma_1\leq\cdots\leq\gamma_{N+2}                       \tag{4.1}
\]

be the Smith exponents of `M`.  Every `k x k` minor of `C_D` is also a
minor of `M`.  Hence the determinantal ideals satisfy

\[
 I_k(\mathcal M)\supseteq I_k(C_D),
 \qquad
 \boxed{\sum_{r=1}^k\gamma_r
       \leq\sum_{r=1}^k\alpha_r\quad(1\leq k\leq N).}   \tag{4.2}
\]

Thus adding the two border rows and columns can make the early Smith layers
smaller.  A large value of `v_pi(det M)=sum gamma_r` may be concentrated in
the last one or two invariant factors and gives no lower bound for
`sum alpha_i`.  This is the Smith-theoretic reason that a theta valuation on
the bordered determinant is not automatically a valuation of `Psi_D`.

To transfer individual residual Smith layers one needs, for every relevant
`k`, congruence isolation of the old `k`-minor ideal, not only the top
determinant congruence (3.4).

## 5. Extra Schur valuation is not locally paid by `X,Y`

There is a uniform counterexample using the actual `C_D`.  Its first
remainder column is `e_1`, because the selected degree zero polynomial is
`1`.  Fix `r,s>=1` and `H>=1`, and put

\[
 a_H=\pi^s(1-\pi^H),
 \quad X=(a_He_1,0),
 \quad Y=\binom{e_1^t}{0},
 \quad Q_c=\begin{pmatrix}\pi^s&-1\\0&\pi^r\end{pmatrix}.
                                                               \tag{5.1}
\]

Then

\[
 YC_D^{-1}X=\begin{pmatrix}a_H&0\\0&0\end{pmatrix},
 \qquad
 Q_c-YC_D^{-1}X=
 \begin{pmatrix}\pi^{s+H}&-1\\0&\pi^r\end{pmatrix}.    \tag{5.2}
\]

Consequently

\[
 \boxed{v_\pi(\det\mathcal M)=
 v_\pi(\Psi_D)+r+s+H.}                                  \tag{5.3}
\]

The content of the nonzero column of `X` is always `s`, the content of `Y`
is zero, and `c=1` is primitive; none grows with `H`.  Hence the additional
`H` is not forced to appear in a local Smith index of `X` or `Y`.

What grows is the precision of the coefficient identity

\[
                         \pi^s-a_H=\pi^{s+H}.           \tag{5.4}
\]

For integral global representatives, producing `1-pi^H` normally has
archimedean height of order `H log|pi|`; the product formula can therefore
repay the local cancellation.  But that is a separate global height
theorem.  Integrality of the bordered matrix, or primitivity of its Yoneda
entry, does not prove a positive gain.

## 6. A finite acceptance test for a proposed theta border

At each prime, a proposed pair `X_D,Y_D` and Yoneda block `Q_c` may be
accepted into the factorial-Schur ledger only after the following finite
checks.

1. Work directly with the canonical `C_D`, or prove the descent conditions
   (2.6)--(2.8) before removing `V_D`.
2. Compute the Smith exponents `alpha_i` of `C_D` and the Jacobi expansion
   (3.1).
3. For the claimed transfer level `L`, verify the exact congruence (3.4),
   or the robust termwise bounds (3.5)--(3.6).
4. Subtract `v_pi(p mu)` from (3.7); it belongs to the old local block, not
   to `Psi_D`.
5. Bound the global height of every cancellation used in (3.4).  A local
   congruence of growing precision is not free.
6. If the claim concerns more than the determinant, verify the analogous
   isolation for every determinantal ideal required by (4.2).

This is an exact finite interface.  It leaves open the possibility of a
theta construction satisfying the isolation conditions with low global
height, but it rules out reading a raw bordered determinant valuation as
new factorial-Schur divisibility.

`tools/check-note1449-bordered-factorial-schur.py` constructs the canonical
remainder matrices through small `D`, verifies `|det C_D|=Psi_D`, checks the
Jacobi formula against direct bordered determinants, tests Smith
interlacing, and realizes (5.1)--(5.3) for several arbitrarily increasing
values of `H` while the local contents of `X,Y` remain fixed.
