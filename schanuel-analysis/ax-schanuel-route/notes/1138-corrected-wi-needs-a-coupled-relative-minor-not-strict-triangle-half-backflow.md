# Corrected `WI` needs a coupled relative minor, not strict triangle/half backflow

## 1. Correcting the page-one endpoint

The literal formulation of `WI(s,n)` in Note 1089 uses the formal domain

\[
T_n\oplus W_n,qquad
\dim(T_n/T_{n-1})=n,quad
\dim(W_n/W_{n-1})=\lceil n/2\rceil.              \tag{1}
\]

At `(s,n)=(1,1)`, however, the actual current row range contains only the
half coordinate `(J,2)`.  The formal triangle coordinate `(J,3)` is absent
from the residual shell.  The actual shell therefore has dimension one,
not two.

Let `E_(s,n)` denote restriction of the formal wall family to the actual
old/current row set, followed by the endpoint relations already present
before the old-image quotient.  The corrected statement is:

> **Corrected wall injection `CWI(s,n)`.**  The induced map
>
> \[
> (T_n\oplus W_n)/\ker E_{s,n}
> \longrightarrow K_n                                      \tag{2}
> \]
>
> obtained after quotienting by the actual image of all lower and old rows
> is injective.

For every audited `s>=2`, `n<=s`, the endpoint kernel in (2) is zero.  For
`(s,n)=(1,1)` it is the one-dimensional triangle endpoint, leaving only
the half coordinate `(J,2)`.  This formulation incorporates the known
exception without pretending that a missing current row is an algebraic
relation in the unrestricted `Q,Z,P,rho` module.

## 2. The actual relative matrix

For level `m=s-n`, let `Q_(s,n)` be a row basis of

\[
K_m/K_{m+1}
\]

in boundary coordinates, and let

\[
\Delta_m=C_{m+1}-C_m                                  \tag{3}
\]

be the normalized boundary jump in source coordinates.  The honest
relative-image matrix is

\[
S_{s,n}=Q_{s,n}\Delta_m.                              \tag{4}
\]

Normalize the rows of `Q_(s,n)` on the Ferrers coordinates

\[
(J-j,n+2-j),\quad0\le j<n,                            \tag{5}
\]

followed by

\[
(J-(n-1)-b,2+b),\quad0\le b<\lceil n/2\rceil.        \tag{6}
\]

The columns used by the existing jet realization are ordered with the
first `n` representing the `B_(d,0)Z^jQ^k` triangle and the last
`ceil(n/2)` representing the `Q^aP^brho` half family.  This produces a
square relative minor of order `n+ceil(n/2)`.

The source labels are a chosen jet chart for the two formal families, not
literal monomial names.  Establishing a canonical all-page identification
between every jet column and a particular formal monomial remains part of
the symbolic `CWI` theorem.

## 3. What is triangular

For `s=2`, both distances are block upper triangular in the order
triangle/half.  Modulo `1000003`, the matrices are

\[
n=1:\quad
\begin{pmatrix}516519&895241\\0&758261\end{pmatrix},           \tag{7}
\]

and

\[
n=2:\quad
\begin{pmatrix}
739371&985828&0\\
507089&0&0\\
0&0&753546
\end{pmatrix}.                                                \tag{8}
\]

Their determinants factor as triangle determinant times half determinant:

\[
38494=516519\cdot758261,qquad
258104=965014\cdot753546                              \tag{9}
\]

in the displayed field.  The same zero pattern and nonvanishing hold
modulo `1000033`.  Page `s=3,n=1` is triangular as well.

## 4. Minimal failure of strict family filtration

The hoped-for general inequality was that old-row correction always moves
strictly upward from the triangle family into the half family.  In matrix
language this would force the lower-left block `C` to vanish.

It first fails at

\[
\boxed{(s,n)=(3,2).}                                      \tag{10}
\]

Modulo `1000003`, the actual relative minor is

\[
\begin{pmatrix}
551223&585520&816262\\
632521&414483&183741\\
0&816262&0
\end{pmatrix}.                                             \tag{11}
\]

The first two rows and columns are the triangle part; the last row and
column are the half part.  Thus

\[
\operatorname {rank}C=1,qquad D=0.                         \tag{12}
\]

Concretely, the half row `(J-1,2)` receives a nonzero contribution from
the triangle jet column `(u,a,r,v)=(1,1,0,0)`, while its direct half entry
vanishes.  This persists modulo `1000033`, so it is not a one-prime
accident.

Nevertheless the full determinant is nonzero.  Since the triangle block
`A` is invertible at this distance,

\[
\det S=\det A\det(D-CA^{-1}B),                         \tag{13}
\]

and modulo `1000003` the factors are

\[
292432\cdot312452=689154.                              \tag{14}
\]

Modulo `1000033` they are

\[
690702\cdot198443=454006.                              \tag{15}
\]

Thus the half pivot is created by the coupled Schur term, not by a
separate half diagonal.

At `s=3,n=3` even the triangle diagonal block in this ordering has rank
one rather than three, although the complete `5 by 5` relative determinant
is nonzero over both primes.  Hence no inequality asserting strict
triangle/half backflow in the present filtration can prove general `CWI`.

## 5. Revised remaining theorem

The finite results support the following target:

1. realize the formal families `B_(d,0)Z^jQ^k` and `Q^aP^brho` in the
   actual finite source quotient;
2. identify the coupled Ferrers minor (4)--(6), allowing both off-diagonal
   blocks;
3. prove its full determinant nonzero by a coupled Hermite/Ferrers or Schur
   determinant formula;
4. prove that its endpoint kernel is exactly the page-one correction in
   Section 1 and no larger.

The determinant cannot in general be split into independent triangle and
half determinants.  The minimal counterexample (11) shows that the coupled
Schur complement is essential, not an artifact of an inconvenient proof.

## 6. Verification

Run

```text
python tools/check-corrected-wi-relative-blocks.py
```

The checker constructs the actual quotient `Q`, normalized jump `Delta`,
Ferrers row coordinates, and jet-family columns directly from the existing
boundary definitions.  It verifies full rank over two primes, emits every
minor and determinant factor, and locates the first failure of strict
family filtration.
