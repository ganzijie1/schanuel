# The rim cascade is a prefix with one odd boundary cell

## 1. Fixed-weight form of the cascade

Put `D=2s+1` and fix a label weight

\[
 m=d-q,\qquad 2\le m\le D.
\]

Write

\[
 Q_m=D-m.                                      \tag{1}
\]

The top rim of Note 1111 is the row

\[
 H_{Q_m,D}.
\]

Parameterize every lower rim by its depth `j`, so that

\[
 d=D-j,\qquad q=Q_m-j.                        \tag{2}
\]

The ordinary-rim inequalities of Note 1111 are

\[
 1\le j\le Q_m,
 \qquad m\ge s+1+\left\lceil{j\over2}\right\rceil. \tag{3}
\]

Since all quantities are integral, (3) is equivalent to

\[
 1\le j\le
 A_m:=\min\{D-m,\,2(m-s-1)\},                 \tag{4}
\]

provided `m>=s+2`; if `m<=s+1`, there is no ordinary lower rim.  Including
the top rim as `j=0`, the ordinary rows at weight `m` are exactly the
consecutive prefix

\[
 \boxed{
 H_{Q_m-j,D-j},\qquad 0\le j\le A_m.}         \tag{5}
\]

There are no holes inside (5).

## 2. Exact location of the odd boundary

An odd level has `j=2h-1`.  The boundary row of Note 1111 has weight and
row index

\[
 m=s+h,
 \qquad q=Q_m-(2h-1)=s+2-3h.                 \tag{6}
\]

It exists precisely when

\[
 1\le h\le\left\lfloor{s+1\over3}\right\rfloor. \tag{7}
\]

For every `h` in (7), equation (4) gives

\[
 A_{s+h}=2h-2.                                \tag{8}
\]

Indeed `Q_(s+h)=s+1-h`, and (7) implies
`s+1-h>=2h`, so the second entry in the minimum (4) is the smaller one.
Consequently the boundary difference

\[
 Y_q=H_{q-1,D-2h}-qH_{q,D-(2h-1)}            \tag{9}
\]

occupies exactly the next cell

\[
 \boxed{j=A_{s+h}+1=2h-1}                    \tag{10}
\]

after the ordinary prefix (5).  Thus the odd rows are neither arbitrary
corrections nor hidden interior holes: each is the unique boundary cell
immediately following its fixed-weight ordinary prefix.

## 3. Match with the activation packet

At fixed weight `m`, Notes 1118--1119 filter the source columns by their
activation index `nu_m`.  Every ordinary row in (5) has

\[
 q=Q_m-j,
\]

and the next odd cell (9) has the same `q` as the missing ordinary row at
depth `j=A_m+1`.  Formula (14) of Note 1119 says that replacing that missing
ordinary row by `Y_q` multiplies its complete new associated-graded packet
by `-q`, which is nonzero because (7) is exactly the condition `q>=1`.

Therefore the actual cascade is filtration-complete on its retained Ferrers
shape:

* ordinary depths form the full prefix `0,...,A_m`;
* when the shape extends one further odd cell, `Y_q` supplies the same full
  `(u,a,r,v)` activation packet as the missing ordinary row;
* there is no internal activation omission for top/apex rows to repair.

This proves the requested all-`s` floor/ceiling matching between the explicit
rim formulas and the complete source packet.

## 4. What the top rim and apex do

The top rim is exactly the depth-zero seed of every fixed-weight prefix.
At the extreme weight `m=D`, one has `Q_D=0`; Note 1115 proves that this seed
already belongs to the intermediate band:

\[
 H_{0,D}=-D^{-1}H_{1,D+1}.
\]

For `m<D`, however, the intermediate rows of the **same** weight begin at

\[
 d>D\quad\Longleftrightarrow\quad q>D-m=Q_m. \tag{11}
\]

They are a high-`q` suffix, whereas (5) is the adjacent low-`q` prefix.
Direct same-weight modular tests through `s=5` show that only the apex seed
is absorbed without other weights.  Hence (5)--(10) close the Ferrers
combinatorics but do not by themselves prove containment in `row(E_s)`:
the remaining identity must be the cross-weight three-channel elimination,
not a separate fixed-weight recurrence.

This distinction prevents a false conclusion.  The activation packet proves
that the selected ordinary/odd rows have exactly the right local pivots; it
does not identify a low-`q` prefix with the disjoint high-`q` suffix in
(11).  The apex identity supplies only the terminal base case `m=D`.

## 5. Remaining containment lemma

After the results above, the containment half of `RCI(s)` has one precise
form:

> **Cross-weight prefix-to-suffix lemma.**  Starting from the apex identity
> at `m=D`, the three cap-`m+1` channels in Note 1115 transport the complete
> fixed-weight prefix (5), with its optional boundary cell (9), into the
> intermediate suffixes (11) at weights `m,m+1,...,D`, without producing a
> Ferrers depth beyond (10).

All source-side leading packets and all floor/ceiling endpoints in this
lemma are now explicit.  What remains is the off-diagonal transition between
successive weights.  Proving only a same-weight suffix statement cannot
work: it is contradicted by the exact finite ranks already at `s=1` for the
weight-two top row.
