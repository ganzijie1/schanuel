# Note 1973. Shifted compound coefficients have positive edges but need a signed LGV involution

## 1. The coefficient cone

For even `d`, put

\[
 \mathscr P_{n,d}(u,v)=(-1)^{d/2}(n+v)^dH_d
 \quad(K=n+u,\ c=n+v).                                    \tag{1.1}
\]

Andreief gives the exact subset expansion

\[
 \mathscr P_{n,d}=
 \sum_{|S|=d}(-1)^{d/2+\sum S}\Delta(S)^2
 \prod_{k\in S}\binom nk^2
 \prod_{k\in S}(n+u)^{\underline k}(n+v-k).                \tag{1.2}
\]

Exact expansion initially suggested

\[
 \mathscr P_{n,d}(u,v)\in\mathbb Z_{>0}[u,v]               \tag{1.3}
\]

for a long range of even `d>=4`, although the individual summands in
(1.2) have both signs.  Section 5 records the eventual counterexample:
even for `d=4`, (1.3) fails at `n=21`.

## 2. A general common-factor theorem

Define

\[
 \Phi_d(K)=\prod_{j=0}^{d-2}(K-j)^{d-1-j}.                 \tag{2.1}
\]

Then, for every `n>=d-1`,

\[
 \boxed{\Phi_d(K)\mid c^dH_d(K,c).}                        \tag{2.2}
\]

This follows term by term in (1.2).  A `d`-subset of nonnegative
integers contains at most `j+1` members not exceeding `j`; hence at
least `d-1-j` selected integers are greater than `j`.  Each such
falling factorial contains `K-j`.  The lower bound is sharp for the
leftmost subset `{0,...,d-1}`.

After `K=n+u`, every factor of `Phi_d` has positive coefficients.
For `d=4`,

\[
 \Phi_4(n+u)=(n+u)^3(n+u-1)^2(n+u-2).                     \tag{2.3}
\]

Thus the algebraic quotient has degree `4(n-3)` in `u`, rather than
degree `4n-6`.  This is useful for degree bookkeeping, but division by
the positive-coefficient factor need not preserve coefficientwise
positivity; Section 5 gives an explicit warning.

## 3. The highest-u edge is positive for every even d

The unique subset of maximal total falling-factorial degree is

\[
 S_*=\{n-d+1,\ldots,n\}.
\]

Its parity satisfies

\[
 (-1)^{d/2+\sum S_*}=1.                                    \tag{3.1}
\]

Since `Phi_d` is monic, the highest `u` coefficient of
`mathscr P/Phi_d` is therefore

\[
 C_{n,d}\,v(v+1)\cdots(v+d-1),\qquad C_{n,d}>0,            \tag{3.2}
\]

where explicitly

\[
 C_{n,d}=\Delta(0,1,\ldots,d-1)^2
 \prod_{q=0}^{d-1}\binom n{n-q}^{\!2}.                     \tag{3.3}
\]

This proves a whole boundary face of the conjectured coefficient cone,
not merely its leading scalar sign.  For `d=4`, after division by
`C_(n,4)Phi_4`, the leading coefficient is exactly
`v(v+1)(v+2)(v+3)`.

## 4. What the elementary-symmetric/LGV lift does and does not prove

For every particle,

\[
 (n+u)^{\underline k}
 =\prod_{t=n-k+1}^{n}(u+t)
 =\sum_{a=0}^k e_{k-a}(n-k+1,\ldots,n)u^a.                 \tag{4.1}
\]

Every coefficient in (4.1) is nonnegative and has the standard
weighted lattice-path/tableau realization.  Likewise
`n+v-k` is a one-step positive path weight.  Consequently each fixed
subset in (1.2), after its parity sign is removed, is an LGV-positive
object.

The problematic operation is the sum over subsets.  Its middle diagonal
matrix is

\[
 J=\operatorname{diag}(1,-1,1,-1,\ldots),                  \tag{4.2}
\]

so ordinary Cauchy--Binet/LGV produces a signed, not a nonnegative,
network.  A factorization of `J` into coefficientwise nonnegative path
matrices is impossible already on `1 x 1` minors.  Thus the required
proof must be a sign-reversing involution on intersecting compound
families, or a paired/compound production matrix; the usual
coefficientwise Hankel-total-positivity theorems cannot be applied
directly.  In fact Section 5 shows that no such globally nonnegative
monomial-weight network can exist, because the final polynomial itself
eventually has negative monomial coefficients.  This is also visible
at `d=2`, where the correctly
sign-normalized determinant has a negative shifted coefficient even
though its numerical value has the required sign in the target chamber.

The branched continued fractions of Pétréolle--Sokal--Zhu give
coefficientwise Hankel total positivity for positive hypergeometric
production matrices.  Our alternating diagonal (4.2) lies outside
their hypotheses.  The universal cumulant-lifting criteria likewise
concern positive Hankel sectors, whereas the present sectors alternate
with `d/2`.

## 5. Two exact coefficient-cone counterexamples

For `d=4`, normalize

\[
 R_n(u,v)={ (n+v)^4H_4\over
 n^6(n-1)^4(n-2)^2(n+u)^3(n+u-1)^2(n+u-2)}.                \tag{5.1}
\]

At small `n`, `R_n` also has positive coefficients, suggesting that one
might first divide the forced factor and then prove positivity of the
smaller quotient.  That route is false.  Although the original
`mathscr P_(n,4)` still has positive coefficients, the normalized
quotient first develops the explicit negative coefficient

\[
 [u^{42}v]R_{15}=-42341222088.                              \tag{5.2}
\]

Hence even the proved factor (2.2) should not be cancelled in a
coefficient-cone proof: convolution with that factor repairs negative
coefficients in the quotient at moderate `n`.

More decisively, the unfactored cone itself eventually fails.  At
`d=4,n=21`, direct integer convolution of (1.2) gives

\[
 [u^{71}v]\mathscr P_{21,4}
 =-821565965071443452942390400000,                           \tag{5.3}
\]

\[
 [u^{72}v]\mathscr P_{21,4}
 =-23850877995559037016236160000.                            \tag{5.4}
\]

All nonzero coefficients are positive for `4<=n<=20`, so this failure
is easy to miss in low-order experiments.  Equations (5.3)--(5.4)
rule out any proof of (1.3), including a direct nonnegative
LGV/tableaux interpretation of every monomial coefficient.

## 6. Status

The common factor (2.2) and the complete leading face (3.2) are proved
for every even exterior power.  Formula (4.1) supplies positive path
models for local coefficients, but global monomial coefficient
positivity is false.  The relevant remaining statement is only

\[
 \mathscr P_{n,d}(u,v)>0\qquad(u\ge0,\ v>0),                \tag{6.1}
\]

which is strictly weaker and is not contradicted by (5.3)--(5.4).
Future work should change basis: a Bernstein or shifted-falling basis,
a block-positive decomposition, or an SOS certificate on the positive
quadrant can tolerate negative monomial coefficients.  Direct
coefficientwise Hankel-TP/LGV is now conclusively closed.

Run

    python tools/check-note1973-shifted-compound-coefficients.py
