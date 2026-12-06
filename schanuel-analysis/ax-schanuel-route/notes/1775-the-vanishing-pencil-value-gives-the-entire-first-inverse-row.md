# Note 1775. The vanishing pencil value gives the entire first inverse row

## 1. The all-`n` theorem

Use the notation of Note 1772: `n=m-3`, `d=n+1`,

\[
 f_s(z)=[t^s]P(t,z),\qquad
 (D_n)_{sk}=(s+2)!f_s(k),\quad0\le s,k\le n.
\]

Put

\[
 A_n=1+{n(n+1)\over2},\qquad
 \alpha_n={(-1)^n\over
 b^{A_n}(n+2)!\displaystyle\prod_{j=1}^{n+1}j!}.       \tag{1.1}
\]

Then the entire first row of the inverse is

\[
 \boxed{
 (D_n^{-1})_{0s}={\alpha_n(-b^{n+1})^s\over(s+2)!},
 \qquad0\le s\le n.}                                  \tag{1.2}
\]

In particular,

\[
 \boxed{
 (D_n^{-1})_{00}=
 {(-1)^n\over
 4b^{1+n(n+1)/2}\displaystyle\prod_{j=3}^{n+2}j!}.}   \tag{1.3}
\]

Thus the checked formula (3.3) of Note 1772 is a theorem for every
`n>=0` and every `b!=0`.  The proof below is a single specialization of
the original determinant pencil; it does not infer an identity from
finite data.

## 2. The specialization `t=-b^d`

For a nonoverlap node `1<=a<=n`, the definitions in Note 1749 give

\[
 B_a=b^av(a)-b^dR_d(a)=b^av(a)+b^dF_a.                \tag{2.1}
\]

Consequently

\[
 B_a-b^dF_a=b^av(a).                                  \tag{2.2}
\]

At the two overlap nodes, cardinal interpolation is exact:

\[
 F_d=-R_d(d)=-v(d),\qquad
 F_{d+1}=-R_d(d+1)=-b,v(d+1).                        \tag{2.3}
\]

Substitute `t=-b^d` into

\[
 P(t,z)=\det(F_d,F_{d+1},B_1+tF_1,\ldots,
 B_n+tF_n,v(z)).
\]

Equations (2.2)--(2.3) give

\[
 P(-b^d,z)=b^{A_n}
 \det(v(d),v(d+1),v(1),\ldots,v(n),v(z)).              \tag{2.4}
\]

The permutation from `(1,...,n,d,d+1)` to
`(d,d+1,1,...,n)` has `2n` inversions, hence positive sign.  The fixed
Vandermonde is therefore

\[
 \det(v(d),v(d+1),v(1),\ldots,v(n),v(z))
 =\left(\prod_{j=1}^{n+1}j!\right)
   \prod_{j=1}^{n+2}(z-j).                             \tag{2.5}
\]

Combining (2.4)--(2.5),

\[
 \boxed{
 P(-b^d,z)=b^{A_n}\left(\prod_{j=1}^{n+1}j!\right)
 \prod_{j=1}^{n+2}(z-j).}                             \tag{2.6}
\]

This is the missing all-`n` cardinal/Vandermonde identity.

## 3. Extracting the inverse row

The unique polynomial of degree at most `n+2`, vanishing at
`1,...,n+2` and equal to one at zero, is

\[
 Q_n(z)={(-1)^n\over(n+2)!}
 \prod_{j=1}^{n+2}(z-j).                              \tag{3.1}
\]

By (2.6) and `P(t,z)=sum_(s=0)^n f_s(z)t^s`,

\[
 Q_n(z)=\alpha_nP(-b^d,z)
 =\sum_{s=0}^n
 {\alpha_n(-b^d)^s\over(s+2)!}\,(s+2)!f_s(z).         \tag{3.2}
\]

Let `y_s` be the coefficient displayed in (3.2).  Evaluating at
`z=k`, `0<=k<=n`, gives

\[
 y^TD_n=(1,0,\ldots,0).
\]

Hence `y^T` is the first row of `D_n^(-1)`, proving (1.2).  At `s=0`,

\[
 (D_n^{-1})_{00}={(-1)^n\over
 2b^{A_n}(n+2)!\prod_{j=1}^{n+1}j!}.
\]

Since

\[
 2(n+2)!\prod_{j=1}^{n+1}j!
 =4\prod_{j=3}^{n+2}j!,
\]

this is exactly (1.3).

## 4. Exact effect on the primitive affine tuple

Let `M_n=D_n[1:,1:]`.  The cofactor identity now becomes the theorem

\[
 \det M_n=det D_n\,
 {(-1)^n\over4b^{A_n}\prod_{j=3}^{n+2}j!}.             \tag{4.1}
\]

Thus passing from the full determinant to the reduced determinant removes
exactly

\[
 4b^{A_n}\prod_{j=3}^{n+2}j!                          \tag{4.2}
\]

from the denominator ledger (up to sign).  Its logarithmic size is

\[
 A_n h(b)+\sum_{j=3}^{n+2}\log(j!)+O(1)
 =\Theta(n^2h(b)+n^2\log(n+1)).                       \tag{4.3}
\]

This is a quadratic-logarithmic cancellation, not the conjectural cubic
factorial content of Note 1769.

For the special consistent solve, write the full affine Cramer tuple as

\[
 [\det D_n:\widetilde\Gamma_0:\widetilde\Gamma_1:
 \cdots:\widetilde\Gamma_n]
\]

and use the already proved zero coordinate `z_0=0`.  For `j>=1`,

\[
 \widetilde\Gamma_j=(\det D_n)z_j,
 \qquad \Gamma_j=(\det M_n)z_j.
\]

Therefore

\[
 [\det M_n:\Gamma_1:\cdots:\Gamma_n]
 =(D_n^{-1})_{00}
 [\det D_n:\widetilde\Gamma_1:\cdots:\widetilde\Gamma_n]. \tag{4.4}
\]

The factor (1.3) is common projective scaling and contributes zero to the
primitive projective height after complete saturation.  Formula (4.2)
quantifies exactly how much a raw determinant ledger overcounts before
that saturation.  It does **not** determine the remaining gcd of the
coordinates, the Smith content of `G_n`, or a quadratic height bound for
the primitive affine tuple.  Those remain separate obligations.

## 5. Exact checker

`tools/check-vanishing-pencil-first-inverse-row.py` independently builds
`D_n`, verifies the whole inverse-row formula (1.2) through `n=7` at
`b=2,3,4`, checks the specialized pencil identity (2.6), and verifies the
cofactor relation (4.1).  The proof itself is the all-`n` determinant
specialization above.
