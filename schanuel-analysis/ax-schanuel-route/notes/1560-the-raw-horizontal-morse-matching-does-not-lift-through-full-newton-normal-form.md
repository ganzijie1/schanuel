# Note 1560. The raw horizontal Morse matching does not lift through full Newton normal form

Note 1559 isolates at most two formal horizontal critical positions in each
active source layer.  The missing comparison theorem would have to say that
all the other horizontal arrows can still be cancelled after passage to the
actual edge quotient, complete monic Newton reduction, and the high-window
projection.  This note gives the exact block criterion for such a lift and
shows that it is false in the first relevant arithmetic degree.

The counterexample is to the proposed ambient Morse comparison.  It is not a
counterexample to saturated-prefix injectivity: in the same example the
one-row saturated prefix still has full rank.

## 1. The block criterion

Let (R) be a commutative ring and let a projected differential be written

\[
             A=(A_M\;A_C):X_M\oplus X_C\longrightarrow Y.       \tag{1.1}
\]

Here (M) is the proposed set of matched, noncritical source states and
(C) is the proposed critical set.  Cancelling every state in (M) by
invertible row and column operations requires and, over a field, is
equivalent to

\[
 \boxed{A_M\text{ is a split monomorphism}.}                       \tag{1.2}
\]

Indeed, a cancellation normal form

\[
 U A V=\begin{pmatrix}I_{|M|}&B\\0&S\end{pmatrix}                 \tag{1.3}
\]

gives a left inverse of (A_M).  Conversely, a left inverse splits
(Y=\operatorname {im}A_M\oplus Y'), and elementary changes of bases give
(1.3).  Over a field this is simply

\[
                         \operatorname {rank}A_M=|M|.              \tag{1.4}
\]

Over a local ring the equivalent condition is that the maximal Fitting ideal
of (A_M) is the unit ideal.  Thus this criterion is exactly the matrix
condition needed before a Schur/Morse block on (C) can be asserted.  Merely
having unit coefficients in a different, pre-normal-form symbol does not
imply (1.2).

First-Bockstein saturation changes the selected compatible rows; it does not
change the ambient matrix (A_M).  In particular division of a forced row by
(p), followed by reduction modulo (p), cannot turn a rank-deficient
(A_M\otimes\mathbf F_p) into a split monomorphism.  A row-adapted reduction
may still work if the selected saturated row space avoids
(\ker A_M), but that is a strictly weaker and different theorem.

## 2. The faithful Newton matrix

Use the two-thirds cutoffs

\[
 h_D=\lceil D^{2/3}\rceil+1,qquad
 T_D=\tau_D-h_D.
\]

Let (H_D) be the central-Newton standard cells ((q,v)) with
(q+v\ge T_D).  The exact moving-window horizontal matrix is

\[
 A_{D,p}=\pi_{H_{D-1}}\,\operatorname {NF}_{G^{D-1}}
              \Delta_K\big|_{H_D}\pmod p.                         \tag{2.1}
\]

All denominators in the Newton transport are (D)-smooth, so (2.1) is
well-defined for every (p>D).  This uses the actual target edge scheme and
all monic relations (G_v^{D-1}), not an independently truncated derivative
on the source Ferrers shape.

Following Note 1559, call a source cell formally critical when it is

1. the lower endpoint of its retained (q)-interval; or
2. the unique possible multiple of (p) in that interval.

Let (C) be these cells and (M=H_D\setminus C).  The hoped-for comparison
is precisely that the block (A_{D,p}|_M) satisfy (1.2).

## 3. The minimal exact counterexample

For (D=4), (T_4=5), so there is no prime (4<p<T_4).  The first relevant
pair is therefore

\[
                           (D,p)=(5,7),qquad h=4,quad T=8.        \tag{3.1}
\]

The source and moving target high windows have respectively (23) and (20)
cells.  There are (8) formal critical cells and (15) formally matched
cells.  Exact reduction modulo (7) gives

\[
              \boxed{\operatorname {rank}_{\mathbf F_7}A_{5,7}|_M=14<15.}
                                                                    \tag{3.2}
\]

The kernel has the particularly small generator

\[
 2\,\pi_{H_4}\operatorname {NF}\Delta_K(K^5N^{(5)}_4)
 +\pi_{H_4}\operatorname {NF}\Delta_K(K^5N^{(5)}_5)=0\pmod7.     \tag{3.3}
\]

Both ((5,4)) and ((5,5)) are noncritical according to the raw rule.  In
the target Newton coordinates their nonzero high coefficients are

\[
\begin{array}{c|rrrr}
 & (1,4)&(2,4)&(3,4)&(4,4)\\ \hline
 (5,4)&5&3&3&5\\
 (5,5)&4&1&1&4
\end{array} \pmod7.                                                \tag{3.4}
\]

The second row is (-2) times the first.  The mechanism is the terminal
Newton fold: the source has layers (0,ldots,5), while the horizontal edge
quotient has layers (0,ldots,4).  The two distinct raw arrows in layers
four and five are merged by the monic target reduction and then become
proportional after the high projection.  Hence (1.2) fails and the advertised
raw cancellation cannot be lifted.

This is stronger than the elementary fixed-cutoff capacity obstruction.  If
one keeps the absolute cutoff (T_5-1=7) in the target rather than using the
larger moving window (H_4), only (10) target cells remain, whereas there
are (15) proposed matched columns.  The counterexample (3.2) persists even
after giving the target its own, more generous cutoff (T_4=5).

## 4. Interaction with the first Bockstein

Here

\[
 R=\left\lfloor{T-1\over D+1}\right\rfloor=1,qquad pR=7<T=8.
\]

Thus the only compatible row is divided by its forced factor (p) before
reduction modulo (p).  The exact (p^2)-calculation gives

\[
                \operatorname {rank}_{\mathbf F_7}M^{\rm sat}_{5,7}=1.
                                                                    \tag{4.1}
\]

Moreover this saturated row has coefficient zero at both cells ((5,4))
and ((5,5)).  Therefore the hidden kernel (3.3) does not destroy the
selected prefix in this example.  This cleanly separates the conclusions:

* the ambient raw matching comparison proposed after Note 1559 is false;
* first-Bockstein saturation does not repair that ambient comparison;
* saturated-prefix injectivity, and even an (O(L_D)) row-adapted
  compression, remain possible.

## 5. Corrected target

Let

\[
 \epsilon(D,p)=\dim_{\mathbf F_p}\ker(A_{D,p}|_M).                 \tag{5.1}
\]

Any valid Schur reduction must promote at least (epsilon(D,p)) additional
matched combinations to critical states.  The corrected comparison problem
is therefore not (epsilon=0), but the two-part assertion

\[
 \epsilon(D,p)=O(L_D),qquad
 |C|+\epsilon(D,p)=O(L_D),                                         \tag{5.2}
\]

together with a controlled choice of a full-rank subblock of (A_{D,p}|_M).
After that choice, one must prove that the saturated mixed prefix survives
in the resulting joint Schur complement.  At ((5,7)),
(epsilon(5,7)=1).

This formulation allows the terminal Newton folds and other non-strict
filtered connecting maps that Notes 1536--1537 require.  It also makes clear
that an (O(D^{1/3})) conclusion has not been disproved; only the direct
two-critical-states-per-layer lift has been disproved.  An all-(D) bound
for (5.1), a prime-uniform Fitting certificate for the chosen pivot block,
and nonsingularity of the final saturated-prefix Schur complement remain
open.

`tools/check-horizontal-morse-lift-obstruction.py` constructs (2.1) by the
complete rational Newton normal form, reduces it modulo (7), verifies
(3.2)--(3.4), and independently checks the (p^2)-saturated statement
(4.1).  The block lemma is all-parameter linear algebra.  The counterexample
and Bockstein calculation are exact at the minimal relevant pair; no finite
scan is being promoted to an all-(D) theorem.
