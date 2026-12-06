# Note 1431: terminal-row collisions, not source-frequency collisions, control the sparse tail expansion

## 1. The apparent conflict

Notes 1426--1427 obtain the relaxed tail/collision order

\[
 q_T(N)={2\sqrt2\over3}\sqrt T,N^{3/2}+O(TN),                  \tag{1.1}
\]

which is `D^(7/2)/3+O(D^3)` for

\[
 T=D+2,qquad N=\binom{D+2}{2}.                                  \tag{1.2}
\]

Note 1428 instead obtains the cubic quantity

\[
                         \sum_j\binom{m_j}{2}
                         =\binom{D+2}{3}.                         \tag{1.3}
\]

Both counts are correct for the grouping they use.  They are not counts of
the same collision.  The conclusion in Note 1428 that (1.3) is the
strongest forced analytic order is therefore too pessimistic.

## 2. Column-frequency collision in Note 1428

Expanding each source column gives

\[
 (a+\ell+\varepsilon\tau)^i(1+t)^j
 =\sum_{r=0}^{i}\binom{i}{r}\varepsilon^r\tau^r
       (a+\ell)^{i-r}(1+t)^j.                                  \tag{2.1}
\]

The natural labels in this expansion are the **source frequencies** `j`.
If `u_j` columns in frequency block `j` carry a tail, retaining only the
clean confluent columns gives

\[
             (T)\sum_ju_j+sum_j\binom{m_j-u_j}{2}.              \tag{2.2}
\]

For the triangle, minimizing (2.2) gives (1.3).  This is a valid lower
bound coming from the scalar exponential-polynomial basis
`t^i exp(jt)`.  It uses `D+1` source-frequency blocks.

But determinant columns are the coordinates of one vector-valued analytic
function.  Grouping them by `j` is not the grouping on which the translated
row wedge acts.  In particular, (2.2) discards collisions between rows that
test the same coefficient vector but involve different source columns.

## 3. Terminal-row collision in Notes 1423 and 1426--1427

Let the truncated source vector have transverse expansion

\[
 P\bigl(y(1+t),x+G_L(t)+u\bigr)=\sum_{a\ge0}f_a(t)u^a,           \tag{3.1}
\]

where each `f_a(t)` is a vector indexed by **all** source columns.  The exact
row identity is

\[
 [u^\beta]P\bigl(y(1+t),x+\ell(t)+u\bigr)
 =\sum_{a\ge\beta}\binom a\beta
       R_T(t)^{a-\beta}f_a(t),                                  \tag{3.2}
\]

with `ord R_T=T`.  In the present `beta=0` packet, a determinant row chooses
a terminal index `a_r`.  If

\[
 n_a=\#\{r:a_r=a\},qquad A=\sum_ra_r,                           \tag{3.3}
\]

then all `n_a` rows in that group test the same vector function `f_a`.
Exterior-power Taylor alternation therefore forces distinct Taylor degrees
`0,...,n_a-1`, giving

\[
                         W(\boldsymbol a)
 \ge TA+\sum_a\binom{n_a}{2}.                                  \tag{3.4}
\]

This is the collision that actually appears in the analytic translation of
the determinant.  It groups the `N` determinant rows by terminal transverse
type, rather than grouping source columns by their torus frequency.

Minimizing (3.4) is the box-filling problem whose marginal costs are

\[
                              Ta+k,qquad a,k\ge0.                \tag{3.5}
\]

Thus its relaxed minimum is the sum of the `N` smallest members of (3.5),
namely (1.1).  The genuine row caps can only raise this minimum.

## 4. Exact relation between the two expansions

The column expansion (2.1) and row expansion (3.2) compute the same
polynomial determinant.  If `epsilon` scales the tail, its coefficient of
degree `q` can be obtained either by

\[
                    \sum_{\rm columns}r_c=q                       \tag{4.1}
\]

or by

\[
                    \sum_{\rm rows}(a_r-\beta_r)=q.               \tag{4.2}
\]

This is multilinearity/Cauchy--Binet after transposition and the binomial
change of transverse basis.  There is generally no term-by-term bijection:
many column-labelled summands regroup and cancel into one terminal-row
summand.  The common `epsilon` degree records tail power, but the collision
filtration depends on which analytic vectors are wedged.  For the
true-to-truncated translation those vectors are `f_a`, so (3.4), not (2.2),
is the relevant collision ledger.

## 5. Minimal example: one tail power and fourteen units of row order

Take `D=2`, so `T=4` and `N=6`.  In the true-centred convention of Note
1428,

\[
 \Delta_2(\varepsilon)
 =-{405\varepsilon^2-576\varepsilon+11\over12960},qquad
 [\varepsilon]\Delta_2={2\over45}\ne0.                          \tag{5.1}
\]

Thus the same actual determinant has tail valuation one.  The
column-frequency profile is `(3,2,1)`, so Note 1428 counts only

\[
                     \binom32+\binom22+\binom12=4                \tag{5.2}
\]

clean frequency collisions.

In the terminal-row expansion, every linear-tail summand has one row with
`a=1` and five rows with `a=0`.  Therefore

\[
             TA+\sum_a\binom{n_a}{2}
             =4+\binom52+\binom12=14.                            \tag{5.3}
\]

Indeed the six smallest marginal costs in `{4a+k}` are

\[
                         0,1,2,3,4,4,                             \tag{5.4}
\]

whose sum is fourteen.  This is the requested smallest mapping example:
**tail power one does not mean analytic order one**.  The surviving linear
tail coefficient still carries ten units of row alternation.

The reversed deformation used in Note 1426 is obtained by
`epsilon -> 1-epsilon`; (5.1) becomes

\[
             {160+234\varepsilon-405\varepsilon^2\over12960},    \tag{5.5}
\]

so the two exact calculations are identical.

## 6. Correct verdict

The two ledgers have different roles.

1. `Theta(D^3)` is a valid but coarse **source-frequency confluent** lower
   bound.  It can be useful for direct Hasse determinant normalization.
2. `Theta(D^(7/2))` is the stronger **terminal-row Taylor collision** lower
   bound for the actual true-log/truncated-log row translation.
3. These bounds must not be added: they are two filtrations of the same
   determinant alternation and may double-count Taylor degree.
4. Note 1428 remains correct that the minimum tail power is one and that
   flatness or `mu`-constancy cannot transport a named sparse minor.
   Its assertion that the strongest combined analytic order is only cubic
   is superseded by the row grouping (3.4).

Consequently the formal order comparison is the optimistic one from Notes
1426--1427:

\[
 {q_{D+2}(N)\over \binom{D+2}{3}\log(D+1)}
                 \asymp {2\sqrt D\over\log D}\longrightarrow\infty. \tag{6.1}
\]

What is still missing is not combinatorial order.  It is a uniform positive
analytic contraction per unit of (3.4), after coefficient extraction and
growth costs, together with control of signed cancellation or a surviving
minor at the true endpoint.

## 7. Verification

`tools/check-terminal-row-versus-frequency-collision.py` verifies the
`D=2` mapping (5.1)--(5.5), both collision counts, the marginal-cost
minimum, and the `D^(7/2)` versus `D^3` asymptotic separation.
