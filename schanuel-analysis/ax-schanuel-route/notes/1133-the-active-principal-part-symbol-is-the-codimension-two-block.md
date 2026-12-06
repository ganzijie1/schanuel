# The active principal-part symbol is the codimension-two block

## 1. An exact block decomposition

For a saturated-chart column `c=(a,r,v)`, its symbol is

\[
 g_c(t,w)=t^r w^{a+r}(2+tw)^r(1+tw)^{-a}
             (e^{tw^2}-1)^v .                              \tag{1}
\]

Its least possible deficit is

\[
 d_0(c)=a+r+2v.                                             \tag{2}
\]

Under the honest constraint `0<=r<=a`, exactly two chart columns have
`d_0<2`:

\[
 c_0=(0,0,0),\qquad c_1=(1,0,0).                           \tag{3}
\]

They belong to every saturated chart and satisfy

\[
 g_{c_0}=1,
 \qquad
 g_{c_1}={w\over1+tw}
          =w-tw^2+t^2w^3-\cdots .                          \tag{4}
\]

Order the deficit rows as `0,1 | 2,...,R-1` and the chart columns as
`c_0,c_1 | C_+`.  Since every column in `C_+` has least deficit at least
two, the complete square symbol has the exact form

\[
 \boxed{
 G(t)=
 \begin{pmatrix}
  I_2&0\\
  L(t)&D(t)
 \end{pmatrix}},                                           \tag{5}
\]

where `D` has size `R-2`.  More explicitly, the first column of `L` is
zero and its second column has row-`d` entry `(-t)^(d-1)` for `d>=2`.

This proves symbolically the codimension-two pattern observed in Note
1132.  It is not an RREF artifact and does not depend on a prime.

## 2. The inverse symbol uses exactly the active chart packet

Over the Laurent-series field,

\[
 G(t)^{-1}=
 \begin{pmatrix}
  I_2&0\\
  -D(t)^{-1}L(t)&D(t)^{-1}
 \end{pmatrix}.                                             \tag{6}
\]

Consequently, for every output deficit `i>=2`,

\[
 \boxed{
 G(t)^{-1}e_i=
 \binom{0}{D(t)^{-1}e_i}.}                                  \tag{7}
\]

Thus every Note 1094 principal part aimed at the deficit-two wall can be
chosen entirely in the `R-2` active chart columns.  This explains why the
finite isolated probes for `s=2,3,4` use every chart type except precisely
`c_0,c_1`.

The determinant also reduces without an extra factor:

\[
 \det G(t)=\det D(t)=t^{F_s}\delta(t),
 \qquad \delta(0)\ne0.                                     \tag{8}
\]

Hence all pole order and principal-part information relevant to positive
deficits already lives in `D^{-1}`.

## 3. Correct causal recursion

Write

\[
 D(t)=\sum_{j\ge0}D_jt^j,
 \qquad
 Y(t)=\sum_{u=0}^{B-1}Y_ut^u,
\]

with `Y_u` in the active chart space.  The lower-kernel condition is

\[
 \pi_B(DY)=0,
\]

or coefficientwise

\[
 \boxed{
 \sum_{j=0}^{q}D_jY_{q-j}=0
 \quad(0\le q<B).}                                         \tag{9}
\]

Because `D_0` is generally singular, (9) must be solved in the valuation/
Ferrers filtration, not by pretending that every coefficient step has an
ordinary inverse.  After ordering rows and columns by their initial
`t`-valuation, the active maps in this filtered recursion are exactly the
codimension-two blocks suggested by the layer counts
`1,4,9,...` in Note 1132.

For an isolated level-`m` probe one must additionally impose

\[
 [t^q]e_d^TG(t)Y(t)
 =\mathbf1_{(q,d)=(B+m,2)}
\]

on the complete actual Ferrers wall.                         \tag{10}

Equations (9)--(10) are now a square filtered Hermite interpolation
problem for `D`, with no inert `d=0,1` channels.

## 4. Remaining determinant statement

The block decomposition proves neither the required filtered pivots nor
their signs.  The remaining local theorem is:

> After the valuation-compatible Ferrers ordering, every active minor used
> to solve (9)--(10) is nonzero over the rationals, and its sign after the
> prescribed column permutation is controlled uniformly in `s,m`.

This is the precise point at which the rational-curve Hermite/Ferrers
determinant theorem requested earlier would close the principal-part
backflow.  The global determinant (8) is insufficient: it does not by
itself imply nonvanishing of all filtered subminors.

## 5. Scope

The result here is unconditional and all-order: it identifies the exact
active symbol and removes the two irrelevant chart directions.  It does
not yet prove the higher-level `d=2` coloop.  That requires the filtered
minor theorem in Section 4, or an equivalent explicit recursion for the
tail of `D^{-1}`.

The identity `det G=det D` in (8) is purely the block-triangular determinant
of (5); the valuation `t^(F_s)delta(t)` is inherited from the already proved
full-symbol determinant theorem of Note 1094.  The finite checker audits the
anchor columns and the zero upper-right block, not a new independent proof
of that determinant theorem.
