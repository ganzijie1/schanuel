# Note 1840. The Schur--Bockstein recurrence is exact, but endpoint shape is not closed

## 1. Result

The ``divide by (p) and try again'' sentence at the end of Note 1837
can be made exact.  After all unit directions have been split off, the
lower-right Schur complement is divisible by (p).  Dividing it by (p)
gives the next Bockstein matrix.  Repeating this operation recovers every
local Smith exponent, and carrying the affine target through the same row
operations recovers its first failed lift.

There is, however, no literal closure inside the original rectangular
endpoint Stirling family.  For the factorially normalized endpoint matrix
at

\[
 (d,T,p)=(3,14,3),                                    \tag{1.1}
\]

lexicographic unit elimination produces a first residual whose reduction
modulo (3) is

\[
 \begin{pmatrix}1&2&1\end{pmatrix}.                  \tag{1.2}
\]

The zero-th row of a standard endpoint jet has only its constant column
nonzero.  Thus (1.2) cannot be obtained from a smaller endpoint/Ferrers
jet merely by deleting rows and columns, permuting them, and multiplying
them by units.

Moreover reverse unit pivoting gives instead

\[
 \begin{pmatrix}0&2&0\end{pmatrix}.                  \tag{1.3}
\]

So an individual residual representative is not canonical.  What is
canonical is its local row-column equivalence class, hence its ranks and
Smith layers.  Allowing arbitrary invertible row and column mixing would
make ``closure'' vacuous and would erase the endpoint labels needed for a
combinatorial proof.

## 2. Exact residual recurrence

Let (R=\mathbf Z_p), and let

\[
 A^{(s)}:R^{n_s}\longrightarrow R^{m_s}              \tag{2.1}
\]

be the matrix remaining at level (s).  Put

\[
 r_s=\operatorname {rank}_{\mathbf F_p}
       (A^{(s)}\bmod p).                              \tag{2.2}
\]

Unit row and column operations put it in block form

\[
 P_sA^{(s)}Q_s=
 \begin{pmatrix}
 B_s&C_s\\ D_s&E_s
 \end{pmatrix},qquad B_s\in\operatorname {GL}_{r_s}(R). \tag{2.3}
\]

Eliminating the unit block gives

\[
 \begin{pmatrix}
 B_s&0\\0&S_s
 \end{pmatrix},qquad
 S_s=E_s-D_sB_s^{-1}C_s.                              \tag{2.4}
\]

Maximality of (r_s) says (S_s\equiv0\pmod p).  Define

\[
 A^{(s+1)}=p^{-1}S_s.                                 \tag{2.5}
\]

This is the Schur--Bockstein recurrence.  Different choices in (2.3)
give locally equivalent residuals.  In particular, if

\[
 PAQ=\operatorname {diag}(p^{e_1}u_1,\ldots,
 p^{e_m}u_m),qquad u_i\in R^\times,                  \tag{2.6}
\]

then

\[
 r_s=\#\{i:e_i=s\},qquad
 m_{s+1}=\#\{i:e_i\ge s+1\}.                         \tag{2.7}
\]

Thus the sequence of residual ranks is exactly the histogram of local
Smith exponents.  This is a theorem over every discrete valuation ring;
it is not an experimental pattern specific to endpoint jets.

## 3. Affine target recurrence

Write the transformed target as

\[
 P_sb^{(s)}=\binom{x_s}{y_s}.                         \tag{3.1}
\]

After solving the unit block, the unsolved target is

\[
 z_s=y_s-D_sB_s^{-1}x_s.                              \tag{3.2}
\]

The target survives the next lift exactly when

\[
 z_s\equiv0\pmod p.                                  \tag{3.3}
\]

If it survives, set

\[
 b^{(s+1)}=p^{-1}z_s                                 \tag{3.4}
\]

and continue with (2.5).  If (3.3) first fails at level (s), the first
failed Bockstein lift is (s+1).  This reproduces, without first forming a
full Smith form, the failures

\[
 (d,T,p,k_{\rm fail})=(4,21,3,2),quad(8,66,5,2)      \tag{3.5}
\]

for the unnormalized affine endpoint system of Note 1831.

## 4. The (p=5) cancellation becomes a one-dimensional residual

For Note 1837's cancelling minor

\[
 S=((0,0),(0,1),(1,0),(1,1)),                       \tag{4.1}
\]

the normalized (4\times4) determinant is (20).  At (p=5), the
first unit rank is three.  The residual is (1\times1) and is a unit
modulo (5).  Hence the residual-rank profile begins

\[
 (r_0,r_1)=(3,1),                                    \tag{4.2}
\]

exactly matching the Smith exponents

\[
 (0,0,0,1).                                          \tag{4.3}
\]

This is the precise matrix hidden behind the vanishing signed sum of
minimum-cost matchings: the quotient by (5) is not another matching
problem on the original leading entries; it is the Schur complement
after all unit directions have been removed.

## 5. Small endpoint audits

For normalized rectangular endpoint matrices, exact Smith computation
and residual iteration agree in the following two nontrivial (3)-adic
tests:

\[
\begin{array}{c|c|c|c}
d&T&\text{Smith exponent multiplicities}&(r_0,r_1)\\ \hline
3&14&(13,1)&(13,1)\\
5&31&(29,2)&(29,2).
\end{array}                                           \tag{5.1}
\]

The first line also gives the nonclosure comparison (1.2)--(1.3).  For
(p=5), the first cancelling (4\times4) minor gives (4.2); searches in
the larger rectangular family can have only a one-dimensional residual
at the first examples, so they do not yet test a richer shape theorem.

All identities above are checked modulo (p^K), losing one digit of
precision after every division by (p).  The checker uses (K) larger
than the displayed depth, and independently compares residual ranks with
exact integer Smith forms.

## 6. Consequence for the proof program

The correct next theorem is not

> every residual is again an endpoint matrix.

That statement is false in the natural labelled sense and meaningless
up to unrestricted local equivalence.  A useful closure theorem must
enlarge the state.  Plausible extra state consists of:

1. the surviving linear combinations of Ferrers columns;
2. the row functional created by previous Schur complements;
3. their initial forms in the divided-power filtration;
4. the affine residual target (3.4).

The proof burden is then a noncancellation theorem for this enlarged
residual category.  Carries describe only its first associated-graded
page; equations (2.5) and (3.4) specify every later page exactly.

## 7. Reproducibility

Run

```text
python tools/check-note1838-residual-bockstein-recurrence.py
```

The checker verifies the (p=5) scalar residual, both (3)-adic Smith
profiles in (5.1), the two pivot-dependent residuals (1.2)--(1.3), and
the affine failure layers (3.5).
