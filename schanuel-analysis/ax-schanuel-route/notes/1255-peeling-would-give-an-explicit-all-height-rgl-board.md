# Peeling would give an explicit all-height RGL board

Notes 1253--1254 determine both the one-step pivot shift and the base
Ferrers board.  Their iteration has a closed form, so the remaining
unitriangular theorem has an explicit target at every Hermite height.

## 1. Number of peeling steps

Fix `(s,v)` and put `q=s-v`.  The base page with the same arm depth is

\[
                         s_0=q+1,
 \qquad                  v_0=1.                      \tag{1}
\]

There are

\[
                         n=s-q-1=v-1                 \tag{2}
\]

peeling steps.  Since the first saturated coordinate moves by two at each
step,

\[
                         Q_{s,q}=Q_{q+1,q}+2n.       \tag{3}
\]

The available guard distance satisfies

\[
 D_{q+1,q}=2,
 \qquad D_{s,q}=2s+D_{s-1,q}.                        \tag{4}
\]

Thus full-wall peeling ends at the base value `g=2`, exactly the final
board of Note 1254.

## 2. Explicit final pivot board

The base `g=2` board has `2q` paired stages.  After shifting by `(2,2)`
through all `n` peeling steps, the predicted all-height RGL board is

\[
 \boxed{
 \begin{aligned}
 \mathcal P^{\mathrm{RGL}}_{s,q}
 =\{(Q,d):;&Q_{s,q}-4q\le Q<Q_{s,q},\\
 &2+2n\le d\le
 2+2n+2\left\lfloor{Q-(Q_{s,q}-4q)\over2}\right\rfloor+1
 \}.
 \end{aligned}}                                      \tag{5}
\]

Equivalently, the `j`-th pair of radial fibres, `1<=j<=2q`, has the
consecutive deficit flag

\[
                         2+2n,\ldots,2j+1+2n.        \tag{6}
\]

Its number of cells is

\[
 2\sum_{j=1}^{2q}2j
 =4q(2q+1),                                          \tag{7}
\]

the required RGL rank.

## 3. Exact theorem now sufficient

It is no longer necessary to prove an unspecified rank recurrence.  The
following concrete statement suffices.

> For every `s>=q+1`, the row classes indexed by (5) form a basis of the
> full-wall low-trace quotient.  Under one Hermite peeling step, the basis
> transition from the shifted page-`s-1` rows to the page-`s` rows is lower
> unitriangular in the paired order (6).

The base case is the Ferrers/Pascal/Hankel concatenation of Note 1254.  The
induction symbol is the factorization

\[
                         e^{tw^2}-1=tw^2H_1(tw^2),
 \qquad                  H_1(0)=1.                   \tag{8}
\]

Only the guard-complement backflow remains to be shown strictly later than
the diagonal rows (5).  If that support inequality is proved, the diagonal
one in (8) makes every transition determinant one, proving RGL at all
heights.

## 4. Verification

`lean_checks/PeelingIterationLedgerCheck.lean` checks (3)--(4), the left
edge of (5), and the cell count (7).  These arithmetic checks do not assert
the outstanding unitriangular support inequality.

