# Note 1841. Ferrers elimination closes on filtered contraction states, not on initial labels

## 1. Result

There is a natural labelled category in which the Schur--Bockstein
operation of Note 1840 is closed.  Its objects retain

1. the surviving combinations of the original Ferrers columns;
2. the Schur row functionals on the original jet rows;
3. their full (p)-adic pairing, together with its current initial form.

The transition is an exact filtered contraction.  If a unit block is
(B), the corrected surviving columns and Schur rows contain
(B^{-1}).  Omitting this contracting homotopy is fatal: the reduction
modulo (p), its kernel and cokernel, and even any fixed finite number of
initial (p)-adic pages do not determine the next nonzero page.

The smallest (p=3) Ferrers size having depth greater than one already
has three-layer depth (all shapes of size at most five are checked).
For the six-cell shape

\[
 \lambda=(3,1,1,1),                                  \tag{1.1}
\]

the local Smith profile is

\[
 (r_0,r_1,r_2,r_3)=(5,0,0,1).                       \tag{1.2}
\]

Thus two consecutive zero initial pages do not mean that the remaining
direction vanishes.  It becomes a unit only on the third Bockstein page.

## 2. The closed contraction state

Let (R=\mathbf Z_p), and let (M:X\to Y) be the original labelled
endpoint map.  A level-(s) contraction state is

\[
 \Sigma_s=(J_s,L_s,A_s),\qquad
 A_s=p^{-s}L_s M J_s.                                \tag{2.1}
\]

Here the columns of (J_s) are the surviving combinations of the
original Ferrers columns and the rows of (L_s) are the surviving
Schur functionals on the original jet rows.  All entries are in (R).
The reduction

\[
 \operatorname {in}(A_s)=A_s\bmod p                 \tag{2.2}
\]

is the current initial form, but it is a view of the state, not the
entire state.

Choose row and column splittings for which

\[
 A_s=\begin{pmatrix}B&C\\D&E\end{pmatrix},
 \qquad B\in\operatorname {GL}_r(R),                 \tag{2.3}
\]

where (r=\operatorname {rank}(A_s\bmod p)).  Define

\[
 Q_s=\binom{-B^{-1}C}{I},\qquad
 P_s=\begin{pmatrix}-DB^{-1}&I\end{pmatrix}.         \tag{2.4}
\]

Then

\[
 A_sQ_s=\binom0S,qquad P_sA_s=(0\ S),qquad
 P_sA_sQ_s=S=E-DB^{-1}C.                             \tag{2.5}
\]

Maximality of (B) gives (S\in pM(R)).  The exact update is

\[
 \boxed{
 J_{s+1}=J_sQ_s,quad L_{s+1}=P_sL_s,quad
 A_{s+1}=p^{-1}P_sA_sQ_s.}                          \tag{2.6}
\]

Equation (2.1) is preserved, so these states are closed under Ferrers
elimination.  The factors (B^{-1}C) and (DB^{-1}) are respectively
the lift correction to a surviving column and the lift correction to a
row functional.  Together they are the contracting homotopy through the
directions already declared soluble.

Changing splittings changes the displayed bases of (J_{s+1}) and
(L_{s+1}), but only by integral invertible transformations.  Hence the
next initial rank and the Smith layers remain canonical, while the
labelled combinations retain their provenance in the original endpoint
problem.

This is the smallest natural closed state in the following algebraic
sense.  Keeping (A_s) without (J_s,L_s) closes the local Smith
calculation but loses the Ferrers labels.  Keeping (J_s,L_s) only
modulo (p) loses the lift corrections in (2.4).  The triple (2.1)
keeps exactly the pairing and the two provenance maps needed to apply
(2.6) again.  This is not a claim about arbitrary encodings, since one
integer can artificially encode unlimited information.

## 3. A six-cell Ferrers direction hidden for three pages

For (1.1), use the column order

\[
 (0,0),(0,1),(0,2),(1,0),(2,0),(3,0).               \tag{3.1}
\]

The normalized endpoint matrix on rows (0,\ldots,5) is

\[
 A=\begin{pmatrix}
1&0&0&0&0&0\\
0&1&0&2&0&0\\
0&1&1&4&4&0\\
0&2&3&8&24&8\\
0&6&11&16&112&96\\
0&24&50&32&480&800
\end{pmatrix}.                                      \tag{3.2}
\]

Its upper-left (5\times5) block has determinant (80), a (3)-adic
unit.  Exact contraction gives

\[
 Q=\begin{pmatrix}0&-76/5&-88/5&38/5&3/5&1\end{pmatrix}^{t},
\quad
 P=\begin{pmatrix}0&48/5&-212/5&178/5&-52/5&1\end{pmatrix}, \tag{3.3}
\]

and

\[
 PAQ=\frac{432}{5},\qquad v_3(PAQ)=3.               \tag{3.4}
\]

After the first mandatory division the scalar states are

\[
 \frac{144}{5},\quad\frac{48}{5},\quad\frac{16}{5}, \tag{3.5}
\]

with valuations (2,1,0).  Also

\[
 \det A=6912,qquad
 \operatorname {SNF}(A)=\operatorname {diag}(1,1,1,2,8,432), \tag{3.6}
\]

which independently proves (1.2).  This example is smaller and deeper
than the rectangular example of Note 1840: it shows inside the Ferrers
family that a zero next initial form may have to be lifted repeatedly.

## 4. Kernel--cokernel initial data are not closed

The tempting update

\[
 p^{-1}(\text{left kernel})\,A_s\,(\text{right kernel}) \tag{4.1}
\]

using arbitrary lifts of the two kernels omits passage through the
resolved unit directions.  At (p=3), take

\[
 H=\begin{pmatrix}-9&-6\\-6&-1\end{pmatrix}.         \tag{4.2}
\]

Modulo (3), the bottom-right entry is the unit direction and the
displayed left and right kernel lifts select the top-left entry.  The
naive residual numerator is (-9), of valuation (2).  Exact Schur
contraction instead gives

\[
 -9-(-6)(-1)^{-1}(-6)=27,                           \tag{4.3}
\]

of valuation (3).  Indeed the Smith exponents of (H) are
((0,3)).  The missing factor of (3) is precisely the feedback term
(DB^{-1}C).  Therefore kernel, cokernel and current initial form do not
form a closed state.

## 5. No bounded collection of initial pages is sufficient

The obstruction is not repaired by remembering two, three, or any
fixed number of pages.  For every (h\ge1), compare

\[
 A_h=\begin{pmatrix}1&1\\1&1+3^h\end{pmatrix},\qquad
 A'_h=\begin{pmatrix}1&1\\1&1+3^{h+1}\end{pmatrix}. \tag{5.1}
\]

They agree modulo (3^h).  They also have identical entrywise
valuations, identical unit-support graph, and identical carry-free
labels.  Nevertheless their Smith exponents are respectively

\[
 (0,h)\quad\hbox{and}\quad(0,h+1),                  \tag{5.2}
\]

because their exact Schur complements are (3^h) and (3^{h+1}).
Consequently every proposed label which factors through a bounded
initial (3)-adic jet fails to determine all later Bockstein pages.
What is required is either the full filtered pairing in (2.1), or a
theorem special to endpoint jets that reconstructs all of its higher
coefficients from some genuinely finite combinatorial structure.

## 6. Consequence for the proof program

The local problem is now sharply separated into two statements.

* **Formal closure:** (2.6) is exact and retains Ferrers provenance.
  No further matrix-theoretic closure conjecture is needed.
* **Arithmetic noncancellation:** one must control the successive
  initial forms of the corrected pairings (p^{-s}L_sMJ_s).  Original
  column carries alone cannot do this, since (J_s) and (L_s) are
  nontrivial (p)-adic combinations.

Thus the next viable theorem must put structure on the contraction
coefficients (B^{-1}C) and (DB^{-1}), not merely match the original
Ferrers cells to derivative rows.  A block carry theorem would need to
show that these coefficients stay in a controlled divided-power class
and that the resulting initial Schur pairing does not cancel.

## 7. Reproducibility

Run

```text
python tools/check-note1841-contraction-state.py
```

The checker exhausts all smaller Ferrers shapes, verifies (3.2)--(3.6),
the exact failure (4.2)--(4.3), and the bounded-initial-jet obstruction
(5.1)--(5.2) for (1\le h\le8).
