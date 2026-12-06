# RSB is wall injection, not a consequence of the Smith ledger

Status: the proposed all-order inclusion

\[
 K_m\subseteq\{\lambda:\operatorname {supp}\lambda
                  \subseteq d<B-(m+1)\}                         \tag{1}
\]

is **not proved** by Note 1084 or by the known Smith data.  In fact Note
1084 explicitly lists the required uniform old-row support inequality as
open.  Proving (1) would prove a coordinate initial-module form of the
old-wall injection problem `WI/AWT`; silently using it would therefore be
circular.  There is no counterexample in the actual matrices through page
five, but finite agreement is not an all-order proof.

What is proved unconditionally is the all-order low-strip annihilation of
Note 1116.  For WCA one needs only a weaker quotient-support statement,
stated precisely below.

## 1. Why the requested deduction is unavailable

After source normalization the lower block is the common Toeplitz matrix
`P`, and

\[
 K_m=\{\lambda:\lambda C_m\in\operatorname {row}P\}.            \tag{2}
\]

The total Smith defect determines `dim ker P`; the maximum Smith exponent
controls the largest pole of `G(t)^{-1}`.  Neither datum determines the
coordinate initial module of (2).  The elementary pair

\[
 G_1=\begin{pmatrix}1&0\\0&t^e\end{pmatrix},\qquad
 G_2=G_1\begin{pmatrix}1&1\\0&1\end{pmatrix}                    \tag{3}
\]

has identical determinant and Smith exponents, but its finite Toeplitz
kernel has different coordinate support.  This is the obstruction already
recorded in Note 1094.  Thus neither the all-page defect formula nor even
the maximum-exponent formula can imply (1).

For the actual chart, (1) says that every old wall row with
`d>=B-(m+1)` remains coordinate-independent modulo the lower rectangle and
all lower-deficit wall rows.  This is precisely a no-backflow initial-minor
statement.  It is a strong form of the old-row support inequality in Note
1084 and of `WI(s,n)` in Note 1089.  The pointed adjugate formulation is the
relative cofactor determinant of Notes 1094 and 1097.  None of those notes
contains its all-`s` nonvanishing proof.

Consequently a proof of (1) cannot be extracted from the current rank
ledger without proving that remaining determinant.

## 2. The correct WCA support lemma is a quotient statement

Put

\[
 L_{m+1}=\{\lambda:\operatorname {supp}\lambda
                         \subseteq d<B-(m+1)\}.                  \tag{4}
\]

The full inclusion (1) is stronger than WCA needs.  It suffices that every
class of the shell have a low-strip representative:

> **Quotient residual support `QRSB(s,m)`.**
> \[
> \boxed{K_m=K_{m+1}+(K_m\cap L_{m+1}).}                        \tag{5}
> \]

Indeed, choose `lambda_0 in K_m cap L_(m+1)` representing a class in
`K_m/K_(m+1)`.  Note 1116 proves rowwise, for every page,

\[
 \lambda_0\Gamma_mQ_m^{-1}=0,
 \qquad
 \lambda_0\Gamma_{m+1}Q_{m+1}^{-1}=0.                         \tag{6}
\]

Hence its window-commutator page jump is zero.  Since the page-jump map is
defined on the quotient, this proves WCA for the class.  Therefore

\[
 \boxed{QRSB(s,m)\Longrightarrow WCA(s,n),\qquad n=s-m.}       \tag{7}
\]

Equation (5), rather than (1), is the minimal noncircular support target.
It permits high-deficit tails in `K_(m+1)` and asks only that the new shell
directions admit low representatives.

An even more intrinsic exact condition is

\[
 K_m\subseteq K_{m+1}+\ker(\Delta\Gamma_m),                    \tag{8}
\]

but (8) is just WCA written before taking the quotient.  QRSB is useful
because the kernel membership in (6) is proved by the elementary degree
strip, with no determinant.

## 3. What the actual page-five computation says

The page-five extraction is now complete modulo `1000003`.  At
`(s,n)=(5,5)`,

\[
 \operatorname {supp}_d K_0=\{2,3,4,5,6,7,8,9\},              \tag{9}
\]

while

\[
 B-(m+1)=41-1=40.                                             \tag{10}
\]

Thus the strong RSB inclusion holds with a margin of thirty-one deficits.
The shell has rank eight and source pivots

\[
 (1,4,0,0),(1,3,0,0),(1,2,0,0),(1,1,0,0),
 (1,1,0,1),(1,0,0,1),(1,1,0,2),(1,0,0,2).                    \tag{11}
\]

All four levelwise kernel/commutator pairings have rank zero.  Together
with pages two through four, the observed formula is

\[
 \operatorname {supp}_dK_m=
 \{2,\ldots,n+\lceil n/2\rceil+1\}.                           \tag{12}
\]

Equations (9)--(12) are exact finite-field certificates, not a proof for
arbitrary `s`.

## 4. The all-order part formalized in Lean

`lean_checks/WindowCommutatorStripCheck.lean` formalizes the arithmetic
core used in (6):

1. a chart monomial has `d-k=a+ell>=0`;
2. a path crossing the moving window has `k=q-j-h>=B-m`;
3. hence a crossing coefficient is zero if `d<B-m`;
4. `d<B-(m+1)` lies in the zero strips for both consecutive levels.

It compiles with

```text
cd lean_checks
lake env lean WindowCommutatorStripCheck.lean
```

This formalization deliberately does not postulate RSB or QRSB.  Those are
linear-algebraic initial-module statements, not consequences of the
arithmetic inequalities checked by Lean.

## 5. Correct proof ledger

The current rigorous chain is

\[
 \text{coefficient slope}
 \Longrightarrow\text{low-strip commutator zero}
 \Longrightarrow(QRSB\Longrightarrow WCA)
 \Longrightarrow\text{endpoint-only JNB reduction}.           \tag{13}
\]

The first implication is an all-order theorem.  The second is the quotient
argument (5)--(7).  The remaining unproved step is QRSB, or alternatively
the direct kernel inclusion (8).  Proving the stronger RSB statement (1)
would also close it, but currently amounts to solving the old-wall
no-backflow determinant rather than to a routine consequence of Note 1084.
