# Note 1708. Exterior incidence closes all nonzero-prime multiplicities

## 1. Result

Let \(A\) be the old \(N\times M\) grid matrix and let
\(\widehat A=(A;v)\) append one first Ferrers row. Write their maximal
minors as

\[
 w_I=\det A_I,\qquad |I|=N,
\qquad
 h_J=\det\widehat A_J,\qquad |J|=N+1.
\tag{1.1}
\]

For a fixed chart \(B\), \(D_B=w_B\) and

\[
 G_e=h_{B\cup\{e\}},\qquad e\notin B,
\tag{1.2}
\]

up to the fixed column-order sign.

Under the active-set Casoratian condition

\[
 r(r-S+1)>N,
\tag{1.3}
\]

for every irreducible \(g(\Theta)\ne\Theta\),

\[
 \boxed{\min_{e\notin B}\nu_g(G_e)\le\nu_g(D_B).}
\tag{1.4}
\]

Thus every non-\(\Theta\) factor of \(\gcd_eG_e\), including its full
multiplicity, divides \(D_B\). The radical theorem of Notes 1705--1706
lifts to the complete one-step-colon valuation statement away from zero.

The proof is an exterior incidence identity. It is independent of which
chart is chosen and remains valid for every possible overlap between its
two index sets.

## 2. Casoratians make both exterior vectors primitive

Let \(\tau\ne0\) be a root of \(g\), and reduce modulo the corresponding
local DVR maximal ideal.

A left relation among the old rows gives active polynomials
\(\deg P_n<q_n\). Its active-set Casoratian has degree at most \(N-s\), a
nonzero Vandermonde leading coefficient, and at least
\(r(r-s+1)>N\) roots. Hence

\[
 \operatorname{rank}A(\tau)=N.
\tag{2.1}
\]

A left relation among the augmented rows has one possible edge polynomial
of degree \(q_a\), so the Casoratian degree is at most \(N-s+1\le N\).
The same root count gives

\[
 \operatorname{rank}\widehat A(\tau)=N+1.
\tag{2.2}
\]

Equivalently, both maximal-minor vectors are primitive locally:

\[
 \min_I\nu_g(w_I)=0,\qquad
 \min_J\nu_g(h_J)=0.
\tag{2.3}
\]

For the incidence proof below only the second equality is needed, but the
first confirms that the whole old row lattice is saturated as well.

## 3. The exact incidence identity

Give the column set its fixed increasing order. For an ordered \(N\)-set
\(B\), an ordered \((N+1)\)-set \(C\), and \(e\in C\setminus B\), put

\[
 \epsilon(B,C,e)=
 (-1)^{\,N+\operatorname{pos}_C(e)+
             \#\{b\in B:b>e\}},
\tag{3.1}
\]

where positions are numbered from zero. Then

\[
 \boxed{
 w_Bh_C
 =\sum_{e\in C\setminus B}
 \epsilon(B,C,e)\,
 h_{B\cup\{e\}}\,w_{C\setminus\{e\}}.}
\tag{3.2}
\]

This is the incidence relation for an \(N\)-plane contained in the
\((N+1)\)-plane obtained by appending \(v\). It follows by Laplace
expansion, or by contracting the decomposable exterior tensors
\(a_1\wedge\cdots\wedge a_N\) and
\(a_1\wedge\cdots\wedge a_N\wedge v\).

The summation range is exactly \(C\setminus B\):

- if \(e\in B\), the repeated-index coordinate \(h_{B\cup e}\) is zero;
- if \(e\notin C\), no complementary minor \(w_{C-e}\) exists;
- \(C\setminus B\) is always nonempty because \(|C|=N+1>|B|=N\).

No disjointness hypothesis is present. If \(B\subset C\), there is one
term and (3.2) is the expected tautology. Every intermediate overlap is
covered by the same sign (3.1).

## 4. The valuation argument

By (2.3), choose \(C\) with \(\nu_g(h_C)=0\). Put

\[
 d=\nu_g(w_B).
\tag{4.1}
\]

All minors are integral in the local DVR, so
\(\nu_g(w_{C-e})\ge0\). If every \(e\in C\setminus B\) satisfied

\[
 \nu_g(h_{B\cup e})>d,
\tag{4.2}
\]

then every term on the right of (3.2), and hence their sum, would have
valuation \(>d\). The left side has valuation exactly

\[
 \nu_g(w_Bh_C)=d.
\tag{4.3}
\]

This is impossible. Therefore some \(e\in C\setminus B\), automatically
an outside column, satisfies

\[
 \nu_g(G_e)=\nu_g(h_{B\cup e})\le d=\nu_g(D_B),
\tag{4.4}
\]

which proves (1.4). Possible cancellation among the right-hand terms can
only increase their valuation and does not weaken the contradiction.

## 5. The sharp zero exception

At \(g=\Theta\), the active-set Casoratian need not make \(h\) primitive.
At \(\Theta=0\), all \(j>0\) columns disappear on positive-node row blocks,
and the whole augmented matrix can lose rank. Then no unit coordinate
\(h_C\) exists and the valuation proof cannot start.

This is a genuine obstruction, not a defect of the incidence identity.
The actual-grid example in Note 1707 has

\[
 \nu_\Theta(D_B)=0,\qquad
 \min_e\nu_\Theta(G_e)\ge1.
\tag{5.1}
\]

Hence a uniform \(\Theta\)-adic version of (1.4) is false for arbitrary
Ferrers shapes. Balanced shapes require a separate filtered Smith analysis.

Combining Notes 1706--1708, the fixed-chart one-step colon is now closed
with full multiplicity at every nonzero prime. The only possible
uncancelled colon generator is a power of \(\Theta\).

## 6. Remaining height issue

Even when the one-step colon is a unit after the justified local
normalization, incidence does not construct a short global Bezout
certificate. The additive

\[
 B+q^2\log q
\tag{6.1}
\]

coefficient-height bound remains independent. Exterior incidence solves
the local multiplicity problem, not the certificate-height problem.

## 7. Checks

tools/check-exterior-incidence-multiplicity.py verifies (3.2) for all
pairs \(B,C\), including every overlap pattern, in dimensions
\(N=1,2,3,4\); checks that the contributing indices are precisely
\(C\setminus B\); and verifies the DVR valuation conclusion for singular
charts with primitive full exterior vectors.
