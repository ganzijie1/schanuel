# Note 1772. The cofactor basis isolates the unproved factorial content

## 1. Status

Put `n=m-3` and `d=n+1=m-2`.  This note replaces the slot-count argument
of Note 1769 by an exact basis factorization.  It removes every ordinary
consecutive-node Vandermonde and row derivative factorial from the reduced
leakage determinant.  The remaining object is one coefficient determinant
`det G_n`.

Consequently

\[
 \prod_{r=1}^n(r!)^r\mid\kappa_m                         \tag{1.1}
\]

is **not yet proved for arbitrary `n`**.  It is now a precise Smith/content
question for `G_n`, rather than a claim about Bareiss slots.  Bareiss exact
division alone cannot answer it.

## 2. Divide out the two forced roots

For `0<=s<=n` put `f_s(z)=[t^s]P(t,z)`.  The fixed overlap
columns are proportional to `v(d)` and `v(d+1)`.  Substituting either
value for the last column gives a repeated column, hence

\[
 f_s(z)=(z-d)(z-d-1)g_s(z),\qquad \deg g_s\le n.        \tag{2.1}
\]

Write `g_s(z)=sum_(j=0)^n G_(sj)z^j` and let `G_n=(G_(sj))`.
Let `D_n` be the full lower block, including row and node zero:

\[
 (D_n)_{sk}=(s+2)!f_s(k),\qquad0\le s,k\le n.           \tag{2.2}
\]

Define

\[
 R=\operatorname {diag}(2!,3!,\ldots,(n+2)!),\quad
 E=(k^j)_{0\le j,k\le n},
\]
\[
 W=\operatorname {diag}((k-d)(k-d-1))_{k=0}^n.
\]

Then, entry by entry,

\[
 \boxed{D_n=R G_n E W.}                                 \tag{2.3}
\]

No elimination or division is hidden in (2.3).

## 3. Exact determinant ledger

The consecutive-node formulas give

\[
 |\det E|=\prod_{j=1}^n j!,\qquad
 \det W=(n+1)!(n+2)!.
\]

Therefore

\[
 \boxed{
 |\det D_n|=|\det G_n|
 \left(\prod_{j=2}^{n+2}j!\right)
 \left(\prod_{j=1}^{n}j!\right)(n+1)!(n+2)! .}         \tag{3.1}
\]

The reduced matrix `M_m` is obtained from `D_n` by deleting row zero and
column zero.  Thus the exact cofactor identity is

\[
 \boxed{\det M_m=\det D_n\,(D_n^{-1})_{00}.}            \tag{3.2}
\]

Equations (2.3)--(3.2) are the requested square-minor proof.  Any
cancellation is represented exactly by the single cofactor
`(D_n^(-1))_(00)`; a narrative about survival through Bareiss divisions
is neither needed nor sufficient.

Note 1775 proves for every `n` the further formula

\[
 (D_n^{-1})_{00}=
 {(-1)^n\over
  4b^{1+n(n+1)/2}\displaystyle\prod_{j=3}^{n+2}j!}.    \tag{3.3}
\]

by specializing the pencil at `t=-b^(n+1)`.  Consequently (3.1)
simplifies to

\[
 |\det M_m|={|\det G_n|\over
  2b^{1+n(n+1)/2}}\prod_{j=1}^{n+2}j!.                 \tag{3.4}
\]

Thus even after (3.3), the high factorial power in (1.1) must come from a
determinantal divisor of `G_n`.  The ordinary Vandermonde contributes only
one copy of each factorial; it does not prove (1.1).

## 4. Primitive augmented ratios

Let `Gamma_j` be the Cramer determinant obtained by replacing column `j`
of `M_m` by the special right side.  The affine solution is encoded by

\[
 [\det M_m:\Gamma_1:\cdots:\Gamma_n].                  \tag{4.1}
\]

After clearing coefficient denominators, only

\[
 H=\gcd(\det M_m,\Gamma_1,\ldots,\Gamma_n)
\]

is free projective content.  Endpoint powers, node volumes, or preceding
Bareiss pivots may be cancelled only after proving that they divide every
coordinate in (4.1).  Exact Bareiss division does not compute `H`.

The solve `z_+=M_m^{-1}y` is affine.  It is not enough to normalize the
ratios among entries of `z_+`; the denominator coordinate in (4.1) must
be retained.  At `b=3` the exact primitive affine tuples are

\[
\begin{array}{c|l|c}
m&[q:qz_1:\cdots:qz_n]&\text{bit height}\\ \hline
4&[995328,-1]&20\\
5&[2972033482752,5,-225]&42\\
6&[17748888853923495936,-1,38,-936]&64\\
7&[763169733152552103681038745600,21,-805,16450,-295050]&100.
\end{array}                                             \tag{4.2}
\]

Every tuple has gcd one.  This is encouraging quadratic-size data, but
not an all-`m` height proof.  The remaining theorem must produce the
common content `H` (or an equivalent short saturated/Bezout certificate)
and bound the primitive tuple, rather than separately bound raw matrix and
augmented pivots.

## 5. Remaining exact tasks

1. Compute the Smith/determinantal content of the endpoint-normalized
   `G_n` and of its augmentation by the special leakage column.

Only this item can prove (1.1) and identify the complete common
content in (4.1).  Until then, Note 1769's superquadratic obstruction is
finite evidence and a candidate mechanism, not a theorem.

## 6. Exact checker

`tools/check-cofactor-basis-primitive-ratio.py` verifies (2.1)--(3.2),
checks (3.3) through `n=7` at `b=2,3,4`, and audits the gcd and bit heights
of (4.2).
