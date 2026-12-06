# Terminal global rank reduces to a top-face lex quotient

> **COUNTERUPDATE (Note 1340).**  The one-top-face reduction is valid in
> the audited widths L=3,4 but is false uniformly.  At L=5 the non-top
> restriction has a three-dimensional kernel.  Moving its final three
> deficient cells from face (5,4) into the top prefix restores full rank.
> TFLQ below is therefore retained as the L=3,4 profile, not an all-L target.

## 1. Dimensions

Let

\[
 B=2L+1,\qquad C_L=(L+1)^2B^2,
 \qquad G_L=C_L-\Delta_L                         \tag{1.1}
\]

be the full source size and the terminal central-row count.  Remove the top
amplitude face

\[
                         (i,j)=(L,L).              \tag{1.2}
\]

The remaining number of columns is (C_L-B^2).  If those columns are
independent, their row cokernel has dimension

\[
 K_L=G_L-(C_L-B^2)=B^2-\Delta_L.                 \tag{1.3}
\]

Writing (L=4m+r), the proved surplus formula gives

\[
K_L=
\begin{cases}
53m^2+14m+1,&r=0,\\
5m^2,&r=1,\\
21m^2+26m+8,&r=2,\\
37m^2+62m+26,&r=3.
\end{cases}                                      \tag{1.4}
\]

Thus the final quotient has only (O(L^2)) columns, all on one amplitude
face, rather than (O(L^4)) general columns.

## 2. Finite terminal profile

Order all non-top columns first and the top-face node columns
((u,v)\in\{0,\ldots,B-1\}^2) lexicographically afterward.  At (L=3,4)
the exact modular calculation has the following profile:

\[
\begin{array}{c|c|c|c|c}
L&B^2&\Delta_L&K_L&\operatorname {rank}(\text{non-top})\\ \hline
3&49&23&26&C_L-B^2=735\\
4&81&13&68&C_L-B^2=1944.
\end{array}                                       \tag{2.1}
\]

In both cases:

1. the non-top columns are independent;
2. a row basis for them uses every radial layer before (q=Q_L-1), and
   leaves exactly (K_L) rows on the terminal radial layer, up to one
   boundary exchange at (L=3);
3. after the non-top columns, the lexicographically first (K_L) top-face
   nodes are pivot columns; and
4. the resulting terminal Schur complement has rank (K_L).

The raw terminal top block has ranks only (19<26) and (59<68),
respectively.  Hence the non-top correction is essential: this is a genuine
multilevel lift, not a hidden triangular top block.

## 3. Exact theorem now sufficient for global rank

The L=3,4 calculation originally suggested the following three-part
statement; Note 1340 disproves it at L=5.

> **TOP-FACE LEX QUOTIENT (TFLQ, FALSE AS STATED).**  For every (L\ge3):
>
> 1. the terminal central matrix restricted to ((i,j)\ne(L,L)) has column
>    rank (C_L-B^2);
> 2. its cokernel admits a basis supported on (K_L) terminal-layer angular
>    rows, with only the bounded FACE exchanges forced by parity; and
> 3. the induced map on the lexicographically first (K_L) top-face grid
>    nodes is nonsingular.

TFLQ implies the terminal rank (G_L).  Conversely, terminal rank plus
non-top injectivity implies clause 3 for some top-face minor, so the real
strength is the explicit terminal-row and lex-node choice.

## 4. Relation to the pointed problem

The top face in (1.2) is exactly the face supporting the finite anchor
residual of Note 1330.  Therefore a filtered proof of TFLQ would serve both
the unpointed rank theorem and TOP-FACE CONFINEMENT.  Its final determinant
is the (O(L^2))-dimensional place where the rational-curve Hermite,
Stirling-lift, and Schur-sign arguments must meet.

## 5. Verification

`tools/check-terminal-top-face-lex-quotient.py` constructs the actual node
matrix, checks non-top injectivity, records the terminal row complement and
top lex pivots, and verifies that the raw top block alone is deficient.
