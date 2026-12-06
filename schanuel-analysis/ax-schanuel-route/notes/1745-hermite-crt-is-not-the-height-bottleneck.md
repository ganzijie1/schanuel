# Note 1745. Hermite--CRT is not the height bottleneck

## 1. Result and exact remaining lemma

Put

\[
 h_d=\begin{cases}m-1,&d=0,\\m-|d|,&0<|d|<m,\end{cases}
 \qquad
 S_m(q)=\prod_{|d|<m}(q-d)^{h_d}.
\]

Thus `deg S_m=sum_d h_d=m^2-1`.  Let

\[
 N_m(q,b)=S_m(q)C_m(q,b)^{-1};
\]

the harmless anchor denominator of Note 1742 may be restored at the end.
This note proves the following reduction.

> **Hermite--CRT reduction.**  For fixed-height rational `b != 0,1`, the
> desired estimate
> \[
>  H(N_m)=O(m^2\log(m+1))                              \tag{1.1}
> \]
> follows from the local collision-unit estimate
> \[
> h\left([\epsilon^t](H_d(\epsilon)^{-1})_{r,\ell}\right)
> \le O(m^2\log(m+1))                                  \tag{1.2}
> \]
> uniformly for
> \[
> |d|<m,\quad 0\le r<m,\quad 0\le\ell<h_d,
> \quad 0\le t<h_d-\ell.                              \tag{1.3}
> \]

Here `H_d` is the residual unit matrix in the exact local factorization
of Note 1742.  Conversely, the collision jets of `N_m` recover precisely
the weighted combinations of this triangular wedge.  Thus (1.2), or an
equivalent bound for those combinations, is the smallest local statement
left by this method.  No bound on the whole power-series inverse is needed.

Sections 2--5 prove that Hermite interpolation, merging the `2m-1`
collision points, the derivative change of basis, and the coefficient at
infinity each cost only `O(m^2 log m)`.  Therefore a cubic loss cannot be
blamed on CRT.  It occurs only if `H_d^{-1}` is estimated by a generic
adjugate.

This is a reduction, not a proof of (1.2).  Hence (1.1) is still open.

## 2. Exact local jet formula

Write `q=d+epsilon`, `h=h_d`.  Let `U_d` be the row change from
`u`-coefficients to derivatives at `u=b^d`:

\[
 (U_d)_{\ell k}=k^{\underline\ell}b^{d(k-\ell)}
 \quad(k\ge\ell),\qquad (U_d)_{\ell k}=0\quad(k<\ell). \tag{2.1}
\]

Note 1742 gives the exact factorization

\[
 U_dC_m(d+\epsilon,b)=D_d(\epsilon)H_d(\epsilon),
\]
\[
 D_d=\operatorname {diag}
 (\epsilon^h,\epsilon^{h-1},\ldots,\epsilon,1,\ldots,1),
 \qquad \det H_d(0)\ne0.                               \tag{2.2}
\]

Set `S_{m,d}=S_m/(q-d)^h`.  From (2.2),

\[
 N_m(d+\epsilon)
 =S_{m,d}(d+\epsilon)H_d(\epsilon)^{-1}
 \operatorname {diag}(1,\epsilon,\ldots,\epsilon^{h-1},
                       \epsilon^h,\ldots,\epsilon^h)U_d. \tag{2.3}
\]

Reducing modulo `epsilon^h`, every column numbered `ell>=h` disappears.
In column `ell<h`, only coefficients of `H_d^{-1}` through order
`h-1-ell` survive.  This proves exactly the wedge (1.3), rather than the
much stronger and unnecessary task of bounding all jets of all columns.

The entries of `U_d` have logarithmic height

\[
 O(m^2h(b)+m\log(m+1)),                                \tag{2.4}
\]

because `|d|<m`, and there are only `m` summands in (2.3).  Thus (2.1)
does not introduce a cubic loss.

## 3. Height of the local CRT inverses

For each collision point define

\[
 S_{m,d}(q)=\prod_{e\ne d}(q-e)^{h_e},\qquad
 T_d(q)S_{m,d}(q)\equiv1\pmod{(q-d)^{h_d}},
 \quad\deg T_d<h_d.                                    \tag{3.1}
\]

The coefficients of `T_d` are the first `h_d` terms of

\[
 {1\over S_{m,d}(d+\epsilon)}
 ={1\over a_d}\prod_{e\ne d}
   \left(1+{\epsilon\over d-e}\right)^{-h_e},
 \qquad
 a_d=\prod_{e\ne d}(d-e)^{h_e}.                       \tag{3.2}
\]

This formula gives an elementary uniform estimate.  First,

\[
 \log|a_d|\le (m^2-1)\log(2m).
\]

For a coefficient of order `t<h_d<=m`, expand each factor using
`(-h choose n)=(-1)^n binom(h+n-1,n)`.  A common denominator is obtained
by multiplying `a_d` by

\[
 \prod_{e\ne d}|d-e|^t,
\]

whose logarithm is `O(mt log m)=O(m^2 log m)`.  The number of weak
compositions involved is at most `binom(t+2m-2,t)`, and the product of
their binomial coefficients has logarithm `O(m log m)`.  Adding the terms
therefore changes the height by only `O(m log m)`.  Consequently

\[
 \boxed{H(T_d)=O(m^2\log(m+1))}                         \tag{3.3}
\]

uniformly in `d`.

Also `S_m` is monic with `m^2-1` integer roots counted with multiplicity,
all of absolute value below `m`.  The elementary-symmetric-function bound
gives

\[
 H(S_m),\ H(S_{m,d})=O(m^2\log(m+1)).                  \tag{3.4}
\]

## 4. Hermite reconstruction does not multiply the height by m

Let `J_d(F)` denote the Taylor polynomial of `F(d+epsilon)` of degree
less than `h_d`.  For every polynomial `F` of degree less than
`D=m^2-1`, the exact CRT formula is

\[
 F(q)\equiv
 \sum_{|d|<m}S_{m,d}(q)
 \left[T_d(q)J_d(F)(q)\right]_{(q-d)^{<h_d}}
 \pmod {S_m(q)}.                                      \tag{4.1}
\]

Both sides have degree below `D`, so the congruence is equality after
taking the remainder modulo `S_m`.

Suppose every coefficient of every local jet has height at most `B`.
Equations (3.3)--(3.4), polynomial multiplication of degrees at most
`D`, and addition of only `2m-1` summands give

\[
 H(F)\le B+O(m^2\log(m+1)).                            \tag{4.2}
\]

The important point is that coefficient height is logarithmic.  Merging
`2m-1` nodes adds `log(2m-1)` plus the already quadratic height of the
cardinal polynomials; it does not multiply `B` by `m`.  Polynomial degree
and coefficient height are separate ledgers throughout this argument.

Applying (4.2) entrywise to (2.3) proves the finite-collision part of the
reduction in Section 1.

## 5. The one coefficient at infinity

The degree bound of Note 1742 is

\[
 \deg_q(N_m)_{r,k}\le D-e_k,
 \qquad e_k=k(2m+1-2k).                                \tag{5.1}
\]

Thus CRT already determines every column `k>0`, since its degree is less
than `D`.  Only column `k=0` can contain a multiple of `S_m`.

Scale row `k` of `C_m` by `q^{-e_k}` and pass to `q=infinity`.  Notes
1739 and 1744 show that the limiting matrix is anti-triangular: row `k`
is supported in columns `r<=m-1-k`.  Solving its first inverse column by
back substitution leaves a single possible entry, the reciprocal of the
row-zero anti-diagonal coefficient.  That coefficient is

\[
 \gamma_{0,m-1}=b^{\binom m2}V_{m-1},
 \qquad V_{m-1}=\prod_{j=1}^{m-2}j!.                  \tag{5.2}
\]

Its logarithmic height is `O(m^2(log(m+1)+h(b)))`.
Therefore the quotient of column zero by the monic polynomial `S_m` has
the same quadratic height bound.  Restoring
`b^{binom(m,2)}(b-1)^{m(m-1)}` from Note 1742 still costs only quadratic
height.

Together with Section 4, this proves that (1.2) is the only unresolved
height input.

## 6. Why the generic adjugate stops at cubic height

The unit condition `det H_d(0) != 0` proves regularity but gives no sharp
height estimate.  Applying Cramer's rule independently to `H_d` retains
`m` rows each of quadratic aggregate size and reproduces the known
`O(m^3 log m)` bound.  The desired gain must therefore use the special
confluent alternant structure of `H_d`, and only on the wedge (1.3).

A sufficient next theorem is the following fully local statement.

> **Collision-unit wedge lemma.**  After the derivative row change (2.1)
> and the exact divisions in (2.2), the first `h_d` columns of
> `H_d(epsilon)^{-1}`, truncated in column `ell` modulo
> `epsilon^(h_d-ell)`, have logarithmic coefficient height
> `O(m^2(log(m+1)+h(b)))`, uniformly for `|d|<m`.

Proving this lemma closes the clean-family numerator-height estimate with
no further global determinant or interpolation problem.

## 7. Exact data and checker

At `b=3`, exact interpolation gives

\[
\begin{array}{c|rrrrrr}
m&1&2&3&4&5&6\\ \hline
H_{\rm bits}(S_mC_m^{-1})&1&2&9&21&44&73\\
\deg_q(S_mC_m^{-1})&0&3&8&15&24&35.
\end{array}                                             \tag{7.1}
\]

The degree is exactly `m^2-1` for `m>=2`; the bit data are consistent
with a quadratic bound but are not used as proof.

`tools/check-hermite-crt-clean-inverse.py` checks the exact multiplicity
sum, constructs the truncated reciprocal (3.2), verifies its defining
congruence, and reconstructs every entry of `S_mC_m^{-1}` from all
collision jets plus the one coefficient at infinity for `m<=4`.

