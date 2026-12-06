# Note 1737. The zero-residue factor is dual to the moving-cofactor factor

## 1. Result

For the clean `T=r-1=m` family of Note 1732, the two remaining nonzero
factors are not independent.  Assume

\[
 \alpha b(b-1)\ne0.
\]

Then

\[
 \boxed{\Psi_m\ne0\quad\Longleftrightarrow\quad\Phi_m\ne0.} \tag{1.1}
\]

More precisely, a second bivariate coefficient determinant `Omega_m`
associated with `Psi_m` satisfies

\[
 \boxed{
 \Omega_m={(-1)^m\over m!}
 b^{m(m-1)/2}(b-1)^{m(m+1)}\Phi_m.}                       \tag{1.2}
\]

Thus the full clean-star rank theorem now has only one nonvanishing gap:
the moving-cofactor/cyclicity theorem `Phi_m != 0` of Note 1736.

## 2. The weighted difference has a forced root

Let `E` denote unit translation in `z`, and set

\[
 C(z,u)=(E-b)^mB(z,u)
 =\sum_{i=0}^m(-1)^{m+i}{m\choose i}b^{m-i}B(z+i,u).      \tag{2.1}
\]

Put `q=m alpha`.  At the high interpolation nodes,

\[
 B(q+i,u)=b^iA(q+i,u).                                    \tag{2.2}
\]

Since `deg_z A<m`, its `m`-th ordinary finite difference is zero.  Hence

\[
 C(q,u)=b^m\sum_{i=0}^m(-1)^{m+i}{m\choose i}A(q+i,u)=0. \tag{2.3}
\]

There is therefore a unique polynomial `D` with

\[
 C(z,u)=(z-q)D(z,u),qquad
 \deg_zD,\deg_uD\le m-1.                                 \tag{2.4}
\]

Define

\[
 \Omega_m=\det([z^a u^k]D(z,u))_{0\le a,k<m}.            \tag{2.5}
\]

## 3. The endpoint column joins the same evaluation family

Let `c_0=P_0(0)` and `c_m=P_m(0)`.  From the bottom Vandermonde,

\[
 {c_m\over c_0}=(-1)^{m-1}b^m.                           \tag{3.1}
\]

For `1<=i<m`, the repeated-column identity gives

\[
 b^iA(i,u)-uB(i,u)=0.                                    \tag{3.2}
\]

Combining (3.2) with the `m`-th finite difference of `A` proves

\[
 {c_0P_m(u)-c_mP_0(u)\over u}=-c_0C(0,u).                \tag{3.3}
\]

The other zero-residue columns in Note 1732 are exactly

\[
 Q_j(u)=-uC(\alpha j,u),qquad1\le j<m.                  \tag{3.4}
\]

After the determinant-preserving endpoint elimination and division of the
last `m` columns by `u`, the zero-residue determinant is therefore an
evaluation determinant of the `u`-coefficient polynomials of `D` at

\[
 0,\alpha,\ldots,(m-1)\alpha.                            \tag{3.5}
\]

The factors `alpha(j-m)` from (2.4), the endpoint constant `c_0`, and the
Vandermonde of (3.5) are all nonzero under the hypotheses.  Consequently

\[
 \Psi_m\ne0\quad\Longleftrightarrow\quad\Omega_m\ne0.    \tag{3.6}
\]

## 4. A determinant identity for the interpolation dual

Let `V=K[s]_{<m}`, where `s=z-q`, and let `T_bf` be the degree-`<=m`
interpolant satisfying

\[
 (T_bf)(h)=b^hf(h),\qquad h=0,\ldots,m.                  \tag{4.1}
\]

Define

\[
 \mathscr Lf={ (E-b)^mT_bf\over s}.                      \tag{4.2}
\]

The numerator vanishes at `s=0` by the same finite-difference argument as
(2.3), so `mathscr L` is an endomorphism of `V`.

Use the falling-factorial basis `f_t(s)=binom(s,t)`.  On the full space of
degree at most `m`, Newton interpolation gives

\[
 T_bf_t=\sum_{k=t}^m{k\choose t}b^t(b-1)^{k-t}f_k.       \tag{4.3}
\]

Thus its determinant is `b^(m(m+1)/2)`.  The translation operator satisfies
`Ef_t=f_t+f_(t-1)`, so

\[
 \det(E-b)^m=(1-b)^{m(m+1)}.                             \tag{4.4}
\]

For the missing top basis vector, direct finite differencing gives

\[
 ((E-b)^mT_bf_m)(0)=b^m.                                 \tag{4.5}
\]

Finally,

\[
 s f_t=t f_t+(t+1)f_{t+1}.                               \tag{4.6}
\]

The change from `(sf_0,...,sf_(m-1),1)` to
`(f_0,...,f_m)` has determinant `(-1)^m m!`.  Taking determinants in the
block decomposition `V plus K f_m -> sV plus K` now yields

\[
 \det\mathscr L={(-1)^m\over m!}
 b^{m(m-1)/2}(b-1)^{m(m+1)}.                             \tag{4.7}
\]

## 5. Exterior duality proves the factor identity

The vector polynomial `R(z)` is obtained by applying `T_b` to the coordinate
polynomials of `v(z)`.  Equations (2.1)--(2.4) therefore say

\[
 { (E-b)^mR(z)\over z-q}=L v(z),                          \tag{5.1}
\]

where `L` is the matrix of `mathscr L` and has determinant (4.7).  With the
fixed columns denoted collectively by `S(u)`, multilinearity gives

\[
 D(z,u)=\det(S(u),Lv(z)).                                 \tag{5.2}
\]

For each power of `u`, applying `L` to the last column multiplies the
`z`-coefficient covector by the same matrix.  Hence the complete bivariate
coefficient matrices satisfy a left multiplication by `L` (up to the fixed
transpose convention), and

\[
 \Omega_m=(\det L)\Phi_m.                                \tag{5.3}
\]

Combining (3.6), (4.7), and (5.3) proves (1.1)--(1.2).

## 6. Consequence and remaining gap

For real irrational `alpha` and positive algebraic `b != 1`, every scalar
removed in this note is nonzero.  Therefore the clean adjacent star has full
coefficient rank if and only if the single observability determinant in
Note 1736 is nonzero.

This is a genuine reduction of the proof gap.  It does not prove that final
cyclicity statement, control the inverse height, or extend the result to the
economic window `T` of order `r^2`.

## 7. Exact checker

`tools/check-zero-residue-duality.py` verifies (2.3), (3.3), (5.2), and
(1.2) in exact packets through `m=4`.  Its falling-factorial audit verifies
the determinant computation (4.7) symbolically for arbitrary `b` through
`m=5`.  These finite checks support the proved algebraic identities but are
not used as a substitute for the proof above.
