# The chain cofactor has an exact augmentation normal form

The determinant-one statement of Note 1198 admits a stronger integral normal
form.  It removes all internal chain coefficients; only the staggered source
endpoints remain.

## 1. Cofactor matrix

Recall

\[
 P_{2m-1}(z)=(2+z)^{m-1}(1+z)^m,
 \qquad
 P_{2m}(z)=(2+z)^{m-1}(1+z)^{m+1}                 \tag{1}
\]

for `1<=m<=s`.  Let

\[
 C_s=([z^i]P_j)_{1\le i,j\le2s}.                    \tag{2}
\]

Because `P_j` is monic of degree `j`, `C_s` is upper triangular with
diagonal one.  Hence

\[
 C_s\in\operatorname{GL}_{2s}(\mathbb Z).           \tag{3}
\]

Put `T_s=C_s^(-1)` and transform the cofactor row by

\[
 (\widetilde P_1,\ldots,\widetilde P_{2s})
 =(P_1,\ldots,P_{2s})T_s.                            \tag{4}
\]

## 2. Exact normal-form theorem

For every `1<=j<=2s`,

\[
 \boxed{\widetilde P_j(z)=z^j+(-1)^{j+1}.}           \tag{5}
\]

### Proof

By construction, the coefficients of positive degrees `1,...,2s` in
`\widetilde P_j` are those of `z^j`.  No `P_k` has degree above `2s`, so

\[
 \widetilde P_j=z^j+\beta_j                         \tag{6}
\]

for some integer `\beta_j`.  Every `P_k` is divisible by `1+z`; therefore
so is every integral linear combination `\widetilde P_j`.  Substitution
`z=-1` in (6) gives

\[
 0=(-1)^j+\beta_j,
 \qquad \beta_j=(-1)^{j+1}.                         \tag{7}
\]

This proves (5).  `QED`

Thus the collision cofactor lattice is integrally equivalent to the standard
basis

\[
 z+1, z^2-1, z^3+1,ldots,z^{2s}-1               \tag{8}
\]

of the degree-`<=2s` part of the augmentation ideal `(1+z)`.

## 3. Relation to the arm-tail window

The residual formulas of Notes 1197--1199 also carry the outer factors

\[
 t^{u+m-1}w^{D-2}R(z,x)quad\hbox{or}\quad
 t^{u+m-1}w^{D-3}R(z,x).                             \tag{9}
\]

Consequently (4) must be applied after the diagonal reindexing

\[
                         n=u+m.                     \tag{10}
\]

After additionally removing the harmless one-step `w` offset between the
two branches, (5) makes the interior chain block completely standard.  The
source condition `0<=u<B` becomes

\[
                         m\le n<B+m,                \tag{11}
\]

so different arm depths have staggered interval endpoints.  These endpoints
are exactly what survives as the odd terminal tails `1,3,5,...` in Note
1202.

This separates the all-order attachment proof into two pieces:

1. the **interior algebra** is now proved integrally by (5);
2. the **finite-wall algebra** is the Ferrers interval problem (11), coupled
   to the pure Padé Popov boundary.

In particular, no unexplained determinant can remain inside the collision
chain.  A failure of the balanced Krylov theorem, if one existed, would have
to come from the endpoint attachment to the Padé base, not from the chain
cofactor or from a hidden arithmetic factor.

## 4. Relevance to the next lemma

On a fixed `n` diagonal, multiplication by the universal residual `R(z,x)`
is injective and the normalized cofactors (8) have a unit monomial flag.
Therefore the rank part of the arm-tail window lemma should reduce to the
incidence matrix of the staggered intervals (11).  The only remaining
non-formal input is which endpoint monomials are absorbed by the pure Padé
Popov module.  This is now the precise interface with Note 1137.
