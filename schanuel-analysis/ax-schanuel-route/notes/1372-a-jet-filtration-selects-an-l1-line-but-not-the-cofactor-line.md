# A jet filtration selects an L=1 exit line, but not yet the cofactor line

## 1. Exact result in the fixed amplitude presentation

Retain the notation of Note 1369.  For `L=1`, the exact identification

\[
                 H_{\rm exit}\simeq\ker A
\]

has dimension two, and reflection acts as `-1` on the whole space.  Give a
coordinate `(i,j,a,b)` the logarithmic jet weight `a+b`, and let `F_d` be
the coordinate subspace spanned by weights at most `d`.  Exact rational
row reduction gives

\[
 \dim(\ker A\cap F_d)=0,0,0,1,2\qquad(d=0,1,2,3,4).       \tag{1}
\]

Thus the first nonzero filtered piece

\[
                   \ker A\cap F_3                         \tag{2}
\]

is a unique line.  The slightly finer weight `i+j+a+b` gives dimensions
`0,0,0,0,1,2` and selects the same line at weight four.  These are exact
statements for the chosen `L=1` amplitude matrix, not numerical evidence.

This improves the parity-only situation of Note 1369: once the jet
filtration is declared part of the structure, there is a distinguished
target line to which a one-dimensional cofactor source could map.

## 2. Coordinate support selects a different line

The two-dimensional kernel can be projectivized as `[u+t v]`.  The support
can drop only at the finitely many ratios `t=-u_r/v_r` (and at infinity),
so exhaustive exact enumeration is possible.  It shows:

* the minimum coordinate support is four;
* exactly one projective line attains that minimum;
* the filtered line (2) has support ten;
* the two selected lines are distinct.

Therefore `lowest jet order` and `sparsest representative` do not reinforce
one another; they make incompatible selections.  Sparsity depends on the
chosen coordinate basis and is not preserved by general filtered changes of
presentation.  It is consequently weaker evidence for a cofactor transport.

## 3. Parity alone has a genuine naturality obstruction

There is also a basis-free obstruction explaining why reflection could not
have selected a line.  Let `H` be a two-dimensional rational vector space
on which the reflection is `R=-I`.  Then

\[
                 \operatorname {Aut}(H,R)=GL_2(\mathbb Q). \tag{3}
\]

This group has no invariant line.  For example, the swap
`[[0,1],[1,0]]` and the shear `[[1,1],[0,1]]` both commute with `R`; the
shear's only rational eigenline is `<(1,0)>`, which the swap does not
preserve.

The same statement lifts to the chain level when no additional structure is
fixed.  Over `Q`, split a finite chain complex equivariantly into homology
representatives and contractible summands.  Since `R=-I` on this homology
summand, every element of `GL_2(Q)` can be applied there and extended by the
identity on the contractible summands.  Hence degree and reflection parity
alone cannot functorially select a class.  The filtration in (1) evades this
obstruction precisely because it is extra structure and its first nonzero
piece is already a line.

## 4. Failure of the naive window transition

A target line for one fixed window is not yet a universal cofactor line.
Both apparent selectors fail the most immediate `L=1 -> L=2` comparison:

* zero-extending the filtered vector to the `L=2` coordinate box gives an
  amplitude residual with support 140;
* zero-extending the sparse vector gives residual support 106;
* truncating the unique `L=2` kernel vector to the `L=1` coordinates does
  not land in the `L=1` kernel.

This does **not** prove that every corrected window-transition map is
impossible.  It proves only that coordinate inclusion/truncation is not such
a map.  A genuine transport theorem would have to construct correction
terms and prove compatibility with changes of amplitude presentation.

## 5. Status

**Theorem in the fixed rational model:** the lowest-jet filtration uniquely
selects an odd `L=1` exit line; parity alone cannot; minimum support uniquely
selects a different line; and neither line is stable under the naive window
maps.

**Not proved:** that the filtered line is the image of the Jacobian cofactor
line, that it is invariant under all admissible amplitude-coordinate
changes, or that corrected `L=1 -> L=2` transport exists.  Thus (2) is the
best present candidate, not an identification of the universal cofactor
class.

Run

```text
python tools/check-l1-exit-line-selectors.py
```

The checker performs all rank, support, reflection, and window residual
computations over `Q`.
