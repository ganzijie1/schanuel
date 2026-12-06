# The base low trace is one explicit Ferrers board

The page-to-page pivot shift of Note 1253 becomes useful only after the
initial board is known.  On the base page `(s,v)=(q+1,1)`, that board has a
closed formula.

## 1. Board formula

Put

\[
                         h=2q+1,
 \qquad Q_*=Q_{q+1,q}.                               \tag{1}
\]

For `g=0,1,2`, define

\[
                         Q_0=Q_*-2h+g.               \tag{2}
\]

For every radial row

\[
                         Q_0\le Q<Q_*,               \tag{3}
\]

put

\[
                         j(Q)=1+\left\lfloor
                         {Q-Q_0\over2}\right\rfloor. \tag{4}
\]

The candidate pivot board is

\[
 \boxed{
 \mathcal P_{q,g}
 =\{(Q,d):Q_0\le Q<Q_*,\ 2\le d\le2j(Q)+1\}.}       \tag{5}
\]

There is one exceptional deleted corner:

\[
                         (q,g)=(1,0)quad\Longrightarrowquad
                         (Q_0,3)\text{ is omitted}.  \tag{6}
\]

The omission is the page-one current-row exception already isolated in
Note 1137.  No other audited board has a missing cell.

## 2. Rank consequences

For `q>=2`, summing the paired row heights in (5) gives

\[
 \boxed{
 \begin{aligned}
 R_{q+1,q}(0)&=2h(h+1),\\
 R_{q+1,q}(1)&=2h^2,\\
 R_{q+1,q}(2)&=2h(h-1).
 \end{aligned}}                                      \tag{7}
\]

For `q=1`, only the first value changes:

\[
                         (R(0),R(1),R(2))=(23,18,12). \tag{8}
\]

The final value in (7) is

\[
                         2h(h-1)=4q(2q+1),           \tag{9}
\]

exactly the RGL rank.  The two guard fibres remove successively the two
outer half-rows of the Ferrers board.

## 3. Relation to the completed base Smith theorem

The board separates two assertions.

1. The completed rational/interior/attachment calculation supplies the
   total-overlap upper bound needed at `g=2`.  The matching terminal-packet
   injection from Note 1196 is still part of the board theorem; it must not
   be inferred from the total rank alone.
2. The stronger claims at `g=0,1`, and the exact pivot locations, say that
   the two missing guard fibres attach as consecutive Ferrers boundary
   rows with no hidden cancellation.

The second assertion is the appropriate initial condition for the ambient
unitriangular induction in Note 1253.  It is smaller than the full base
Smith determinant: its rows are the explicit staircase (5).

## 4. All-order proof target

In the slope-Popov compression of Note 1212, order the low rows by
increasing `Q` and then `d`.  The rational two-sided pivots of Note 1210,
the interior Hankel chains of Note 1236, and the attachment Pascal network
of Notes 1243--1249 should give a block lower-triangular minor on exactly
the rows (5).  Its diagonal blocks are:

* unit rational spine/arm flags;
* reciprocal-factorial Hankel blocks;
* ordered Pascal path blocks.

All three block determinants are already known nonzero with their sorting
signs.  What remains is to prove that their row intervals concatenate to
(5) and that off-diagonal Hermite excess lies strictly later in this order.

Once this concatenation lemma is proved, (5) holds for every `q`; combining
it with the shifted-pivot unitriangularity of Note 1253 proves Hermite
peeling and hence all-height RGL.

## 5. Verification

The exact coefficient matrices reduced modulo `1000003` give (5) for all

\[
                         1\le q\le3,
 \qquad                  0\le g\le2.                \tag{10}
\]

Run

```text
python tools/check-base-low-trace-pivot-board.py \
  1:0 1:1 1:2 2:0 2:1 2:2 3:0 3:1 3:2 \
  --prime 1000003
```

The checker compares every actual pivot label with (5), rather than only
checking the ranks (7).
