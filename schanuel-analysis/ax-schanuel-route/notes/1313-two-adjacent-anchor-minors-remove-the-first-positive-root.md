# Two adjacent anchor minors remove the first positive root

## 1. One anchor minor is genuinely unsafe

Use the actual anchor

\[
 A_o(i,j,u,v)=\mathbf1_{i=j}
 (-\alpha)^i(-1/2)^u(-2/3)^v.                  \tag{1.1}
\]

At the smallest critical page `(s,L)=(1,2)`, fix the canonical old/current
pivot chart at `alpha=1` and augment it by the first free plus column
`(0,2,1,2)`.  Exact symbolic elimination gives

\[
 D_2^+(\alpha)=
 53290490978693755699200000\,
 \alpha^{25}(192011\alpha-144348).              \tag{1.2}
\]

The extra factor has the positive rational root
`144348/192011`.  Therefore neither positivity at several integer
specializations nor a claim that one natural cofactor is a Laurent unit
can close the anchor problem.

This also explains why the false grading shortcut of Note 1312 looked
plausible numerically while being structurally wrong.

## 2. The adjacent minor is coprime

Replace the free column by its adjacent orbit `(0,2,1,3)`.  The exact
minor is

\[
 D_3^+(\alpha)=
 -213161963914775022796800000\,
 \alpha^{25}(234947\alpha-175980).              \tag{2.1}
\]

The two linear factors are distinct because

\[
 192011\cdot175980-234947\cdot144348
 =-124033776\ne0.                                \tag{2.2}
\]

Hence

\[
 \gcd_{\mathbf Q[\alpha]}(D_2^+,D_3^+)=\alpha^{25}. \tag{2.3}
\]

Since `alpha` is inverted in `Q[alpha,alpha^(-1)]`, the two augmented
minors generate the unit ideal.  Thus the plus anchor block is separated
for every nonzero alpha on this page, even though either individual minor
can vanish.

For the minus block the corresponding exact factors are

\[
 \begin{aligned}
 D_2^-(\alpha)&=-713288035860480000\,
 \alpha^{16}(21331\alpha-15396),\\
 D_3^-(\alpha)&= 2853152143441920000\,
 \alpha^{16}(32971\alpha-23700).
 \end{aligned}                                  \tag{2.4}
\]

Their linear resultant is `-2076816`, so their gcd is `alpha^16`.
This closes the all-alpha anchor at `(s,L)=(1,2)` in both reflection
signs.

## 3. Deterministic polynomial reconstruction on the next pages

`tools/check-anchor-minor-gcd-modp.py` reconstructs two fixed augmented
minors as polynomials, rather than sampling their ranks.  For each row it
sums the largest possible alpha exponent to get a rigorous determinant
degree bound `D`; values at `0,...,D` reconstruct the polynomial by finite
differences, and two further values verify the result.

At `(s,L)=(2,2)` it gives

\[
 \gcd(D_0^+,D_1^+)=\alpha^{41},\qquad
 \gcd(D_0^-,D_1^-)=\alpha^{29}                  \tag{3.1}
\]

modulo both `1000003` and `1000033`.  At `(1,3)` and `(2,3)` the same
calculation gives respectively

\[
 (\alpha^{54},\alpha^{38}),\qquad
 (\alpha^{78},\alpha^{58})                      \tag{3.2}

\]

for the plus/minus blocks modulo `1000003`.

These finite-field reconstructions are strong structural evidence, but
only (2.3)--(2.4) are characteristic-zero proofs.  A modular monomial gcd
on finitely many pages is not an all-order theorem over `Q`.

## 4. New exact anchor target

The recurring pair is always two adjacent free FACE-2 orbits.  This
suggests the correct replacement for the false one-minor lemma:

> **ADJACENT ANCHOR BEZOUT LEMMA.**  In each reflection sign and on every
> clean critical page, two adjacent Ferrers/lex FACE-2 columns have
> augmented cofactors whose gcd in `Q[alpha]` is a power of `alpha`.

Geometrically, the two orientations are evaluated at

\[
                         x_0=-1/2,\qquad y_0=-2/3. \tag{4.1}
\]

For consecutive second exponents their leading evaluation packet has
determinant proportional to

\[
                         x_0-y_0={1\over6}\ne0.  \tag{4.2}
\]

The remaining proof is to show that the unit Ferrers shear and the
Hermite--Koszul boundary contraction preserve this adjacent two-column
packet over `Q[alpha,alpha^(-1)]`.  Notes 1307 and 1311 already prove the
required unit statements after alpha is fixed; the new lemma is their
simultaneous Laurent-ring strengthening.

