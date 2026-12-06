# Note 1756. The first collision jet needs only one particular Schur solve

## 1. Result

This note analyzes the high-jet convolution of Note 1749 without expanding
generic compositions.  In the node-evaluation basis it proves:

1. the complete collision-unit wedge lemma for the edge family `h=1`;
2. for `h=2`, the whole required wedge is reduced to one particular solve
   in the nonoverlap block,
   \[
    z_d=D_d^{-1}L_{d,1}A_d^{-1}e_0.                    \tag{1.1}
   \]

Here `A_d,D_d` are the constant blocks of Note 1749 and `L_(d,1)` is the
first Taylor coefficient of the lower-left block.  No bound on the whole
`D_d^{-1}` is required.

The tempting stronger statement that the overlap subspace is invariant to
first order is false: `L_(d,1)A_d^{-1}e_0` is already nonzero for `m=4`,
`d=m-2`.  Thus a right Pascal factor preserving the overlap block cannot
by itself prove the `h=2` case.

The height of all other factors in the `h=2` formula is quadratic.  Exact
packets support the same bound for (1.1), but an all-`m` formula for this
particular solve is not proved here.  Consequently the complete `h=2`
wedge remains conditional on one explicit particular-solve lemma.

## 2. Node-basis Taylor blocks

Fix `d>=0`, let `h=h_d`, and put

\[
 Q_d=V_m\Pi_d,
\]

where `V_m=(v(0),...,v(m-1))` and `Pi_d` puts the overlap nodes first as
in Note 1749.  Expand

\[
 B_d(\epsilon)=H_d(\epsilon)Q_d
 =B_0+\epsilon B_1+\epsilon^2B_2+\cdots.               \tag{2.1}
\]

The constant term is block triangular:

\[
 B_0=\begin{pmatrix}A&C\\0&D\end{pmatrix}.             \tag{2.2}
\]

For the first jet write

\[
 B_1=\begin{pmatrix}A_1&C_1\\L_1&D_1\end{pmatrix}.    \tag{2.3}
\]

All blocks in (2.1)--(2.3) are defined by exact Taylor coefficients of
the original columns `W_a`; there is no inverse or adjugate in their
definition.

Since `H_d^{-1}=Q_dB_d^{-1}`, differentiating only once gives

\[
 [\epsilon]H_d^{-1}=-Q_dB_0^{-1}B_1B_0^{-1}.          \tag{2.4}
\]

This identity is used directly; no composition expansion occurs.

## 3. The edge `h=1` is complete

Note 1745 requires, in column `ell<h`, only coefficients of orders
`n<h-ell`.  If `h=1`, this means only

\[
 H_d(0)^{-1}e_0.                                       \tag{3.1}
\]

The first column of the block inverse in Note 1749 is

\[
 B_0^{-1}e_0=\binom{A^{-1}}0.                          \tag{3.2}
\]

Here `A` is one by one.  Note 1753 proves

\[
 h(A^{-1})=O(m^2(\log(m+1)+h(b))).                     \tag{3.3}
\]

The columns of `Q_d` have height `O(m log m)`.  Equations (3.1)--(3.3)
therefore prove unconditionally

\[
 \boxed{h(H_d(0)^{-1}e_0)
 =O(m^2(\log(m+1)+h(b)))}                              \tag{3.4}
\]

for the entire endpoint family `h=1` (that is, `d=m-1`; negative `d`
follows by reflection).  The large block `D^{-1}` never appears.

## 4. Exact `h=2` formula

Now take `d=m-2`, so `h=2`.  Put

\[
 x_j=A^{-1}e_j\quad(j=0,1),\qquad
 y=L_1x_0,\qquad z=D^{-1}y.                            \tag{4.1}
\]

Block substitution into (2.4) gives the three and only three vectors
required by the wedge:

\[
 \boxed{
 \begin{aligned}
 [\epsilon^0]H_d^{-1}e_0&=Q_d\binom{x_0}{0},\\
 [\epsilon^0]H_d^{-1}e_1&=Q_d\binom{x_1}{0},\\
 [\epsilon^1]H_d^{-1}e_0&=
 Q_d\binom{-A^{-1}(A_1x_0-Cz)}{-z}.
 \end{aligned}}                                       \tag{4.2}
\]

This is an exact Schur-chain formula.  It shows why neither the whole
constant inverse nor the whole first inverse jet is relevant.

The block `A` is two by two.  Its entries, and those of `A_1,C,L_1`, are
valuation-initial wedges of the original cardinal columns.  Their
logarithmic coefficient heights are

\[
 O(m^2(\log(m+1)+h(b))).                               \tag{4.3}
\]

Inverting a fixed two by two matrix, multiplying a polynomial number of
entries, and multiplying by `Q_d` preserve (4.3).  Hence every term in
(4.2), except `z`, has the desired height.  We have proved:

> **Exact `h=2` reduction.**  The collision-unit wedge bound for `h=2`
> is equivalent, up to a quadratic height error, to
> \[
>  h(D^{-1}L_1A^{-1}e_0)
>  =O(m^2(\log(m+1)+h(b))).                             \tag{4.4}
> \]
> \]

Only a particular right-hand side is involved in (4.4).

## 5. Why a subspace-preserving Pascal factor is insufficient

If there were a factorization

\[
 B_d(\epsilon)=B_0P_d(\epsilon)
\]

whose first-order coefficient preserved the first two coordinate vectors,
then necessarily

\[
 L_1A^{-1}e_0=0.                                       \tag{5.1}
\]

Exact calculation gives, at `b=3`,

\[
\begin{array}{c|c}
m&L_1A^{-1}e_0\\ \hline
3&(0)\\
4&(-15/64,-5/64)^T,
\end{array}                                             \tag{5.2}

and it remains nonzero for larger `m`.  Thus (5.1) is false.  Low-bandwidth
left/right factors may still exist, but they must include a controlled
coupling into the nonoverlap block; (1.1) is exactly that coupling.

For `b=3`, the particular solutions through `m=6` begin

\[
\begin{array}{c|l}
m&z\\ \hline
3&(0),\\
4&(0,-1/995328),\\
5&(0,5/2972033482752,-25/330225942528),\\
6&(0,-1/17748888853923495936,
19/8874444426961747968,-13/246512345193381888).
\end{array}                                             \tag{5.3}

Their heights are consistent with (4.4).  The persistent first zero hints
at one further triangular reduction, but finite data are not a proof.

## 6. Next local lemma

The remaining `h=2` task is now sharply stated:

> **First Schur-coupling lemma.**  For `d=m-2`, the unique solution of
> \[
>  Dz=L_1A^{-1}e_0
> \]
> has `l1` height
> `O(m^2(log(m+1)+h(b)))`.

This should be attacked from the original column Taylor formula.  The
right side is not arbitrary: it is the first failure of the repeated-node
wedge to remain in the overlap quotient.  Estimating `D^{-1}` generically
would discard precisely this information and is not used here.

## 7. Exact checker

`tools/check-first-collision-jet-schur-chain.py` constructs `H_d(epsilon)`
from normalized derivative rows, changes to the node basis, verifies
(4.2), records the nonzero obstruction (5.2), and checks the particular
solutions in (5.3) for `m<=6` at `b=3`.
