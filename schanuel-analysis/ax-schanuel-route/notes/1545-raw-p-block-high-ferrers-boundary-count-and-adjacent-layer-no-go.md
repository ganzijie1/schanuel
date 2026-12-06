# Note 1545. Raw p-block pivots do not stay near the high Ferrers boundary

This note starts with the raw initial-term formula of Note 1541 and gives
an exact layer-by-layer count of the initials which survive in a target
high Ferrers window.  It also records a negative conclusion which is easy
to miss: already for the first horizontal difference, the initials outside
the target staircase are not an `O(h)` boundary error.  They have the same
order as the whole high window, and allowing the two adjacent `v`-layers
does not repair the resulting Hall failure.

## Ferrers windows and the raw map

Write

\[
 \tau_D=\left\lfloor{(D+2)^2\over4}\right\rfloor,
 \qquad
 \mathcal O_D=\{(q,v):0\le v\le D,\ 0\le q<\lambda_v^{(D)}\}.
\]

For an arbitrary cutoff `T`, put

\[
 H_{D,T}=\{(q,v)\in\mathcal O_D:q+v\ge T\}.                 \tag{1}
\]

Let `p>D`, `0<=r<p`, and write `q=ap+b`, `0<=a,b<p`.  Note
1541 gives the raw initial exponent

\[
 \phi_{p,r}(q)=
 \begin{cases}
 (a-r+d)p+b-d,&r\le a+b,\quad d=\min(b,r),\\
 \bot,&r>a+b.
 \end{cases}                                             \tag{2}
\]

The coefficient at this exponent is a `p`-unit.  For a target
`H_{D-r,T'}`, the predicted cell survives without Ferrers reduction if
and only if

\[
 v\le D-r,qquad
 \max(0,T'-v)\le\phi_{p,r}(q)<\lambda_v^{(D-r)}.          \tag{3}
\]

Thus (3), rather than merely `r<=a+b`, is the exact raw-pivot gate.
Using the intrinsic target high window means

\[
 h_n=\lceil n^{2/3}\rceil+1,qquad
 T_n=\tau_n-h_n,qquad T'=T_{D-r}.                       \tag{4}
\]

The formulas below also apply to the shifted cutoff `T-r` or any other
chosen `T'`.

## Exact all-parameter layer count

Fix a source layer `v` and set

\[
 L=\max(0,T-v),\quad U=\lambda_v^{(D)}-1,
 \qquad
 A=\max(0,T'-v),\quad B=\lambda_v^{(D-r)}-1.             \tag{5}
\]

An interval is understood to contribute zero points when its left end is
larger than its right end.  For each `a`, restrict `b` first to

\[
 I_a=[0,p-1]\cap[L-ap,U-ap].                             \tag{6}
\]

There are two disjoint branches.

* If `b>=r`, then `phi_(p,r)(ap+b)=ap+b-r`.  Its surviving `b`'s are

\[
 I_a\cap[r,p-1]\cap[A-ap+r,B-ap+r].                      \tag{7}
\]

* If `b<r`, then raw existence requires `b>=r-a` and
  `phi_(p,r)(ap+b)=(a-r+b)p`.  Its surviving `b`'s are

\[
 I_a\cap[0,r-1]\cap[r-a,r-a]
       +[\lceil A/p\rceil,\lfloor B/p\rfloor],           \tag{8}
\]

where the last expression denotes the interval
`[r-a+ceil(A/p),r-a+floor(B/p)]`.

Consequently the number of raw initials in layer `v` which survive in
the target high staircase is exactly the sum of the cardinalities of
(7) and (8) over

\[
 \lfloor L/p\rfloor\le a\le\lfloor U/p\rfloor.          \tag{9}
\]

The number of existing raw initials is obtained from (6) by imposing
only `b>=r-a`.  Hence

\[
 N_v^{\rm outside}=N_v^{\rm raw}-N_v^{\rm survive}       \tag{10}
\]

is an exact all-`D,p,r,T,T'` count, with no matrix computation.  The
checker verifies (7)--(10) against direct enumeration.

## The exact Hall condition for raw initials

For a selected source set `C`, join `(q,v)` to its one predicted target
cell `(phi_(p,r)(q),v)` when (3) holds.  This is a functional bipartite
graph.  Hall's condition is therefore equivalent to the following two
elementary requirements:

\[
 \begin{split}
 &\phi_{p,r}(q)\ne\bot\text{ and (3) holds for every }(q,v)\in C,\\
 &\#\{(q,v)\in C:(\phi_{p,r}(q),v)=(Q,V)\}\le1
   \quad\text{for every target }(Q,V).                  \tag{11}
 \end{split}
\]

The possible collisions are also explicit.  A target exponent with
nonzero residue modulo `p` has at most one preimage.  For `Q=Ap`, the
possible preimages have

\[
 q=(A+r-b)p+b,qquad 0\le b\le r,                       \tag{12}
\]

subject to the digit and source-window bounds.  Thus all nontrivial raw
collisions occur at target multiples of `p` and have multiplicity at
most `r+1`.

If one formally permits compensation in the same or adjacent layers,
the edge set becomes

\[
 (q,v)\longmapsto
 \{(\phi_{p,r}(q),w)\in H_{D-r,T'}:|w-v|\le1\}.          \tag{13}
\]

For each fixed target exponent this is an interval bigraph.  Its exact
Hall test is the ordinary neighborhood inequality

\[
 \#X\le\#N(X)                                             \tag{14}
\]

for every source interval (equivalently, the greedy interval-matching
test used by the checker).  Notice that (13) is only a capacity test: it
does not assert that Newton reduction has a nonzero coefficient in an
adjacent layer.

## First difference: the outside set is not `O(h)`

Take the intrinsic source and target cutoffs (4), and put `r=1`.  Then

\[
 \phi_{p,1}(q)=
 \begin{cases}
 q-1,&p\nmid q,\\
 q-p,&p\mid q.
 \end{cases}                                             \tag{15}
\]

For every `D>=20`, put `d=floor(D/2)` and `h=h_D`.  The elementary
inequality

\[
 d\ge h+1                                                  \tag{16}
\]

holds.  Substitution of the two parity formulas for the central Ferrers
lengths gives, for every active source layer,

\[
 \max(0,T_D-v)-1\ge\lambda_v^{(D-1)}.                    \tag{17}
\]

For example, when `D=2d`, the least slack occurs at `v=1` and is
`d-h-1`; when `D=2d+1`, the least slack occurs at `v=2` and is again
`d-h-1`.  Therefore every source exponent not divisible by `p` has its
raw initial strictly to the right of the complete target staircase,
independently of the target cutoff.

Each active source row has at most `h+1<p` cells, so it contains at most
one multiple of `p`.  If `A_D(h)` is the number of active rows, (17)
therefore gives the uniform lower bound

\[
 \boxed{
 N^{\rm outside}_{D,p,1}\ge |H_{D,T_D}|-A_D(h)
 =\Theta(h^{3/2})=\Theta(D).}                            \tag{18}
\]

Indeed the exact tail lengths are

\[
\begin{array}{c|c}
D=2d&n_0=h,\quad n_{2j-1}=h-(j-1)^2,\quad
                    n_{2j}=h+1-(j-1)^2,\\
D=2d+1&n_{2j}=h-j(j-1),\quad
                    n_{2j+1}=h+1-j(j-1),
\end{array}                                               \tag{19}
\]

while they are positive.  Formula (19) proves the asymptotic statement
in (18) directly.  Since `h=Theta(D^(2/3))`, the outside count is not
`O(h)`.

There is also a direct adjacent-layer obstruction.  The top source row
contains `h` cells.  By (16), every one of its nonmultiples has

\[
 \phi_{p,1}(q)=q-1\ge\tau_{D-1},                         \tag{20}
\]

whereas every target row has width at most `tau_(D-1)`.  At most one top
row exponent is a multiple of `p`, so at least `h-1` source columns have
empty neighborhood even if every target `v`-layer, not merely the two
adjacent layers, is allowed.  Thus adjacent-`v` Hall compensation is
impossible.

## Minimal relevant counterexample

The smallest degree with a prime `D<p<T_D` already gives an isolated
column:

\[
 D=5,\quad h_5=4,\quad T_5=8,\quad p=7,\quad r=1.
\]

The source cell `(q,v)=(10,0)` lies in `H_(5,8)`, but

\[
 \phi_{7,1}(10)=9.
\]

The intrinsic target is `H_(4,5)`, and its first two row widths are
`lambda_0^(4)=9`, `lambda_1^(4)=8`.  Since standard exponents satisfy
`q<lambda_v`, the cell `(9,0)` is outside and `(9,1)` is outside as
well.  This source column has no same-layer or adjacent-layer edge, so
Hall fails on the singleton set containing it.

The conclusion is sharp for the raw strategy: Note 1541's unit initial
term is useful only after a separately proved in-staircase condition.
On the actual high window, boundary reduction is a main-order phenomenon,
not an `O(h)` correction.  Any successful multi-level theta argument
must use the full Newton normal form or higher filtered differentials; it
cannot be completed by matching raw initials and repairing a few adjacent
layers.

`tools/check-raw-p-block-high-ferrers-boundary.py` checks the exact count,
the functional and adjacent Hall tests, the minimal counterexample, and
the inequalities behind (17)--(20).
