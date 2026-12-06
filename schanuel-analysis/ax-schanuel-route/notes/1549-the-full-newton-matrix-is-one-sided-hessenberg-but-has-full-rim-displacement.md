# Note 1549. The full Newton matrix is one-sided Hessenberg but has full rim displacement

Note 1548 constructs the exact high-window matrix of the first horizontal
difference by triangular Newton--Groebner reduction.  This note tests the
next possible uniform structures: block Hessenberg width, displacement
rank, and an adjacent-degree Schur-complement recursion.

There is one positive all-degree result.  In central Newton coordinates the
matrix is one-sided block Hessenberg.  The opposite bandwidth is not fixed,
however, and both natural displacement operators have large rank in every
computed degree.  Thus the exact normal form does not reduce to a
constant-band or constant-displacement-rank matrix.

## 1. The matrix and its layer blocks

Let

\[
 M_D=P_{H_{D-1,T_{D-1}}}\,
 E_{D-1}^{-1}d_KE_D\big|_{H_{D,T_D}},                    \tag{1.1}
\]

and use central Newton bases on source and target.  A source column is
labelled `(q,v)` and a target row `(Q,w)`.  Write `M_D[w,v]` for the
corresponding rectangular layer block.

For the source central order put

\[
 N_v^{(D)}(S)=\prod_{u<v}(S-\sigma_u^{(D)}).
\]

The horizontal target has physical `S`-nodes
`1+sigma_0^(D-1),...,1+sigma_(D-1)^(D-1)`; denote its Newton polynomials by
`\widetilde N_w^(D-1)`.

## 2. An all-D one-sided Hessenberg theorem

The two central orders interlace by adjacent exchanges.  More precisely,
the first `v-1` nodes in the source and shifted target orders have the same
set, while their possible `v`-th nodes differ.  Consequently

For `v<=D-1` this gives

\[
 \boxed{
 N_v^{(D)}=\widetilde N_v^{(D-1)}
             +a_{D,v}\widetilde N_{v-1}^{(D-1)}}         \tag{2.1}
\]

for an integer `a_(D,v)`, with the second term omitted at `v=0`.
For `v=D`, reduction by the target vertical polynomial leaves only a
multiple of `\widetilde N_(D-1)`, so the same lower-layer bound holds.
This identity can also be read directly from the even and odd central
orders; when the first `v` node sets agree, `a_(D,v)=0`.

The target Groebner relation beginning in layer `w` has the triangular
form

\[
 G_w=Q_{\sigma_w}(K)\widetilde N_w+
             \sum_{u>w}c_{w,u}(K)\widetilde N_u.         \tag{2.2}
\]

Monic reduction by (2.2) can leave a term in layer `w` or move it to a
higher layer, but it never creates a lower layer.  Combining (2.1) and
(2.2) proves

\[
 \boxed{M_D[w,v]=0\quad\text{whenever }w<v-1.}           \tag{2.3}
\]

This is an all-`D` theorem, not an inference from the scan.  Projection to
the high window only deletes rows and columns, so it preserves (2.3).

Thus the full normal form has one subdiagonal of layer blocks.  It is not,
however, a fixed two-sided band.

## 3. The opposite width grows

The exact block envelopes for the first degrees are

\[
\begin{array}{c|rrrrrrrrr}
D&2&3&4&5&6&7&8&9&10\\ \hline
\min(w-v)&-1&-1&-1&-1&-1&-1&-1&-1&-1\\
\max(w-v)&1&2&3&4&5&6&5&6&7.
\end{array}                                             \tag{3.1}
\]

In every displayed degree, a column in source layer `v=0` reaches the
last target layer occurring in (3.1).  For example,

\[
 D=10:\qquad (q,v)=(31,0)\longmapsto (Q,w)=(17,7)
\]

with nonzero coefficient in the exact rational normal form.

There is a rigorous upper bound on this width.  The active high-window
layers are exactly those for which the tail lengths in Note 1545 are
positive, so their number is

\[
 O(\sqrt h)=O(D^{1/3}).                                  \tag{3.2}
\]

Hence the upper block width is `O(D^(1/3))`.  The data (3.1) attain the
entire available active-layer envelope and suggest a matching
`Theta(D^(1/3))` lower bound.  Nonvanishing of the extreme block for every
`D` has not been proved, so the lower bound remains a conjecture rather
than an all-degree theorem.

The first strict failures of narrower patterns occur immediately:
`D=2` already has a non-interval column support, and `D=3` has a block at
distance two.  Thus neither scalar bandedness nor block tridiagonality is
available.

## 4. K- and layer-displacement ranks

Let `J_K` be the truncated shift

\[
 e_{q,v}\longmapsto e_{q+1,v}
\]

when both cells belong to the relevant high window, and let `J_v` be the
analogous truncated layer shift `e_(q,v)->e_(q,v+1)`.  For the rectangular
matrix define

\[
 \nabla_K(M_D)=J_K^{\rm tar}M_D-M_DJ_K^{\rm src},
 \qquad
 \nabla_v(M_D)=J_v^{\rm tar}M_D-M_DJ_v^{\rm src}.        \tag{4.1}
\]

Exact rational ranks are

\[
\begin{array}{c|rrrrrrrrr}
D&2&3&4&5&6&7&8&9&10\\ \hline
\operatorname {rank}\nabla_K&4&9&17&20&23&28&27&28&34\\
\operatorname {rank}\nabla_v&2&9&13&18&19&26&24&28&30.
\end{array}                                             \tag{4.2}
\]

The target sizes are respectively

\[
 4,9,17,20,23,28,29,28,36.                              \tag{4.3}
\]

Thus the `K`-displacement is full row rank through `D=7` and at `D=9`,
and misses full row rank by only two at `D=8,10`.  The layer displacement
also grows rather than stabilizing.  In particular the usual rank-one,
rank-two, or any comparably small Toeplitz/Hankel displacement is already
strictly excluded in the first few degrees.

Table (4.2) is exact finite evidence.  It strongly contradicts a fixed
displacement-rank ansatz, but it is not by itself a proof that the ranks
are unbounded for all `D`.

## 5. Adjacent-D rim displacement and the Schur route

Absolute exponents are the wrong coordinates for comparing `D` and
`D-1`, because the Ferrers boundary moves.  Use instead the rim deficit

\[
 a=\lambda_v^{(D)}-1-q.                                 \tag{5.1}
\]

Restrict `M_D` and `M_(D-1)` to their common `(a,v)` source and target
labels, and subtract.  Call this common-core difference `Delta_D`.  Its
exact dimensions and ranks are

\[
\begin{array}{c|c|c|c}
D&\#\text{rows}&\#\text{columns}&\operatorname {rank}\Delta_D\\ \hline
3&4&9&4\\
4&9&15&9\\
5&15&17&15\\
6&17&20&17\\
7&20&23&20\\
8&23&23&23\\
9&23&25&23\\
10&25&29&25.
\end{array}                                             \tag{5.2}
\]

Every common-core displacement in (5.2) has full row rank.  Therefore the
passage from `D-1` to `D` is not a low-rank border update even after the
natural Ferrers-rim alignment.  A fixed-size Schur complement cannot be
obtained by retaining the old common core and adding a bounded-rank
correction: the correction already changes every row direction.

This is the sharp finite obstruction to the most natural adjacent-degree
recursion.  As with (4.2), full row rank for every `D` is not claimed.

## 6. Consequence for a parameterized Popov proof

The exact normal-form model leaves one usable structural theorem:

\[
 \text{one subdiagonal, with an upper active-layer width }O(D^{1/3}).
                                                               \tag{6.1}
\]

This supports a growing-block Popov or block-subresultant formulation, but
not a constant-order scalar recurrence.  Any viable all-degree proof must
allow the state size to grow at least with the active Newton-layer packet,
unless a further non-coordinate compression is found.

What is proved for all `D` here is (2.3) and the upper bound (3.2).  What is
proved only degree by degree is the extreme-block nonvanishing, the ranks
(4.2), and the full rim displacements (5.2).  Consequently this note does
not yet give the desired all-`D` maximal-minor recurrence; it identifies
the minimum block scale on which such a recurrence must operate and rules
out the natural constant-rank alternatives in the exact tested range.

`tools/check-newton-high-window-displacement.py` verifies the bidiagonal
Newton transition, block envelopes, exact rational displacement ranks, and
the rim-aligned adjacent-degree differences.
