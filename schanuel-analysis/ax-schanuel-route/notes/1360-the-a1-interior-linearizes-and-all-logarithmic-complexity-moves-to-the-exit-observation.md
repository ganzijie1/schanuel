# The A1 interior linearizes and all logarithmic complexity moves to the exit observation

## 1. Finite logarithmic coordinates are exact, not asymptotic

Let

\[
J_B^U=\mathbf Q[U]/(U^B),\qquad J_B^x=\mathbf Q[x]/(x^B),
\]

and define

\[
T_B:J_B^x\longrightarrow J_B^U,qquad
x\longmapsto X(U)=\log(1+U).
\]

In the monomial bases, the column of `x^a` is the truncation of
`X(U)^a`.  This matrix is upper triangular with diagonal one, hence is an
isomorphism over `Q`.  If `N_x` is multiplication by `x` and `M_X` is
truncated multiplication by `X(U)`, then the exact intertwining identity is

\[
M_XT_B=T_BN_x.                                      \tag{1}
\]

There is an identical map for `y -> Y(V)=log(1+V)`, and their tensor product
linearizes the entire rectangular interior `J_B^U tensor J_B^V`.

## 2. Consequence for the A1 matrix factorization

Over the finite jet algebra, conjugating the pulled-back matrices

\[
\Phi_{X,Y}=\begin{pmatrix}z&M_X\\M_Y&z\end{pmatrix},
\qquad
\Psi_{X,Y}=\begin{pmatrix}z&-M_X\\-M_Y&z\end{pmatrix}
\]

by `T_B tensor T_B` gives the linear monomial matrices with `N_x,N_y`.
Thus the higher logarithmic terms do not create a new interior singularity.
The completed singularity is still the rational double point

\[
z^2-xy=0,                                           \tag{2}
\]

and its standard rank-two matrix factorization is an exact normal form for
the interior finite jets as well.

This sharpens Note 1357.  Its higher differentials are real in a fixed
`U,V` filtration, but they are coordinate effects inside the box and can be
resummed exactly by `T_B`.

## 3. Why the boundary does not disappear

Let

\[
E_X=(1-\tau_B)X\tau_B
\]

be the logarithmic overflow map.  The coordinate change does not preserve
the chosen exterior observation.  After linearizing the source, the actual
boundary map is

\[
\widetilde E_X=E_XT_B,                              \tag{3}
\]

and similarly for `Y`.  Formula (3) is generally a dense Cauchy--Stirling
tail, not the single monomial edge produced by multiplication by `x` in an
`x`-adapted window.  Equivalently, truncation commutes with the finite jet
coordinate change, while the embedding of the jet into the retained exit
space does not.

Therefore the windowed A1 problem splits canonically into:

1. a universal monomial A1 interior complex;
2. an explicit logarithmic exit observation `E_X T_B, E_Y T_B`;
3. the central Ferrers row observation and earlier-face quotient.

Only items 2 and 3 can carry the first amplitude defect.  Singularity
theory controls item 1 and supplies the finite MCM normal form, but the
remaining nonvanishing theorem is an interpolation/total-positivity theorem
for the transformed exit observations.

## 4. Precise reduction target

The desired uniform theorem can now be stated without an ambiguous spectral
sequence degeneration claim:

> After conjugating every interior amplitude block by the tensor jet map
> `T_B tensor T_B`, the induced map from the monomial A1 circuit homology to
> the retained Ferrers exit observations has the predicted maximal rank.

This is equivalent to the original logarithmic window problem because all
`T_B` are invertible over `Q`.  It also explains why a proof using only the
classification of A1 maximal Cohen--Macaulay modules cannot finish the
argument: that classification forgets the nonexact observation functor in
(3).

## 5. Verification

`tools/check-log-jet-conjugacy.py` verifies triangular invertibility, (1),
its two-variable tensor version, and the nontrivial transformed exit tail for
finite `B`.
