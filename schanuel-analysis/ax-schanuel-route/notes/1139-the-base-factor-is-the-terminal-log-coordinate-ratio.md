# The base factor is the terminal-log coordinate ratio

## 1. Exact explanation of the observed sequence

The all-page terminal logarithm vector is

\[
 y_0=\sum_{v=1}^s {(-1)^{v+1}\over v}
 e_{B-1,0,0,v}.
\]

The already proved endpoint identity gives

\[
 Py_0=0,\qquad W_0y_0=e_{(B,2)}.                         \tag{1}
\]

On pages `s=2,3,4`, natural source-shift/packet elimination leaves the
single terminal coordinate

\[
 e_{B-1,0,0,s-1}                                       \tag{2}
\]

after every non-target wall row has been removed.  The coefficient of (2)
in `y_0` is

\[
 {(-1)^s\over s-1},                                     \tag{3}
\]

whereas its target value in (1) is `1`.  Therefore normalizing (2) to one
forces the reduced target factor

\[
 \boxed{{1\over (-1)^s/(s-1)}=(-1)^s(s-1).}             \tag{4}
\]

This exactly gives `1,-2,3` on pages `2,3,4` and explains why the discarded
factorial guess failed.

## 2. What is proved and what remains

Equation (4) is an exact all-`s` consequence of the terminal-log identity
provided the natural deleted-wall quotient has (2) as its sole surviving
coordinate.  The existence of a base isolated probe itself is already
unconditional by (1).  What remains for the stronger natural-coordinate
statement is the uniform pivot lemma:

> After adjoining the lower rows and all level-zero wall rows except
> `(B,2)` in natural `(u,packet,v,a,r)` order, every terminal logarithm
> coordinate except `(B-1,0,0,s-1)` is a pivot, and that coordinate is
> nonpivot.

Finite exact/two-prime computations prove this lemma for `s=2,3,4`.
Once the pivot lemma is proved symbolically, (4) supplies its diagonal
factor without any further determinant calculation or rational
reconstruction.
