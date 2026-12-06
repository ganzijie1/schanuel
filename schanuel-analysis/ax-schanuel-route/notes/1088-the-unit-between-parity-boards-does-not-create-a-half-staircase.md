# The unit between parity boards does not create a half-staircase

Status: the proposed deduction of the weighted half-staircase from
`B_(D-1,0)=(1+x)B_(D,0)` is false under the literal finite-source
truncation.  Multiplication by `1+x=1+tw` remains invertible at every finite
source wall, so its cokernel is zero.  The smallest counterexample occurs at
distance `n=1`, where the claimed `H_1` has one cell but the unit coupling
has no residue.  A half-staircase can arise only after retaining the global
deficit factors and specifying the lower-row quotient; the exact shifted
identity which must replace the unit argument is displayed below.

## 1. The chain normal form

Notes 1086--1087 prove that, for either `d=D-1,D`, the chain-difference
space through distance `n` is

\[
 \mathcal V_{d,n}=B_{d,0}
 \operatorname {span}
 \{Z^jQ^k:k\ge1, j\ge0, j+k\le n\}.          \tag{1}
\]

They also prove

\[
 B_{D-1,0}=(1+x)B_{D,0},qquad x=tw.           \tag{2}
\]

The monomials in (1) are independent because `(Z,Q)` are formal
coordinates.  The question is whether (2), after a finite source
truncation, leaves the standard monomials of

\[
 A(-1),qquad A=k[z,w],quad\deg z=1, \deg w=2. \tag{3}
\]

It does not.

## 2. A filtered unit stays a unit at a finite wall

Let `W>=1` and truncate source degree by

\[
 \mathcal R_W=k[w][[t]]/(t^W).                 \tag{4}
\]

Then

\[
 (1+tw)^{-1}=\sum_{h=0}^{W-1}(-tw)^h
 \quad\hbox{in }\mathcal R_W.                  \tag{5}
\]

Hence multiplication by `1+x` is an automorphism of every finite source
wall.  In source-node coordinates `0,...,W-1`, its matrix is the lower
bidiagonal matrix

\[
 U_W=
 \begin{pmatrix}
 1&0&0&\cdots&0\\
 w&1&0&\cdots&0\\
 0&w&1&\ddots&\vdots\\
 \vdots&\ddots&\ddots&\ddots&0\\
 0&\cdots&0&w&1
 \end{pmatrix},qquad\det U_W=1.               \tag{6}
\]

This remains true for any Ferrers subspace stable under increasing source
degree and then truncating at `W`: the matrix is triangular with diagonal
one.  Therefore the map

\[
 B_{D,0}F\longmapsto B_{D-1,0}F=(1+x)B_{D,0}F \tag{7}
\]

has zero kernel and zero cokernel whenever the two boards use the same
source window.  No endpoint residue is produced by (2).

## 3. Minimal explicit counterexample

At distance `n=1`, (1) consists of one monomial on each board:

\[
 \mathcal V_{D,1}=kB_{D,0}Q,qquad
 \mathcal V_{D-1,1}=kB_{D-1,0}Q.               \tag{8}
\]

Since

\[
 Q(tw,tw^2)=-{t\over2}w(1+w)+O(t^2),           \tag{9}
\]

the wall retaining source order at most one gives

\[
 (1+x)Q\equiv Q\pmod {t^2}.                   \tag{10}
\]

Thus (7) identifies the two one-dimensional boards exactly and leaves
zero-dimensional residue.  But

\[
 \mathcal H_1=\{(1,0)\},qquad|\mathcal H_1|=1. \tag{11}
\]

Equations (10)--(11) are the smallest counterexample to the statement that
the unit relation itself leaves `H_n`.  More generally, (5) shows the same
failure for every `n`.

## 4. The missing shifted geometry

The actual chain endpoints include the global factors suppressed in (1).
Write

\[
 E_{m,j,k}=t^mw^{D-1}B_{D-1,0}Z^jQ^k,
 \qquad
 O_{m,j,k}=t^mw^DB_{D,0}Z^jQ^k.                \tag{12}
\]

Restoring these factors turns (2) into the exact identity

\[
 \boxed{
 E_{m,j,k}=w^{-1}O_{m,j,k}+O_{m+1,j,k}.}       \tag{13}
\]

Here `w^(-1)` is not a scalar operation on a fixed deficit board: it moves
the odd top-deficit row `D` to the even row `D-1`.  The second term moves
one step toward the finite source wall.  Thus (13), unlike (2), couples a
deficit shift and a source shift.

Consequently a nonzero parity residue can only be created after applying
the actual lower-row quotient to the first term in (13) and the finite
source cutoff to the second.  Neither operation is encoded by the
unweighted spaces (1).  In particular, one must know exactly when

\[
 [w^{-1}O_{m,j,k}]
\]

is zero, already pivoted, or independent in that quotient.  Different
answers give respectively a source-shift cokernel, no cokernel, or an
additional board.

## 5. What would be sufficient for `H_n`

To prove the desired half-staircase, the next lemma must be stated on the
classes (12), not on the units `B_(d,0)` alone.  A sufficient precise form
is:

> In the lower-row quotient, order the classes by total endpoint distance.
> The relations (13) have distinct pivots except at distances
> `i-1-2j`, with `0<=2j<i`; those unmatched classes are nonzero and form a
> basis.

This would leave exactly

\[
 z^{i-1-2j}w^j,qquad0\le2j<i,                 \tag{14}
\]

and hence `H_n`.  But (14) is an additional assertion about the lower-row
quotient.  It does not follow from (1)--(2), the formal independence of
`Z^jQ^k`, or finite source truncation.

The correction is therefore structural: Note 1087 proves the two free
triangular chain spaces, but its sentence that the unit (2) leaves endpoint
residues at a finite wall must be replaced by the shifted relation (13) and
an explicit quotient-pivot calculation.  Until that calculation is given,
the weighted half-staircase remains open.

## 6. Verification

Run

```text
python tools/check-parity-unit-wall-obstruction.py
```

The checker constructs (6) and its explicit inverse through width twenty.
The determinant and inverse formulas are uniform in the width; the finite
run guards the orientation of the source shift.
