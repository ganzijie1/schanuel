# The weighted mixed-difference cone contracts exactly to an axis boundary pairing

Let `D=Delta_m tensor Delta_n` on the `(M+1) by (M+1)` vertex grid and let
\[
 W=\operatorname{diag}(2^m3^n-1).                   \tag{1}
\]
Consider the integral saddle matrix
\[
 \mathcal B_M=
 \begin{pmatrix}
 W&D^t\\D&0
 \end{pmatrix}.                                    \tag{2}
\]
This is the simplest mapping cone that records the resonance weights before
contracting the full-area mixed-difference block.

## 1. Integral boundary basis

The kernel of `D` is
\[
 \ker D=\{f_{mn}=r_m+s_n\}.                         \tag{3}
\]
Choose the integral basis `K` consisting of all row indicators and all
column indicators except one redundant column.  It has `2M+1` columns.

The two complementary lattices have equal Gram covolume:
\[
 \det(K^tK)=\det(DD^t).                             \tag{4}
\]
For this grid both sides equal `(M+1)^{2M}`.  Consequently there is no
hidden saturation factor when the interior is eliminated.

## 2. Exact saddle determinant

Block elimination over `Q`, combined with (4), gives the integral identity
\[
 \boxed{\det\mathcal B_M
 =(-1)^{M^2}\det(K^tWK).}                            \tag{5}
\]
The checker verifies (4)--(5) exactly through `M=6`.

The matrix `K^tWK` is an explicit weighted row--column pairing:

- its row--row block is diagonal with entries `sum_n W_mn`;
- its column--column block is diagonal with entries `sum_m W_mn`;
- its cross block consists of the individual weights `W_mn`.

Thus a cone of dimension `(M+1)^2+M^2` contracts to dimension `2M+1`.
Only an axis boundary survives, exactly as predicted by Note 2351.  This is
the required positive-area cancellation of the cubic cell ledger.

## 3. Lattice still to be changed

Matrix (2) is written in the free node lattice, where `W` is diagonal.
That lattice treats nodes that collide modulo `p` as independent reduced
points and therefore misses the nilpotent interpolation jets of Note 2359.

Let `V=V_2 tensor V_3` be the integral evaluation/Vandermonde matrix.  The
companion/Newton version of the cone must use the moment form
\[
 V^tWV                                             \tag{6}
\]
and the boundary map `DV`, followed by saturation by the exact Smith index
of `V`.  Over `Q` this is congruent to (2), but integrally the comparison
index is precisely where modular node collisions and mixed jets live.

The next audit is therefore exact and finite: compute the Smith form of the
moment saddle cone
\[
 \begin{pmatrix}V^tWV&(DV)^t\\DV&0\end{pmatrix}     \tag{7}
\]
and divide out only the proven comparison-lattice index.  The surviving
p-primary invariants must match the collision nullities from Note 2359.

Checker: `tools/check-note2360-saddle-cone-boundary-determinant.py`.
