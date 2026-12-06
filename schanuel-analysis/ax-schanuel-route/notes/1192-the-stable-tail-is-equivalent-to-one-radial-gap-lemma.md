# The stable tail is equivalent to one radial-gap lemma

Fix `s,v`, put

\[
 q=s-v,\qquad h=2q+1,
 \qquad G={s(s+1)\over2}-{q\choose2},
\]

and let `E_1,...,E_G` be the relative Ferrers stages.  Their radial
positions are

\[
 Q_k=B-2G+2(k-1),                                    \tag{1}
\]

and `E_k` uses the two radial fibres `Q_k,Q_k+1`.  Starting at `k=h`,
all stages have the constant size `4h`.

## 1. Radial-gap lemma

Let

\[
 W_v=\operatorname{im}A_{<v}\cap\operatorname{im}A_v
\]

inside the complete finite lower-row space.  The single statement needed
for the stable tail is

\[
\boxed{
 y\in W_v,\quad y|_{E_1\sqcup\cdots\sqcup E_{h-1}}=0
 \quad\Longrightarrow\quad
 y(Q,d)=0\ \text{for every }Q<Q_h\text{ and every }d.} \tag{RGL}
\]

This is stronger than vanishing on the `4h` predecessor-defect rows of
Note 1191: it says that the complete common image has a genuine radial
valuation gap, not merely a Ferrers-shaped gap.

## 2. RGL closes every saturated stage

Assume RGL and suppose the first saturated restriction

\[
 \beta_h:\ker(E_1,\ldots,E_{h-1})\cap W_v
          \longrightarrow \mathbb Q^{E_h}             \tag{2}
\]

is onto.  Choose a section `Y` of (2).  Let `T_B` and `S_B` be the finite
source and target translations of Note 1191.  The formally verified
Toeplitz identity gives

\[
 A T_B^r=S_B^r A.                                     \tag{3}
\]

Hence `S_B^rY` is still a common image and its restriction to `E_(h+r)`
is the same invertible `4h x 4h` matrix as the restriction of `Y` to
`E_h`.

It remains to check the older stages.  If `i<h+r`, then every radial
coordinate `Q` in `E_i` satisfies

\[
 Q-2r\le Q_{h+r-1}+1-2r=Q_h-1.                       \tag{4}
\]

RGL therefore gives `(S_B^rY)(Q,d)=0`.  Thus `S_B^rY` is a section of
stage `h+r`.  We have proved:

> **Stable-tail reduction theorem.**  RGL plus surjectivity of the first
> saturated stage implies surjectivity of every later stage.  No new
> determinant, cap correction, or stage-by-stage choice is required.

This is an all-order implication.  Its finite translation identity is
machine-checked in
`lean_checks/FiniteToeplitzTranslationCheck.lean`.

## 3. Exact and modular evidence for RGL

The checker now forms the actual common-image relation, successively kills
the first `h-1` Ferrers stages, and then restricts the entire surviving
space to **all** rows with `Q<Q_h`.  The resulting matrix has rank zero in
the following computations.

Exact over `Q`:

| `(s,v)` | `q` | `Q_h` | lower-row matrix shape | rank |
|---:|---:|---:|---:|---:|
| `(2,1)` | 1 | 9 | `144 x 42` | 0 |
| `(3,2)` | 1 | 11 | `330 x 190` | 0 |
| `(3,1)` | 2 | 17 | `510 x 84` | 0 |

Over `F_1000003`, the same rank is zero for

\[
 (s,v)=(3,2),(4,3),(3,1),(4,2),(4,1),                \tag{5}
\]

covering `q=1,2,3`.  For the same pages, direct repeated translation of
one first-saturated section has relation-defect rank zero, old-stage
leakage rank zero, and new-stage rank `4h` at every later stage.

These calculations prove the displayed finite instances, not RGL for all
`s,v` in characteristic zero.

## 4. Remaining proof target inside the local problem

RGL is a row-span statement on the intersection, not on either Hermite
level separately.  Indeed, imposing the same head zeros on only
`im(A_v)` or only `im(A_<v)` leaves predecessor-defect ranks `4h` in all
tested pages.  The vanishing is created by the common-image equation.

Equivalently, RGL says that, modulo the common-image relation, every
complete row functional with `Q<Q_h` belongs to the span of the first
`h-1` Ferrers restrictions.  The canonical arm flags of Note 1139 and the
complete Hermite-depth packet of Note 1118 provide the expected unit
diagonal blocks.  What remains is to order those blocks so that no higher
Hermite-excess path flows backwards across the radial cut.  This is now a
finite head theorem of width `h=2q+1`; the stable tail itself is closed
conditionally by the theorem above.

