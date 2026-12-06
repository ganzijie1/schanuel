# The top-face lex determinant is exactly a Newton-prefix coefficient

> **SCOPE UPDATE (Note 1340).**  The lex-Newton factorization remains valid
> for every chosen face quotient.  What fails at L=5 is the assumption that
> all lower faces are injective.  The uniform target must use a multilevel
> amplitude tower and apply this factorization at each adjacent face.

## 1. Lex grid prefixes and their Newton basis

Let

\[
 \mathcal N_K=\{(u,v):0\le u,v<B\}_{\text{first }K\text{ in lex order}}
\]

and put

\[
                         N_{a,b}(u,v)={u\choose a}{v\choose b}.   \tag{1.1}
\]

Order both nodes and Newton labels lexicographically.  If the label
((a,b)) occurs after the node ((u,v)), then either (a>u), or (a=u)
and (b>v).  In either case (N_{a,b}(u,v)=0).  On the diagonal the value
is one.  Hence

\[
 E_K=(N_{a,b}(u,v))_{(a,b),(u,v)\in\mathcal N_K}                \tag{1.2}
\]

is unit triangular.

More strongly, every Newton function whose label lies outside
(mathcal N_K) vanishes at every node of (mathcal N_K).  This uses the
special fact that a lex prefix of a rectangular grid is a collection of
complete first-coordinate fibres followed by one partial fibre.

## 2. Exact determinant factorization

Let (S_L) be the (K_L\)-by-(B^2) corrected top-face quotient matrix of
Note 1336, with columns interpreted as values at the full node grid.  Write

\[
                         S_L=C_L E^{\mathsf T},                  \tag{2.1}
\]

where (E) is the full tensor Pascal evaluation matrix and (C_L) is the
row matrix of bivariate Newton coefficients.  Restricting (2.1) to the
first (K_L) nodes, all coefficient columns outside the first (K_L)
labels vanish by Section 1.  Therefore

\[
 S_L[:,\mathcal N_{K_L}]
 =C_L[:,\mathcal N_{K_L}]E_{K_L}^{\mathsf T},                  \tag{2.2}
\]

and

\[
 \boxed{\det S_L[:,\mathcal N_{K_L}]
       =\det C_L[:,\mathcal N_{K_L}].}                          \tag{2.3}
\]

There is no Vandermonde denominator and no hidden sign: the second factor
has determinant one.

## 3. The sharpened remaining theorem

TFLQ clause 3 is equivalent to

> **NEWTON PREFIX QUOTIENT (NPQ).**  After eliminating all amplitude faces
> ((i,j)\ne(L,L)) with a predecessor-compatible filtered splitting, the
> terminal top-face cokernel projects isomorphically onto the first (K_L)
> bivariate Newton coefficients.

Finite calculations give exactly this standard prefix, with no exchange,
for (L=3,4).  A previous exploratory calculation appeared to require one
exchange at (L=3); it used (S_L E^{-1}) instead of the correct row-vector
conversion (S_L(E^{\mathsf T})^{-1}).  The corrected calculation removes
that artifact.

NPQ is the right filtered statement on one face quotient.  The RGL, separated-tail, and
FACE inverses already preserve the relevant predecessor filtrations on
their local pages.  What remains is to prove that their all-period
composition preserves the tensor Newton prefixes through the required
multilevel amplitude tower.

## 4. Verification

The terminal top-face checker forms the actual Schur complement, converts
node values with ((E^{\mathsf T})^{-1}), and verifies that its first
(K_L) Newton coefficient columns have rank (K_L).

`lean_checks/LexNewtonPrefixCheck.lean` formally proves the uniform
combinatorial part: encoded lex order implies the required coordinate
inequality, every outside-prefix tensor Newton function vanishes on the
prefix, and every diagonal value is one.  It deliberately makes no claim
about NPQ, whose coefficient-rank clause remains open for general L.
