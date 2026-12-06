# A shared Pade denominator is paid by determinant degree, not once

## 1. The exact denominator invariant

Let `A/B` be a reduced rational number and let

\[
                         F(u)=\sum_{j=0}^d c_j u^j
                         \in \mathbb Z[u],\qquad c_d\ne0. \tag{1.1}
\]

Then

\[
 B^dF(A/B)=F^h(A,B):=\sum_{j=0}^d c_jA^jB^{d-j}.      \tag{1.2}
\]

Thus the a priori Pade denominator exponent is the actual `u`-degree `d`,
not the number of rows separately and not one merely because every row
uses the same `A/B`.  For every prime `p` dividing `B`,

\[
 v_p\bigl(F(A/B)\bigr)=v_p(F^h(A,B))-d,v_p(B).       \tag{1.3}
\]

In particular, if `gcd(c_d,B)=1`, reduction modulo `p` gives

\[
 F^h(A,B)\equiv c_dA^d\not\equiv0\pmod p,
\]

so no prime factor of `B` cancels and the reduced denominator is exactly
`B^d`.  This is a sharp obstruction, not just an upper bound.

The statement applies after removing any allowed common Laurent character.
The relevant `d` is the degree (or character width) of the residual
primitive coordinate.

## 2. One matrix denominator versus one determinant denominator

Let

\[
                         M(u)=M_0+uM_1                 \tag{2.1}
\]

be an `r` by `r` integral matrix.  Substitution gives the single integral
homogenized determinant

\[
 B^r\det M(A/B)=\det(BM_0+AM_1).                      \tag{2.2}
\]

This identity is sometimes described as sharing one denominator.  It does
not mean that only one power of `B` is paid.  Put

\[
                         d=\deg_u\det(M_0+uM_1).       \tag{2.3}
\]

The right side of (2.2) has the structural factor `B^(r-d)`, and after
removing it the minimal universal clearing exponent is `d`:

\[
 B^d\det M(A/B)=\sum_{j=0}^d C_jA^jB^{d-j}.           \tag{2.4}
\]

Moreover

\[
                         d\le \operatorname{rank}M_1. \tag{2.5}
\]

Indeed, the coefficient of `u^j` selects `j` columns from `M_1`; it
vanishes for `j>rank(M_1)`.  The same proof works for every exterior minor
of a rectangular map.  Generically equality holds.

For a general polynomial matrix, if column `j` has `u`-degree at most
`delta_j`, multilinearity gives

\[
             \deg_u\det M(u)\le\sum_{j=1}^r\delta_j.  \tag{2.6}
\]

Diagonal polynomial matrices attain equality, so sharing a denominator
does not improve this bound either.  Formula (2.5) is sharper in the
affine case because it uses the rank of the moving direction.

Consequently:

* an entrywise affine residual matrix need not pay the denominator once;
* a rank-one moving part does pay it at most once;
* more generally, a rank-`rho` moving part pays at most `B^rho`;
* the exact condition for one payment is that every chosen exterior
  coordinate has residual `u`-degree at most one, equivalently that its
  mixed coefficients of orders `2,...,r` vanish.

Rank one is sufficient, not necessary.  Special mixed-minor identities can
also make the determinant affine, but they must be proved; sharing `B` is
not such an identity.

## 3. Sharp exterior and interpolation counterexamples

Take

\[
                  M(u)=\operatorname{diag}(u+c_1,\ldots,u+c_r). \tag{3.1}
\]

Its top exterior coordinate is

\[
                         F(u)=\prod_{i=1}^r(u+c_i),    \tag{3.2}
\]

which is monic of degree `r`.  For every reduced `A/B`, (1.2) becomes

\[
                         \prod_{i=1}^r(A+c_iB),        \tag{3.3}
\]

and is coprime to `B`.  Hence the reduced denominator of (3.2) at `A/B`
is exactly `B^r`.  The rows share precisely the same rational
approximation, yet exterior alternation cancels no denominator at all.

The same obstruction occurs in interpolation form.  For any integral
evaluation matrix `V`,

\[
                         \det(V+uI_r)                 \tag{3.4}
\]

is monic of degree `r`.  It may be a Vandermonde, confluent evaluation, or
jet matrix; its shared Pade denominator is still paid `r` times.  Thus
multiple rows, exterior powers, and interpolation determinants do not by
themselves cross the Note-1412 boundary.

By contrast,

\[
 M(u)=M_0+u,xy^T                                      \tag{3.5}
\]

has moving rank at most one.  The determinant is affine in `u` by (2.5)
(or the matrix determinant lemma when `M_0` is invertible), and one power
of `B` suffices.  This is the structural replacement for the false
``shared denominator implies one payment'' principle.

## 4. Determinant content cannot give a free cancellation

Write a nonzero determinant coordinate as

\[
                         F(u)=hF_{\rm prim}(u),
 \qquad h=\gcd(c_0,\ldots,c_d).                        \tag{4.1}
\]

Dividing by `h` before substitution changes coefficient height but does
not change the degree `d`.  If one instead arranges `B^s|h` and uses that
factor to cancel `s` denominator powers after substitution, then

\[
                         \log|h|\ge s\log B.           \tag{4.2}
\]

The saved denominator exponent has been inserted verbatim into determinant
content.  It is not a free arithmetic gain.  For the diagonal Pade
denominators of Note 1412 one must first reduce `A_m/B_m`; whatever the
remaining `B` is, a content cancellation of `s` powers costs exactly the
same `s log B` in coefficient height.  Whenever the proposed ledger uses
`log B` on the scale `m log Q_0`, the inserted content has that same scale.

There is an equally sharp packet version.  Let `F_lambda(u)` be finitely
many exterior coordinates of degrees at most `d`, and homogenize all of
them to degree `d`:

\[
 H_\lambda(A,B)=B^dF_\lambda(A/B).                    \tag{4.3}
\]

If at least one degree-`d` coordinate has leading coefficient coprime to
`B`, then

\[
 \gcd\bigl(B,\gcd_\lambda H_\lambda(A,B)\bigr)=1.     \tag{4.4}
\]

Thus making the whole Pluecker vector primitive removes no Pade factor.
This rules out a determinant-content rescue for every packet containing
one monic top-degree coordinate.

There can also be accidental evaluation congruences in `F^h(A,B)` which
are not polynomial content.  Formula (1.3) is the exact audit for them.
They are absent whenever the leading coefficient is coprime to `B`, as in
(3.2) and (3.4), and therefore cannot support a uniform argument.  A proof
using such congruences must exhibit their `p`-adic valuations for every
prime dividing the reduced Pade denominator.

## 5. Consequence for the Note-1412 target

Let the residual matrix after common-character balancing have size `r`
and be affine entrywise in the approximated torus coordinate.  The sharp
general ledger is

\[
 \boxed{\text{effective Pade exponent}
       =\deg_u(\text{chosen primitive exterior coordinate})
       \le \min(r,\operatorname{rank}M_1).}            \tag{5.1}
\]

The exponent is generically the upper bound.  Therefore an `r`-row
determinant does not improve Note 1412 if its moving part has rank
comparable with `r`; it merely packages `B^r` into one determinant.

A genuine improvement requires one of the following additional theorems:

1. the Pade-moving part has rank `o(T)` on the selected quotient;
2. all selected exterior coordinates have residual character width
   `o(T)` by mixed-minor identities;
3. explicit Pade-denominator congruences cancel powers whose construction
   and height are both included in the ledger.

In particular, to pay the denominator once, the needed assertion is
**determinant-affine after balancing**, not merely **entrywise affine with
a shared denominator**.  The actual cofactor/Ferrers packet must be tested
for low moving rank or vanishing higher mixed minors.

## 6. Verification

`tools/check-shared-pade-determinant-denominator.py` constructs the scaled
diagonal Pade approximants of Note 1412, reduces `A/B`, and checks that
monic diagonal exterior coordinates and interpolation determinants retain
the full denominator `B^r`.  It also verifies the rank-`rho` upper bound,
the rank-one one-payment case, exact homogenization, and the equality
between forced content cancellation and its logarithmic height cost.
