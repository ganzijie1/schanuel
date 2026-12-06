# A unit Ferrers shear closes the FACE-2 body

## 1. Shear the source coefficients before folding

Write

\[
 f(T)=a(T)^2=\sum_{j\ge0}f_jT^j,\qquad f_0=1,
 \qquad R(X,Y)=f(Y)P(X,Y),                       \tag{1.1}
\]

and denote the coefficients of `P,R` by `p_(u,v),r_(u,v)`.  Then

\[
 r_{u,v}=\sum_{j=0}^vf_jp_{u,v-j}.              \tag{1.2}
\]

The FACE-2 board satisfies

\[
 L+2v\le u\le2L.                                \tag{1.3}
\]

If `(u,v)` is in this board, every `(u,v-j)`, `0<=j<=v`, is in an
earlier board row.  Consequently (1.2), restricted to any prefix ordered
by increasing `v`, is a unit lower-triangular coordinate change.  Its
determinant is one on every finite cap.

This is the missing reason that a Ferrers row may be peeled only after
all its vertical predecessors have been retained.  It does not apply to
an arbitrary selected-column flag.

## 2. Folded reflection turns board rows into terminal tails

For parity sign `epsilon in {+1,-1}`, Note 1306 gives

\[
 [X^pY^k]G=r_{p,k}+\epsilon r_{k+2,p-2}.        \tag{2.1}
\]

Every candidate coefficient lies strictly inside the old total-degree
triangle.  Hence its old folded equation is zero, and (2.1) gives

\[
 \boxed{r_{u,v}=-\epsilon r_{v+2,u-2}.}         \tag{2.2}
\]

Combining (1.2) and (2.2), the complete candidate row at height `v`
becomes the consecutive reversed terminal tail

\[
 r_{v+2,2L-2},r_{v+2,2L-3},\ldots,
 r_{v+2,L+2v-2}.                                \tag{2.3}
\]

Its length is `L-2v+1`, exactly the Ferrers row length.  The parity sign
contributes only the nonzero scalar `-epsilon` to each coordinate.

For the only two rows that can occur on a clean page, the identities are
particularly transparent:

\[
 \begin{aligned}
 p_{u,0}&=r_{u,0}=-\epsilon r_{2,u-2},\\
 p_{u,1}+f_1p_{u,0}&=r_{u,1}=-\epsilon r_{3,u-2}.
 \end{aligned}                                  \tag{2.4}
\]

Thus the dense `v=1` coupling seen in the raw quotient matrix is exactly
the `f_1p_(u,0)` shear.  Once the complete `v=0` row is eliminated, the
remaining `v=1` coordinates are the pure row-3 terminal tail.  No
positivity assertion about the raw dense matrix is needed.

## 3. The diagonal blocks are precisely the kernel of Note 1308

For a fixed reflected row in (2.3), recovering `P` from `R` is
multiplication by

\[
                         g(T)=f(T)^{-1}.          \tag{3.1}
\]

Truncate at the finite source cap and measure successive first omitted
coefficients after multiplying back by `f`.  With reversed terminal
column index `c`, the resulting transfer is exactly

\[
 B_{m,c}=\sum_{j=0}^cg_jf_{m+c+1-j},             \tag{3.2}
\]

the universal matrix of Note 1308.  The increasing-`v` activation order
is triangular: row `v` uses only the source rows `0,...,v` in (1.2), and
after the unit shear it uses only the reflected terminal row `v+2` in
(2.2).  Therefore every diagonal Ferrers-row block is a **leading** block
of `B`.

Let `d=L+1` and let `b` be the FACE-2 order.  Note 1310 leaves only two
cases.

* If `b<=d`, the whole body determinant is, up to units and fixed signs,

  \[
                              \det B_b.           \tag{3.3}
  \]

* If `b=d+r`, the first row is complete and the second is an initial
  segment.  After the unit shear (2.4), block elimination gives

  \[
                         \det B_d\,\det B_r.      \tag{3.4}
  \]

The apparent off-diagonal density before the shear does not alter (3.4).

By Notes 1308--1309 every determinant in (3.3)--(3.4) is nonzero in all
orders.  This proves the ordinary FACE-2 body in both reflection signs.
The exceptional `k=-1` factor is the `+/-1` unit of Note 1307.

## 4. Boundary widths

The uniform folded-body inequalities begin at `L>=j+2=4`.

* At the separated endpoint `L=2s+1`, one has `a=0,b=1`; the sole FACE-2
  row is the exceptional unit already handled by Note 1307.
* The six critical clean pairs with `L=2,3` are finite base cases.  Their
  exact rational FACE-2 determinants are all nonzero and are checked by
  `tools/check-face2-small-base-cases.py`.

Thus the body nonvanishing part of FACE-2 EXTENSION is complete for every
clean critical pair.  The remaining local issue is not another body
determinant: it is the rational-face coefficient required by the
`alpha` anchor in Note 1297(4.1).

