# The clean FACE-2 prefix has at most one row break

## 1. Exact length of the prefix

For a clean critical pair,

\[
 1\le s\le2L-2,
 \qquad
 b=\left\lceil{2s-L+2\over2}\right\rceil
   =s-\left\lfloor{L-2\over2}\right\rfloor.     \tag{1.1}
\]

The FACE-2 Ferrers board is ordered by increasing `v` and, within a
fixed row, decreasing `u`:

\[
 (u,v)=(2L,v),(2L-1,v),\ldots,(L+2v,v).         \tag{1.2}
\]

Its row lengths are

\[
                         d_v=L-2v+1.             \tag{1.3}
\]

In particular the first row has length `d_0=L+1`.

## 2. No clean page reaches the third row

Using the upper clean-page bound in (1.1),

\[
 b\le
 \left\lceil{3L-2\over2}\right\rceil.           \tag{2.1}
\]

Hence, after a complete first row, the possible excess is

\[
 r=(b-L-1)_+
 \le\left\lfloor{L-3\over2}\right\rfloor<L-1=d_1. \tag{2.2}
\]

Therefore the actual candidate prefix has exactly one of the following
two forms:

\[
 \begin{aligned}
 b\le L+1:quad&
 (2L,0),(2L-1,0),\ldots,(2L-b+1,0);             \tag{2.3}\\
 b>L+1:quad&
 (2L,0),\ldots,(L,0),
 (2L,1),\ldots,(2L-r+1,1).                      \tag{2.4}
 \end{aligned}
\]

No `v>=2` candidate can occur on a clean page.

## 3. Flag coordinates inside each row

Put

\[
                         c=2L-u.                 \tag{3.1}
\]

Within each row (1.2), the candidate order is precisely
`c=0,1,...,d_v-1`.  Thus every partial row is an **initial** flag, never
an arbitrary selected-column flag.  The warning in Note 1308 about
vanishing arbitrary flags is therefore compatible with the actual
Ferrers order.

For the minus/symmetric fold, a complete row has the coordinate count of
one symmetric column,

\[
                         c=0,\ldots,d_v-1.        \tag{3.2}
\]

For the plus/skew fold the same count is the coordinate count below one
skew column of size `d_v+1`.  This is the same one-index displacement
already present between the rank-one and rank-two frames in FACE-1.

## 4. The exact remaining assembly lemma

Notes 1308--1309 prove that every initial terminal flag required by a
single partial row is nonzero.  By (2.3)--(2.4), the only new case not
already covered by a single flag is:

> eliminate the complete `v=0` row and prove that the Schur transfer on
> the first `r` coordinates of `v=1` is, up to unit triangular boundary
> shears and fixed signs, the leading `r x r` depth-two terminal flag.

This is a two-row peeling identity, not a theorem about arbitrary
Ferrers shapes.  Once it is established, its two diagonal factors have
orders `L+1` and `r`; both are nonzero by Note 1309.  The exceptional
`k=-1` unit has already been separated in Note 1307.

The even- and odd-`L` excess inequalities in (2.2) are independently
checked over the integers in `lean_checks/Face2ChristoffelCheck.lean`.
