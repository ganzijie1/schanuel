# The normal cone controls only the degree-bounded part of the leaf jet

## 1. The intrinsic comparison that really exists

Let `X` be smooth, let `V subset X` have ideal sheaf `I`, and let
`delta_1,...,delta_n` be the logarithmic derivations defining the translated
exponential leaf.  A differential operator of order `r` made from these
derivations satisfies

\[
                 P(I^s)\subset I^{s-r}\qquad(s\ge r).       \tag{1}
\]

Indeed, each application of a derivation lowers the `I`-adic order by at
most one, by Leibniz.  Consequently, if two lifts `g,g' in I^d` represent
the same normal-cone symbol in `I^d/I^(d+1)`, then

\[
 (P(g)-P(g'))|_V=0\qquad\text{for every }\operatorname{ord}P\le d. \tag{2}
\]

Thus the normal symbol intrinsically determines its leaf derivatives only
through order `d`.  Equivalently, it determines the rows `|alpha|<T` only
in the range `T<=d+1`.

## 2. Sharp failure at the next derivative

The bound is exact already for `X=A^1`, `V={0}`, `I=(z)`, and
`delta=d/dz`.  The functions

\[
                         g=z^d,\qquad g'=z^d+c z^{d+1}       \tag{3}
\]

have the same class in `I^d/I^(d+1)`.  Their derivatives agree at zero
through order `d`, whereas

\[
 \left.\delta^{d+1}(g'-g)\right|_0=c(d+1)! .               \tag{4}
\]

Hence neither the normal cone `gr_I O_X`, the Rees special fibre, nor the
cofactor line can recover the next jet without additional lifting data.
This is precisely the variable-change defect in Note 1379: replacing a
normal equation by `f'=B(x)f` preserves the conormal frame at leading order,
but derivatives beyond its normal degree see derivatives of `B`.

## 3. Consequence for the superlinear interpolation window

The columns of the chosen matrix `M_(D,T)` have normal degrees at most `D`,
while its useful range is

\[
                   T\asymp D^{1+1/n}.                     \tag{5}
\]

For large `D`, (5) lies strictly beyond `D+1`.  Therefore the normal cone
and its singularity-theoretic invariants cannot, by themselves, define the
full matrix in the superlinear range.  They do intrinsically explain the
first cofactor member and the order-doubling statement of Note 1377, but
not the all-order Hermite kernel.

There is an intrinsic larger object: the completed formal neighbourhood
`O_X^hat_I` equipped with the leaf derivations and its sheaf of principal
parts.  However, recovering the finite space of `binom(D+n+1,n+1)` columns
used in Note 1379 requires a compatible splitting/lift of normal symbols
into that formal neighbourhood.  Such a splitting is extra data; it must
also be algebraic over `K` and height-controlled before it can help the
arithmetic argument.

## 4. What singularity theory can and cannot supply

Singularity theory remains useful for:

1. identifying the intrinsic excess/cofactor line;
2. proving the `I`-adic order gain and its stability under changing lifts;
3. organizing the full formal jet problem by Rees algebras, principal
   parts, and filtered `D`-modules.

It does not presently supply the missing arithmetic bridge.  The new exact
target is a `K`-algebraic, height-controlled splitting of a sufficiently
large part of the normal filtration into the leaf-principal-parts module,
or a determinant-line construction independent of such a splitting.  Any
claim based only on the normal cone is capped at the linear range `T<=D+1`
and cannot explain the superlinear dimension surplus.

## 5. Verification

`tools/check-normal-cone-jet-cutoff.py` verifies (3)--(4) exactly for a
range of degrees and checks the asymptotic separation `T_D>D+1` in the
jet-count windows where it first occurs.
