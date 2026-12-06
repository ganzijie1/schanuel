# Naive short-interval labels cannot carry more than one target pivot

Split the product Kummer rectangle into finitely many rational subrectangles
and denote their zero moments by formal symbols `c_l`. Their sum is the
desired target
\[
 c=\sum_l c_l.
\]
All nonzero Laurent moments on each subrectangle are rational, so it is
tempting to use a direct sum of labelled moment spaces and hope that every
diagonal pivot contains `c` while off-diagonal entries remain rational.

In a direct-sum label construction, let `u_i(l)` and `v_j(l)` be the row and
column coefficients on level `l`. The zero-mode part of entry `(i,j)` is
\[
 \sum_l u_i(l)v_j(l)c_l.
\]
For a diagonal entry to contain exactly the total target for every possible
choice of the formal masses, one needs
\[
 u_i(l)v_i(l)=1\quad\text{for every }l.
\]
For an off-diagonal entry to contain none of the individual unknown masses,
one needs
\[
 u_i(l)v_j(l)=0\quad(i\ne j,\ \text{every }l).
\]
The first condition makes every `u_i(l)` and `v_i(l)` nonzero, contradicting
the second as soon as there are two target pivots. Hence a direct sum of
short-interval labels can carry at most one copy of the known total `c`.

This is the label-space version of the rank-one boundary obstruction. It
does not rule out all multilevel constructions, but it rules out the simplest
one suggested after Note 2276. A viable multilevel determinant must mix
levels through their rational nonzero moments or through an exact tensor
complex; merely shrinking the support of independent blocks sacrifices the
`n` target pivots responsible for quadratic smallness.
