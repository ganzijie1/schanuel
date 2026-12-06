# The three-cycle has full rank at every level

## The finite-rank pattern has a geometric proof

For (m\ge0), consider the common-weight columns from Note 392,

\[
V_j=Q^{m-j}\widetilde G_{6+6j},
\qquad0\le j\le m.
\]

Their computed full rank through (m=10) is not a finite accident.  Divide
a putative rational relation by (Q^m):

\[
\sum_{j=0}^m c_jV_j=0
\quad\Longleftrightarrow\quad
\sum_{j=0}^m c_j
\frac{\widetilde G_{6+6j}}{Q^j}=0.
\]

All terms on the right have the same modular weight six as meromorphic
sections.  Their pole orders at the (j=1728) divisor distinguish them.

## Nonvanishing at the ramification point

Use the branch (\lambda=-1), one of the three simple zeros of (Q).
Its theta nome is

\[
q=-e^{-\pi}.
\]

By construction of the global Eisenstein vector in Note 374, its
q-expansion is

\[
\widetilde G_k(q)
=\sum_{\substack{n\ge1\\n\text{ odd}}}
\sigma_{k-1}(n)q^n
\]

up to the fixed nonzero theta-period normalization.  Every coefficient is
strictly positive, while every odd power of (q=-e^{-\pi}) is strictly
negative.  The series converges absolutely, so

\[
\widetilde G_k(-e^{-\pi})<0.
\]

In particular,

\[
\widetilde G_k(\lambda=-1)\ne0
\]

for every even (k\ge6).  No transcendence input is used here; only the
sign of a convergent Eisenstein series is needed.

Since (Q) has a simple zero at (\lambda=-1), the meromorphic section

\[
\frac{\widetilde G_{6+6j}}{Q^j}
\]

has pole order exactly (j).  In a nontrivial linear combination, the
term with largest (j) has a pole which no other term can cancel.

Therefore:

\[
\boxed{
\dim_{\mathbf Q}
\langle Q^{m-j}\widetilde G_{6+6j}:0\le j\le m\rangle
=m+1
}
\]

for every (m\ge0).

**THEOREM.** Cycling the three conjugate theta directions eliminates the
rank loss at every level, not merely in the computed range.  The exact
pole-order filtration above (j=1728) supplies one new independent
direction per cycle.

## Relation to the multiplicity flag

The theorem proves the terminal statement

\[
\mathcal V_m\cap F^{m+1}\mathbf Q[X,Y]=0
\]

once the intermediate (F)-adic rank bound from Note 392 is known.  It
does not by itself prove

\[
\dim(\mathcal V_m\cap F^s\mathbf Q[X,Y])=m+1-s
\]

for every intermediate (s).  That stronger assertion also requires the
three cusp jet maps to have the same kernel on (\mathcal V_m).

The remaining all-level problem has therefore narrowed to a formal-cusp
compatibility statement, not a rank or nonvanishing statement.

**LIVE TARGET.** Prove that the completed Eisenstein sections

\[
Q^{-j}\widetilde G_{6+6j}
\]

belong to one cyclic (S_3)-equivariant formal module over
(\mathbf Q[[F/Q]]).  Then truncation modulo ((F/Q)^s) has dimension
exactly (s), and the complete (F)-adic flag of Note 392 follows for all
(m).
