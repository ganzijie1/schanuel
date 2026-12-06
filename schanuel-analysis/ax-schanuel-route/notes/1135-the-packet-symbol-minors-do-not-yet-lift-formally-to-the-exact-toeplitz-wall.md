# The packet symbol minors do not yet lift formally to the exact Toeplitz wall

## 1. The map audited

Remove the two anchor rows and columns from the lower block of
`page_data(s,0)`.  The remaining square matrix is the exact truncated
convolution map

\[
 T_B(D):\bigoplus_{u=0}^{B-1}C_s^\sharp t^u
 \longrightarrow
 \bigoplus_{q=0}^{B-1}\langle e_2,\ldots,e_{R-1}\rangle t^q. \tag{1}
\]

It has size `B(R-2)`.  Since `det D=t^F delta(t)` with `delta(0) != 0`,
it is not invertible:
its expected rank is

\[
 B(R-2)-F.                                                   \tag{2}
\]

The exact matrices obtained directly from `page_data` have rank (2) on
pages two and three.

## 2. Explicit maximal pivots

The checker selects rows and columns once modulo `1000003`, then reuses
the identical integer labels modulo `1000033` and over `Q`.  The selected
row set has the particularly simple form

\[
 \{(q,d):2\le d\le h_s(q)\}.                                \tag{3}
\]

For `s=2`, the values of `h_2(q)`, for `q=0,...,10`, are

```text
5, 5, 7, 8, 9, 11, 12, 14, 14, 16, 16.
```

For `s=3`, the values of `h_3(q)`, for `q=0,...,18`, are

```text
7, 7, 9, 10, 11, 13, 14, 16, 17, 19,
21, 22, 24, 25, 26, 28, 28, 30, 30.
```

The corresponding source-column sets are emitted exactly, layer by layer,
as `(u,a,r,v)` labels by the checker.  Their layer cardinalities are

```text
s=2: 16,16,16,16,16,11,6,4,3,2,0
s=3: 30,30,30,30,30,30,30,30,29,14,12,11,9,7,6,5,3,2,0.
```

These are genuine maximal pivots of sizes `106` and `338`.  Their
determinants are

\[
\begin{array}{c|cc}
 &p=1000003&p=1000033\\ \hline
s=2&377273&924871\\
s=3&968464&835851
\end{array}                                                  \tag{4}
\]

Over `Q`, the first determinant is exactly

\[
 -{29\over
231129995863598676664664276381519884949913600000000000000000000000}.
                                                               \tag{5}
\]

The page-three determinant is also computed exactly by the checker.  Its
reduced numerator is

\[
-173442982842210299770072353690861313,                         \tag{6}
\]

and its denominator has 631 decimal digits; the full rational value is
printed by `--exact`.  Reducing the exact values gives both residues in
(4).

## 3. The obstruction to the proposed formal lift

Assign each intrinsic packet of Note 1134 to the source layer at which it
first occurs in the finite probe.  A column `(u,a,r,v)` has least symbol
row

\[
 (q_0,d_0)=(u+r+v,a+r+2v)                                   \tag{7}
\]

with coefficient `2^r`.  If the packet minors were already an
associated-graded Toeplitz pivot, these least rows would have to separate
all `R-2` active columns, or at least give a square full-rank initial
matrix after the declared row ordering.

They do not.  On page two, the 16 assigned columns occupy only 8 distinct
least rows and have initial rank 8.  On page three, the 30 columns occupy
only 12 distinct least rows and have initial rank 12.  For example, on
page two the row `(4,4)` is shared by

\[
(u,a,r,v)=(2,2,2,0),(3,3,1,0),(4,4,0,0),                    \tag{8}
\]

coming from three different packets.  Likewise `(5,5)` is shared by
three columns.  The checker prints every collision on both pages.

Thus the nonzero minors of `D(2)` from Note 1134 mix several Taylor
degrees.  They are not `+-1` minors of the least-monomial associated
graded map.  Higher Taylor terms are essential to the exact pivots in
Section 2; this is the concrete backflow which prevents the claimed
formal implication.

## 4. Consequence

A genuine filtered lifting lemma would be valid if one first supplied:

1. row and column weights for which the selected initial blocks are
   square and nonsingular;
2. a compatible ordering making every off-diagonal Taylor contribution
   strictly filtration-increasing;
3. packet minors in that actual associated graded, not after evaluation
   at `t=2`.

Those hypotheses have not yet been established.  The exact pivots above
prove finite maximal rank for `s=2,3`, but their irregular column tails and
nontrivial rational determinants do not presently give an all-page
Toeplitz theorem.

## 5. Verification

Run

```text
python tools/check-exact-active-toeplitz-lift.py 2 3 --exact
```

This reconstructs (1) directly from `page_data`, emits the complete row
and column label sets, checks both modular determinants, computes the
exact rational determinants, and audits every least-row collision.
