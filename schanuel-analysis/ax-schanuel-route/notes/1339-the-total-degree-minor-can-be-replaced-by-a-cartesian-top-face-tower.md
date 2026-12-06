# The total-degree minor can be replaced by a Cartesian top-face tower

> **RETRACTED AS A UNIFORM CLAIM (Note 1340).**  The single-level tower is
> nonsingular for L=3,4 but has rank 4237 rather than 4240 at L=5.  Its
> failure is structured: exchanging the last three cells of face (5,4)
> into three additional cells of the top prefix gives a nonsingular
> two-level tower.  The valid replacement is a multilevel amplitude tower.

## 1. A new non-circular square column set

The explicit total-degree staircase of root Note 1027 was useful finite
evidence, but it is not forced.  Rank of the terminal row map may be proved
with any fixed square column minor.

Put (B=2L+1) and (K_L=B^2-\Delta_L).  Define the tower set

\[
 \mathcal T_L=
 \{(i,j,u,v):(i,j)\ne(L,L),\ 0\le u,v<B\}
 \ \sqcup\
 \{(L,L,u,v):(u,v)\in\mathcal N_{K_L}\},          \tag{1.1}
\]

where (mathcal N_{K_L}) is the lexicographically first (K_L) grid
points.  Its cardinality is

\[
 ( (L+1)^2-1)B^2+K_L
 =(L+1)^2B^2-\Delta_L
 =G_L.                                             \tag{1.2}
\]

Thus (1.1) defines a square terminal minor using only the proved dimension
ledger and no pivot computation, but it need not be nonsingular.

## 2. It is an honest integral lower column set

The node columns and centered Stirling/Newton columns are related by the
tensor Pascal matrix

\[
 E_{u,v}=\sum_{a\le u,\ b\le v}{u\choose a}{v\choose b}O_{a,b}. \tag{2.1}
\]

Every full non-top face is preserved by this unitriangular integral change.
On the top face, the lex prefix is a product-order lower set: if
((u,v)\in\mathcal N_{K_L}) and (a\le u,b\le v), then
((a,b)\in\mathcal N_{K_L}).  Hence (2.1) restricts to a square
unitriangular matrix on the selected top packet.

Consequently the tower node minor is nonzero exactly when the corresponding
minor of the actual centered integral columns is nonzero.  No omitted column
is used and no RREF choice is hidden.

## 3. Equivalence with the sharpened target

Order the non-top columns first.  If their restriction is injective, block
elimination reduces the determinant on (mathcal T_L) to the corrected
top-face determinant on (mathcal N_{K_L}).  Note 1338 identifies the
latter determinant with the Newton-prefix coefficient determinant.  Thus:

\[
 \boxed{
 \det J_L[:,\mathcal T_L]\ne0
 \iff
 \text{non-top injectivity and NPQ}.}              \tag{3.1}
\]

The small widths (L=1,2), where the non-top restriction has defects (2,1),
retain their direct exact certificates.  Finite calculations at L=3,4
verify (3.1), while L=5 disproves its uniform extension.

## 4. Why the tower is preferable

The column scheme (1.1) is a Cartesian Hermite tower:

1. every node has the same lower amplitude rectangle with its top corner
   removed;
2. a lex lower set of nodes receives that one missing top multiplicity; and
3. both the node and multiplicity directions have canonical Newton orders.

This is better aligned with a Gröbner/least-interpolation induction than the
partial four-dimensional total-degree shell.  The exact remaining theorem
can now be phrased as poisedness of this one tower scheme for the prescribed
central two-channel coefficient space.  Root Note 1028's warning still
applies: general Cartesian poisedness does not identify that coefficient
space automatically; the parity--Pascal filtered comparison is the content
of NPQ.
