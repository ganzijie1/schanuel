# The inverse packets do not form a finite lower Toeplitz pivot board

## 1. The proposed lift is false

Notes 1134--1135 prove unit associated-graded packet minors for the
codimension-two block `D`.  It is tempting to use the same source-layer
packets as successive pivot columns of the finite lower matrix

\[
 \mathcal T_B(D)_{(q,d),(u,c)}
 =[t^{q-u}w^d]g_c(t,w),
 \qquad 0\le q,u<B,\quad d\ge2.                         \tag{1}
\]

That lift already fails on the smallest page `s=1`.  The failure is caused
exactly by the finite radial cutoff `q<B`: the missing packet pivot occurs
at `q=B`, the first wall row.  Therefore the packet filtration is a
lower-kernel/wall filtration, not a lower-image pivot filtration.

## 2. Exact source and row filtrations on page one

For `s=1`,

\[
 B=5,\qquad R-2=6.
\]

The nested chart packets through the plateau are

\[
 J_1=\{C_1\},
\]

\[
 J_2=J_1\sqcup\{C_2,C_3\},
\]

\[
 J_3=J_2\sqcup\{C_4,C_5,C_6\},                         \tag{2}
\]

where

\[
\begin{array}{c|c}
C_1&(u;a,r,v)=(1;1,1,0)\\
C_2&(2;2,0,0)\\
C_3&(2;2,1,0)\\
C_4&(3;3,0,0)\\
C_5&(3;0,0,1)\\
C_6&(3;1,0,1).
\end{array}                                              \tag{3}
\]

These are respectively the square packet, `T_1`, and `T_2` of Note 1135.
On the lower rows, the first four columns have support only on

\[
 (q,d)=(2,2),(3,3),(4,4),                                \tag{4}
\]

and their exact coefficient columns on these rows are

\[
 C_1=\begin{pmatrix}2\\-1\\1\end{pmatrix},\quad
 C_2=\begin{pmatrix}1\\-2\\3\end{pmatrix},\quad
 C_3=\begin{pmatrix}0\\2\\-3\end{pmatrix},\quad
 C_4=\begin{pmatrix}0\\1\\-3\end{pmatrix}.            \tag{5}
\]

The first three form the unit minor

\[
 \det\begin{pmatrix}
 2&1&0\\-1&-2&2\\1&3&-3
 \end{pmatrix}=-1.                                      \tag{6}
\]

Thus the square and `T_1` stages do lift on this page.  At `T_2`, however,

\[
 \boxed{3C_1-6C_2-4C_3-C_4=0
 \quad\text{in }\mathcal T_5(D).}                       \tag{7}
\]

Columns `C_5,C_6` pivot independently on `(4,2),(4,3)`, but `C_4` adds no
lower rank.  Consequently the exact prefix ranks are

\[
 \boxed{1,2,3,3,4,5}                                    \tag{8}
\]

as the columns of (3) are added.  A block-triangular lower pivot theorem
with diagonal packet sizes `1,2,3` would require ranks
`1,3,6`; (8) rules it out independently of any row ordering.

## 3. The missing pivot is exactly the first wall row

Let

\[
 x=3C_1-6C_2-4C_3-C_4.                                  \tag{9}
\]

If the same exact symbol is evaluated beyond the lower cutoff, then

putting `z=tw` gives the closed identity

\[
 3{z^2(2+z)\over1+z}
 -6{z^2\over(1+z)^2}
 -4{z^3(2+z)\over(1+z)^2}
 -{z^3\over(1+z)^3}
 =\boxed{-{z^5\over(1+z)^3}}.                           \tag{10}
\]

Consequently

\[
 [q=5,d=5]x=-1,                                         \tag{11}
\]

and this is its first nonzero coefficient.  The subsequent diagonal
coefficients are

\[
 -1,3,-6,10,-15,\ldots                                  \tag{12}
\]

at `(q,d)=(5,5),(6,6),...`.  Therefore (7) is not a formal power-series
relation.  It is created precisely by projection to `q<B`.

In the associated-graded packet board, `C_4=S_n` has a unit pivot.  Formula
(10) locates that pivot after restoring the finite radial degree: it lies
at `q=B`, outside the lower row set.  No permutation of lower rows can
restore it.

## 4. Correct distinction between lower and wall matrices

Equation (7) says

\[
 x\in\ker\mathcal T_B(D).                                \tag{13}
\]

Equation (11) simultaneously says

\[
 W_0(D)x\ne0.                                            \tag{14}
\]

This is exactly the behavior required of a principal-part probe: it is
invisible below the cutoff and first appears on the wall.  Hence the unit
packet theorem remains useful, but its correct role is to organize
principal parts and their wall leading terms.

It cannot be repurposed as an exact lower pivot board with the same
`I_u,J_u`.  An exact lower pivot minor must instead choose a complement to
these kernel directions (for example through a Smith/Popov basis).  Its
diagonal blocks are not the inverse packets of Notes 1134--1135, and its
determinant does not by itself settle the wall coloop condition.

This behavior is consistent with the older Rees/Schreyer description in
Note 1089.  There the finite source cutoff creates a wall residue `rho`
whose formal descendants form the weighted module
`Q[Q,P]rho`, with `deg Q=1` and `deg P=2`.  The identity above supplies a
concrete page-one representative of such a cutoff residue.  What is not
yet proved is that all finite packet-kernel directions assemble exactly
into the triangular summand plus this weighted residue module after the
old-row quotient; that statement is the wall-injection lemma `WI(s,n)`.

## 5. What remains

For the finite right-wall problem the proper next theorem is not

\[
 \text{``packet columns pivot }\mathcal T_B(D)\text{''},
\]

but rather:

1. construct a full packet-compatible basis of
   `ker T_B(D)` (dimension `F_s`), including all translates, and
2. prove that its exact wall evaluation has the required target-row
   coloop after the other wall rows are imposed.

The page-one calculation shows why these two stages must remain separate.
It also identifies the smallest obstruction; no larger page or
characteristic-dependent example is needed.

## 6. Verification

Run

```text
python tools/check-d2-finite-lower-packet-counterexample.py
```

The checker expands the exact rational symbol, verifies (6)--(10), and
locates the first omitted output (11).  It uses neither modular arithmetic
nor numerical rank.
