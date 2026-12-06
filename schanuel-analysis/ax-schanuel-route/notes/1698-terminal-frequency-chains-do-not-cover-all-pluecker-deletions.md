# Note 1698. Terminal frequency chains do not cover all Pluecker deletions

## 1. Three different column systems

There are three column systems in the present argument, and conflating
them makes the terminal-insertion route look stronger than it is.

### (a) The fixed polynomial pivot base

The auxiliary Hermite interpolation base is

\[
 P=\{0,1,\ldots,N-1\}.                                         \tag{1.1}
\]

Its \(N\) columns are used to eliminate the first rectangular jet block.
For a nonpolynomial frequency \(\beta\), the first residual is divided by

\[
 P_N(\beta)=\prod_{p=0}^{N-1}(\beta-p).                         \tag{1.2}
\]

As proved in Note 1676, the sign from sorting \(\beta\) through the
polynomial columns equals \(\operatorname{sgn}P_N(\beta)\), so the
normalised first-layer minors are positive.  The polynomial base is an
auxiliary square pivot.  It is not one of the economical \(N\)-column
bases used for the final kernel vector.

### (b) Extra-frequency partition determinants

Fix extra Ferrers rows \(R_d=(v_1,\ldots,v_d)\) and distinct extra
frequencies

\[
 C_d=\{\gamma_1<\cdots<\gamma_d\}.
\]

Let

\[
 \Delta_d=\frac{\det H(P\cup C_d;R_0\cup R_d)}{\det H(P;R_0)}, \tag{1.3}
\]

with both rows and columns in their fixed sorted orientations.  Then

\[
 \Delta_d=\prod_{k=1}^d
 \frac{\Delta_k}{\Delta_{k-1}}.                                \tag{1.4}
\]

For any chosen set \(C_d\), its columns may be adjoined in increasing
order.  Hence every factor in (1.4) is terminal in frequency:
\(\gamma_k>\max C_{k-1}\).  Row additions may follow any fixed Ferrers
linear extension; their row-permutation sign is explicit.  This is the
setting in which the monic Müntz residual of Note 1694 is legitimate.

Thus terminal chains are fully compatible with a *single selected
positive partition determinant*.

### (c) Economical bases and kernel/Pluecker residuals

Let \(A\) be the initial \(N\)-row economical matrix, let \(B\) be an
ordered economical base, and append a Ferrers row \(v\).  For
\(e\notin B\), the fundamental residual is

\[
 R_e^B=\frac{\det[A_B,A_e;v_B,v_e]}{\det A_B}.                  \tag{1.5}
\]

These residuals occur simultaneously in
\(vc=\sum_{e\notin B}u_eR_e^B\).  The quantifier is over every economical
base exchange required by the Pluecker chart, not one selected nested
frequency set.

## 2. Exact factorisation into a terminal edge and a base exchange

Write \(C=B\cup\{e\}\), let \(m=\max C\), and put

\[
 B'=C\setminus\{m\}.
\]

Denote determinants with columns in increasing frequency order by
\(D_B=\det A_B\) and \(D_C^v=\det[A_C;v_C]\).  If the numerator in
(1.5) is displayed in the chart order \((B,e)\), sorting \(e\) crosses

\[
 q(e,B)=\#\{b\in B:b>e\}                                      \tag{2.1}
\]

columns.  Therefore the exact identity, including sign, is

\[
 \boxed{\quad
 R_e^B=(-1)^{q(e,B)}
 \underbrace{\frac{D_C^v}{D_{B'}}}_{\text{terminal Ferrers edge }m}
 \underbrace{\frac{D_{B'}}{D_B}}_{\text{economical base exchange}}.
 \quad}                                                        \tag{2.2}
\]

If \(e=m\), then \(B'=B\), the second factor is one, and (1.5) is
exactly a terminal insertion.  If \(e<m\), then \(m\in B\) and

\[
 B'=B-m+e;                                                       \tag{2.3}
\]

the second factor is a genuine adjacent-base Pluecker ratio.  Column
permutation changes only \((-1)^{q(e,B)}\); it cannot remove (2.3).

Identity (2.2) is the sharp compatibility statement.  Note 1694 can
control the first factor if its weighted Müntz inequality is proved, but
all nonterminal deletions still require the base-exchange estimates of
Notes 1686--1687.

## 3. Minimal obstruction

The absolute minimum already has one old column: take \(e<b\),
\(B=\{b\}\), and append \(e\).  Then \(m=b\) and
\(B'=\{e\}\), so (2.2) contains a genuine one-column base exchange.
Indeed

\[
 \frac{\det\begin{pmatrix}s^b&s^e\\y^b&y^e\end{pmatrix}}{s^b}
 =y^e-s^{e-b}y^b.
\]

The residual is dominated at infinity by the old term \(y^b\), not by
the appended term \(y^e\); reordering columns only negates it.  Since a
single total frequency has no insertion, this is the smallest possible
counterexample.

For a nontrivial two-column base, three ordered frequencies suffice.  Let

\[
 \beta_1<\beta_2<\beta_3,\qquad
 B=\{\beta_1,\beta_3\},qquad e=\beta_2.                         \tag{3.1}
\]

Then \(C=B\cup\{e\}\), \(m=\beta_3\), and

\[
 B'=\{\beta_1,\beta_2\}\ne B.                                  \tag{3.2}
\]

The desired residual inserts the middle frequency into a base already
containing the largest frequency.  It is nonterminal.  Both bases can of
course be built independently by terminal chains,

\[
 \beta_1\to\beta_3,qquad \beta_1\to\beta_2,                    \tag{3.3}
\]

but their ratio has no common final terminal step: it is precisely the
base-exchange factor in (2.2).  Bounding two independent products loses
the local cancellation which the Pluecker chart needs.

At the level of Müntz residuals the obstruction is visible with one old
frequency \(b>e\):

\[
 \frac{\det\begin{pmatrix}s^b&s^e\\y^b&y^e\end{pmatrix}}{s^b}
 =y^e-s^{e-b}y^b.                                               \tag{3.4}
\]

Although the appended column is written last, the residual is dominated
at infinity by \(y^b\), not by \(y^e\).  It is not the monic terminal
residual assumed in (4.2) of Note 1694.  Reordering the two columns only
negates (3.4).

Thus (3.1)--(3.4) give the first nontrivial two-column-base example, not
the absolute minimum.

## 4. Complementary minors do not restore a single chain

Jacobi's complementary-minor identity can rewrite a replacement minor as
a complementary minor of a transition matrix.  It preserves the exact
base-exchange information, but does not turn all replacements into
initial segments.  In one fixed Pluecker chart,

\[
 (z^{(e)})_b=\pm\frac{D_{B-b+e}}{D_B}.                           \tag{4.1}
\]

The collection of ratios (4.1) is necessary to compare the free
coordinates with the full coefficient norm.  A single nested chain has
only \(M-N\) terminal additions, whereas (4.1) contains up to
\(N(M-N)\) distinct exchanges.  Pluecker relations connect them by sums,
not by sign-free products; cancellation prevents recovering all of them
from one chain with uniform quantitative bounds.

Bareiss exact division has the same limitation.  It evaluates determinants
along a chosen nested pivot chain without artificial denominator powers,
but it neither changes which column is maximal nor estimates the
base-exchange factor in (2.2).

## 5. Consequence for the proof route

For an arbitrary preselected chart, the valid scope of terminal insertion
is as follows.  Note 1699 records an important simplification: one may
choose the lowest-frequency economical base, in which case every outside
Ferrers residual is terminal.  This removes the arbitrary-base quantifier
for Ferrers edges, though fixed-base replacement ratios remain necessary
to condition the chart.

The structural scope is:

1. the fixed polynomial base normalises the rectangular Hermite pivot;
2. every individually selected extra-frequency partition determinant can
   be built by a terminal initial-segment chain;
3. a Ferrers residual \(R_e^B\) is terminal exactly when
   \(e=\max(B\cup\{e\})\);
4. every other residual factors as one terminal edge times one economical
   base-exchange ratio, with sign (2.2);
5. therefore terminal Müntz estimates cannot by themselves prove the
   kernel/Pluecker statement needed for the contradiction.

For a general chart, the paired estimate (2.2) is still exact.  For the
preferred lowest-frequency chart, its Ferrers factor has no exchange;
the separate remaining target is the conditioning family
\(D_{B_0-b+e}/D_{B_0}\) needed to compare coefficient norms.

## 6. Checks

`tools/check-terminal-chain-pluecker-compatibility.py` verifies terminal
telescoping, the sorting sign and factorisation (2.2), the three-frequency
minimal obstruction, and the nonmonic asymptotic (3.4) in exact rational
examples.
