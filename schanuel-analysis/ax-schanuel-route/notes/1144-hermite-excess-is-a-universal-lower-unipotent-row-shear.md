# Hermite excess is a universal lower-unipotent row shear

## 1. Exact factorization of every full filtered level

Let `L_v` be the finite matrix obtained from level `v` by retaining only
Hermite excess zero.  On the output rows define the nilpotent shift

\[
 (Jy)_{Q,d}=y_{Q-1,d-2},                               \tag{1}
\]

with every row outside the finite window interpreted as zero.  Put

\[
 H_v(x)=\sum_{j\ge0}{v!S(v+j,v)\over(v+j)!}x^j
 =\left({e^x-1\over x}\right)^v.                       \tag{2}
\]

The coefficient recurrence of Note 1141 now gives the exact matrix
identity

\[
 \boxed{A_v=H_v(J)L_v.}                                \tag{3}
\]

Because `H_v(0)=1` and `J` is nilpotent, `H_v(J)` is lower unipotent and
has a finite polynomial inverse on every finite window.

Identity (3) has been checked entry by entry for every source column and
output row through `s=3`.

## 2. Positive excess always moves later in the fine output flag

If a leading coefficient occurs at `(Q,d)`, its excess-`j` copy occurs at

\[
 \boxed{(Q,d)\longmapsto(Q+j,d+2j).}                   \tag{4}
\]

Thus, when rows are ordered first by increasing `Q` and then by increasing
`d`, every positive excess moves strictly later.  It never creates an
earlier row.  This is the correct triangular direction.

The radial boundary causes no wraparound: when the target of (4) leaves
the finite row window, that term is simply zero.  Therefore `J` remains
strictly lower triangular after truncation.

## 3. Coarse radial-pair blocks need a refinement

Recall that the Ferrers block `E_k` contains two consecutive radial rows.
Positive excess need not leave this coarse block.  The smallest example is

\[
 s=2,\quad v=1,\quad E_2,
\]

where the source column `(u,a,r,v)=(6,0,0,1)` has

\[
 L_1[(Q,d)=(7,2)]=1,
 \qquad
 A_1^{(1)}[(Q,d)=(8,4)]={1\over2}.                     \tag{5}
\]

Both rows belong to `E_2`.  Hence the assertion

> the diagonal `E_k` block contains only excess zero

is false already on page two.

There is no contradiction with triangularity: `(8,4)` is later than
`(7,2)` in the fine order.  Inside an `E_k` diagonal block, positive
excess is a strictly lower-triangular nilpotent part.  It changes neither
the diagonal entries nor the block determinant once a compatible source
basis has been found.

## 4. Candidate associated-graded chart block

The active chart at `q=s-v` has

\[
 4q+2=2(2q+1)=2h_q                                    \tag{6}
\]

columns.  It can be grouped into `h_q=2q+1` pairs:

* `q+1` Bernstein-spine pairs;
* `q` arm pairs `(D_r^+,D_r^-)`.

After the earlier polynomial degrees are eliminated, the spine pairs have
unit `2 x 2` pivots and every arm pair has the unimodular block

\[
 H_{q,r}=\begin{pmatrix}r-n&r-n+1\\1&1\end{pmatrix},
 \qquad\det H_{q,r}=-1.                                \tag{7}
\]

At radial stage `k`, only

\[
 m_k=\min(k,h_q)                                       \tag{8}
\]

chart pairs should be new.  Including the two radial parities predicts an
associated-graded diagonal of size

\[
 2\cdot2m_k=4\min(k,2q+1),                             \tag{9}
\]

exactly the increment found in Note 1143.  In a packet-compatible column
order the candidate block is

\[
 \boxed{I_2\otimes
   \operatorname {diag}(G_{q,1},\ldots,G_{q,m_k}),}     \tag{10}
\]

where each `G` is either a spine unit block or an arm block (7).  Its
determinant is a unit up to sign.

Formula (10) is the correct local block candidate, but it is not yet a
proof for the common-image intersection.  The missing point is strictness
of the induced filtration on that intersection.

## 5. Why the raw leading intersection was too large

The full common-image layer is

\[
 W_{s,v}=H_v(J)\operatorname {im}L_v
 \cap\sum_{w<v}H_w(J)\operatorname {im}L_w.            \tag{11}
\]

Conjugating by `H_v(J)^{-1}` gives

\[
 H_v(J)^{-1}W_{s,v}
 =\operatorname {im}L_v\cap
  \sum_{w<v}R_{w,v}(J)\operatorname {im}L_w,           \tag{12}
\]

where

\[
 \boxed{R_{w,v}(J)=H_v(J)^{-1}H_w(J)
 =\left({e^J-1\over J}\right)^{w-v}.}                 \tag{13}
\]

Although every `R_{w,v}` is lower unipotent, the factors differ with `w`.
There is no single row operation that simultaneously turns all levels
into their raw leading matrices.  This is why

\[
 \operatorname {gr}(U\cap V)
 \ne\operatorname {gr}U\cap\operatorname {gr}V
\]

in the computations of Note 1142.

For adjacent levels the relative shear is especially explicit:

\[
 R_{v-1,v}(J)={J\over e^J-1}
 =1-{J\over2}+{J^2\over12}-{J^4\over720}+\cdots.       \tag{14}

Thus the differential that removes the extra raw intersections is governed
by Bernoulli coefficients.  Equation (14) is a concrete candidate for the
missing spectral-sequence differential, rather than an unspecified
``excess correction.''

## 6. Refined Ferrers-flag proposition

The local theorem needed for induction can now be stated more precisely:

1. refine each `E_k` by the lexicographic row order `(Q,d)`;
2. conjugate the intersection equations as in (12);
3. eliminate earlier fine rows using the relative Bernoulli shears (13);
4. prove that the remaining diagonal block is (10), while every positive
   power of `J` lies strictly below it.

If these four claims hold, the quotient

\[
 W^{(k-1)}/W^{(k)}
\]

has dimension `4 min(k,2q+1)`, and the Ferrers minor follows by block
triangular elimination.

The remaining nontrivial issue is step 3: one must prove that the relative
Bernoulli shears kill exactly the extra raw-leading intersections and do
not introduce a relation inside the unit block (10).

## 7. Verification

Run

```text
python tools/check-d2-hermite-unipotent-shear.py 1 2 3
```

The checker verifies (3) over `Q` entry by entry and exhibits the explicit
within-`E_2` counterexample (5).
