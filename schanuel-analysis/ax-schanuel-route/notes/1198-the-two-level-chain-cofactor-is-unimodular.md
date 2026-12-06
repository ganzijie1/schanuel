# The two-level chain cofactor is unimodular

The universal residual factorization of Note 1197 leaves a purely rational
cofactor for each upper and lower collision chain.  After multiplication by
the common denominator `(1+z)^D`, and after removing the common monomial
and the common residual `R(z,x)`, these cofactors are

\[
 P_{2m-1}(z)=(2+z)^{m-1}(1+z)^m,                      \tag{1}
\]

\[
 P_{2m}(z)=(2+z)^{m-1}(1+z)^{m+1},                    \tag{2}
\]

for `1<=m<=s`.

## Unimodular cofactor theorem

Order the `2s` columns as

\[
 P_1,P_2,\ldots,P_{2s}                                \tag{3}
\]

and take coefficient rows `z,z^2,...,z^(2s)`.  Then

\[
\boxed{
 \det([z^i]P_j)_{1\le i,j\le2s}=1.}                  \tag{4}
\]

### Proof

Both factors in (1)--(2) are monic.  Hence `P_j` is monic of degree `j`.
Consequently

\[
 [z^i]P_j=0\quad(i>j),\qquad [z^j]P_j=1.              \tag{5}
\]

The matrix in (4) is upper triangular with diagonal one.  This proves
(4) over `Z`, with no genericity, prime exclusion, or sign ambiguity.
`QED`

## Consequence for the collision quotient

The common residual `R(z,x)` is a nonzero formal series with initial form

\[
                       -zx-x^2.                       \tag{6}

Multiplication by it is injective in `Q[[t,w]]`.  Therefore the `2s`
upper/lower chain differences are independent after their original
rank-one collision rows are removed.  Their normalized joint cofactor is
primitive and has determinant one.

This proves the endpoint-independence part left open in Note 1085 for the
two-level `v=0,1` system.  It also proves that these cross-level chains
introduce no arithmetic content: all denominators and nonunit factors in
the base overlap must come from the pure one-level Padé sections or from
their finite radial attachment, not from the collision cofactor itself.

## Remaining finite-radial attachment

Equation (4) concerns the formal chain module before quotienting by the
finite pure Padé kernels.  To obtain the full base rank formula

\[
 \operatorname{rank}[A_0\ A_1]=2s(2s+1)^2,            \tag{7}

one still must prove that attaching the unimodular chain cofactor to the
two pure Popov modules creates no extra finite-wall kernel.  The possible
failure is now confined to radial attachment: polynomial chain
noncancellation and its sign are completely settled.

The exact terminal profile `(1,1,2)` from Note 1196 is compatible with
(4): consecutive monic degrees supply the two single pivots, and the
initial pair (6) supplies the two-dimensional completion.  Establishing
this compatibility inside the finite Padé quotient is the next lemma.

