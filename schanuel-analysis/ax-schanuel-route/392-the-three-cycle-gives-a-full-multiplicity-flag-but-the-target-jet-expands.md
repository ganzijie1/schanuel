# The three-cycle gives a full multiplicity flag but the target jet expands

## Why the single-factor chain loses rank

Lift all adjacent even-weight Eisenstein vectors to one final weight using
only (L=2X-Y):

\[
L^{m-j}\widetilde G_{6+2j},\qquad0\le j\le m.
\]

Exact row reduction gives rank

\[
\left\lfloor\frac m2\right\rfloor+2,
\]

not (m+1).  The pivot columns are (j=0,1,2,4,6,\ldots).  A new
rational relation appears at every second odd column, with large
Bernoulli coefficients.  Thus the one-factor construction cannot retain
an independent multiplicity layer at every weight.  This is the linear-
algebraic form of the splitting obstruction in Note 380.

## Cycling all three theta directions restores full rank

Now use the complete three-conjugate product

\[
Q=(2X-Y)(X+Y)(2Y-X)
\]

and the weight-six subsequence.  At final weight (6+6m), form

\[
V_j=Q^{m-j}\widetilde G_{6+6j},
\qquad0\le j\le m.
\]

For every (1\le m\le10), exact calculation gives

\[
\operatorname{rank}_{\mathbf Q}langle V_0,\ldots,V_m\rangle=m+1.
\]

The multilevel cycle therefore removes the half-rank collapse completely
in the tested range.

## The exact F-adic multiplicity flag

Let

\[
\mathcal V_m=\langle V_0,\ldots,V_m\rangle_{\mathbf Q}.
\]

Divisibility by

\[
F^s=X^sY^s(X-Y)^s
\]

is equivalent to order-(s) vanishing at each of the three cusps.  These
are (3s) conditions in the ambient polynomial space.  Restricted to
(\mathcal V_m), however, their rank is exactly (s):

\[
\boxed{
\dim(\mathcal V_m\cap F^s\mathbf Q[X,Y])=m+1-s
}
\]

for every (0\le s\le m+1) and every tested (m\le10).

Thus there is one and only one new independent transverse condition per
three-theta level.  This is precisely the desired multiplicity-lifting
pattern: after an integral change of columns, the successive directions
have exact cusp orders

\[
0,1,2,\ldots,m.
\]

The rank and all three-cusp jet conditions are verified in
`check-three-cycle-multilevel-flag.py`.  An all-(m) proof still requires
an explicit Eisenstein recurrence or an integral Rankin--Cohen argument.

## The target endpoint test

To test whether the cusp flag becomes a small determinant at the target,
take Hasse jets at (b=-1/2):

\[
J_m=\left(
\frac1{a!}\frac{d^a}{d\lambda^a}V_j(-1/2)
\right)_{0\le a,j\le m}.
\]

Let (\Delta_m) be the product of the Smith factors of the integral
coefficient matrix ((V_0,\ldots,V_m)).  The exact logarithms

\[
\log\frac{|\det J_m|}{\Delta_m}
\]

begin

\[
1.789,\quad3.565,\quad7.391,\quad11.068,\ldots
\]

and reach

\[
56.338\ldots
\]

at (m=10).  They are positive and increasing throughout the computed
range.  Hence the target Hasse-jet metric still expands after all finite
Smith content is removed.

**FINITE-RANGE THEOREM.** The three-conjugate theta cycle produces a
full-rank, one-condition-per-level (F)-adic multiplicity flag through
ten stages.  This is the first explicit construction in the route that
really crosses the repeated-direction multiplicity obstruction.

**BARRIER.** Ordinary target Hasse jets do not turn this flag into a small
archimedean determinant; their normalized determinant expands.

**LIVE TARGET.** Replace ordinary endpoint jets by the ordered-period
Gauss--Manin quotient carrying (QH).  The cusp flag must be paired with
the length-lowering Serre boundary of Note 385 before evaluation.  The
remaining question is whether that mixed quotient removes the positive
target-jet residual while preserving the full Smith flag.
