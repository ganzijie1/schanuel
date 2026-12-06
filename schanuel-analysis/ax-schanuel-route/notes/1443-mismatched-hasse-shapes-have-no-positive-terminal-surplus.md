# Mismatched Hasse shapes have no positive terminal surplus

## 1. The finite search problem

Put

\[
 G(t)=\log(1+t),\qquad
 M_{R,W}=\left([u^\beta t^s](u+G(t))^i(1+t)^j\right)_
 { (\beta,s)\in R,\ (i,j)\in W}.                    \tag{1.1}
\]

Here `R` and `W` are arbitrary finite subsets of
`Z_{>=0}^2`, have the same cardinality, and need not be lower sets.  The
entry has the exact form

\[
 M_{(\beta,s),(i,j)}=
 \begin{cases}
 {i\choose\beta}[t^s]G(t)^{i-\beta}(1+t)^j,&\beta\le i,\\
 0,&\beta>i.
 \end{cases}                                           \tag{1.2}
\]

Thus every determinant below is computed over `Q` without numerical
evaluation.  We deliberately delete the matched cases `R=W`, whose
determinant is the unit of Note 1441.

For a row packet define the Cauchy extraction ledger and the clean
terminal collision ledger by

\[
 S(R)=\sum_{(\beta,s)\in R}s,
 \qquad
 C(R)=\sum_{\beta\ge0}{m_\beta\choose2},
 \qquad
 m_\beta=\#\{s:(\beta,s)\in R\}.                      \tag{1.3}
\]

These are exactly the quantities which must be subtracted in Note 1435.
If the tail begins at an order `T>max{s:(beta,s) in R}`, an actual low row
cannot finish at a terminal index `a>beta`: that term contains a tail of
order at least `T>s`.  Hence `a=beta` is forced, and (1.3) is the relevant
collision number rather than a freely optimized surrogate.

## 2. A shape-independent obstruction

Fix `beta` and list its distinct row orders as

\[
                    0\le s_1<s_2<\cdots<s_{m_\beta}.
\]

Then `s_r>=r-1`, so

\[
 \sum_{r=1}^{m_\beta}s_r\ge
 \sum_{r=1}^{m_\beta}(r-1)={m_\beta\choose2}.          \tag{2.1}
\]

Summing over the fibres gives the exact inequality

\[
                         \boxed{C(R)-S(R)\le0.}         \tag{2.2}
\]

Equality holds precisely when every nonempty row fibre is an initial
segment

\[
                         R_\beta=\{0,1,\ldots,m_\beta-1\}. \tag{2.3}
\]

This uses neither `W` nor the determinant.  Consequently no mismatched
square Hasse packet with distinct coefficient rows can simultaneously
have a nonzero determinant and positive terminal surplus.  A small
denominator cannot repair this sign obstruction.

This is a direct combinatorial proof, not an asymptotic inference from the
finite table below.

## 3. Exhaustive triangular search

To audit the determinant and denominator side independently, take the
finite universe

\[
                       U_D=\{(a,b):a+b\le D\}           \tag{3.1}
\]

for both rows and columns.  For `D=1,2,3`, enumerate every pair of
nonempty equal-cardinality subsets `R,W subset U_D` with `R!=W`.  There
are

\[
 \sum_{k=1}^{N}{N\choose k}^2-(2^N-1)
 ={2N\choose N}-2^N,
 \qquad N={D+2\choose2},                               \tag{3.2}
\]

such pairs.  Each nonzero determinant is reduced to lowest terms.

\[
\begin{array}{c|c|r|r|r|r|c}
D&N&\text{mismatched}&\det\ne0&\det=0&\max\operatorname{den}(\det)&
\max(C-S)\\ \hline
1&3&12&5&7&1&0\\
2&6&860&286&574&2&0\\
3&10&183732&42100&141632&12&0
\end{array}                                             \tag{3.3}
\]

The complete denominator histograms among the nonzero minors are

\[
\begin{array}{c|l}
D&\operatorname{denominator}:\operatorname{count}\\ \hline
1&1:5\\
2&1:244,\ 2:42\\
3&1:31675,\ 2:5806,\ 3:3110,\ 4:311,\ 6:838,\ 12:360.
\end{array}                                             \tag{3.4}
\]

In particular all finite denominators in this range are far below the
coarse benchmark `exp(D^3 log(D+1))`.  This is only a finite observation;
it is **not** evidence for a cubic-log asymptotic denominator theorem.
The simultaneous filter still has no candidate because (2.2) rules out
`C-S>0` before any denominator comparison.

## 4. Separation from the two previous packets

The search does not recount either known construction.

First, all `R=W` packets are deleted explicitly.  Those are exactly the
arbitrary matched unit minors of Note 1441, including holed shapes.

Second, the mixed-radix packet of Note 1430 uses

\[
 W=S_D,\qquad
 R_{\rm mr}=\{(0,i(D+1)+j):(i,j)\in S_D\}.             \tag{4.1}
\]

For `D>=1`, this row set is not contained in `U_D`, except for its small
initial portion.  It is therefore disjoint from the exhaustive search
domain rather than silently counted as a new shape.  As an exact control,
the checker separately reconstructs it:

\[
\begin{array}{c|c|r|r|r}
D&\det M_{R_{\rm mr},S_D}&S&C&C-S\\ \hline
1&-1/2&3&3&0\\
2&-11/12960&16&15&-1\\
3&-169193/3650222112768000000&50&45&-5.
\end{array}                                             \tag{4.2}
\]

These are controls only and are excluded from (3.3)--(3.4).  Their
negative or zero surplus agrees with (2.2); their factorial--Schur
nonvanishing and larger denominator ledger remain the separate content of
Notes 1430--1432.

Finally, Note 1435 explains why `S` must be subtracted.  Looking only at
the positive collision count `C` would manufacture an apparent gain, but
coefficient extraction consumes at least the same total order for every
legal row shape.

## 5. Verdict and the remaining escape routes

For the present scalar coefficient-row architecture the verdict is a
strict no-go:

\[
 \boxed{\det M_{R,W}\ne0\quad\Longrightarrow\quad C-S\le0,}
                                                               \tag{5.1}
\]

and the implication is independent of the reduced denominator.  Shape
mismatch can produce many nonzero small-denominator minors, but none has
positive net terminal collision order.

To evade (5.1), a future construction must change at least one hypothesis
behind (2.1): for example, obtain several independent conditions at one
coefficient order, introduce a genuinely weighted/multiplicity-bearing
row lattice, or force extra vanishing by an overcomplete Hermite--Pade
kernel before Cauchy extraction.  Merely choosing different finite sets
`R` and `W` cannot suffice.

`tools/check-mismatched-hasse-shape-search.py` performs the exact exhaustive
search, checks the count formula, denominator histograms and `C-S<=0`, and
recomputes the excluded mixed-radix controls.
