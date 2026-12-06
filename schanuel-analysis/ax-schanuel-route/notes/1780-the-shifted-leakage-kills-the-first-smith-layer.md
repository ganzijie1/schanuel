# Note 1780. The shifted leakage kills the first Smith layer

## 1. Result

Let `G_n`, `T`, `U`, and `K_n=T G_n U` be as in Note 1778.  Write the
full special leakage system in the exact factorization of Note 1772 as

\[
 D_nz=y,\qquad D_n=R G_n E W,\qquad c=R^{-1}y.          \tag{1.1}
\]

Thus `G_n x=c` with `x=EWz`.  In the shifted/falling-factorial basis put

\[
 c'=Tc,\qquad x'=U^{-1}x,
 \qquad K_nx'=c'.                                      \tag{1.2}
\]

Then the special leakage column satisfies the all-`n` identity

\[
 \boxed{c'_0=0.}                                      \tag{1.3}
\]

Moreover the exact first-row content

\[
 C_n(b)=b^{1+n(n+1)/2}\prod_{j=1}^{n+1}j!             \tag{1.4}
\]

found in Note 1778 is common to every nonzero maximal minor in the
properly homogenized augmented system.  It cancels completely from the
primitive affine tuple.

This proves the first augmented Smith cancellation by an explicit
low-height column operation.  It does not yet prove the desired
`O(n^2(log n+h(b)))` bound for the remaining primitive tuple; further
Smith layers must be treated similarly.

## 2. Why the transformed leakage starts with zero

The first row of `T` is `T_(0s)=(-b^(n+1))^s`.  Note 1775 gives

\[
 e_0^TD_n^{-1}=\alpha_nT_{0,*}R^{-1},                 \tag{2.1}
\]

where

\[
 \alpha_n={(-1)^n\over
 b^{1+n(n+1)/2}(n+2)!\prod_{j=1}^{n+1}j!}.
\]

Multiplying (2.1) by `D_n=R G_n E W` gives

\[
 e_0^T=\alpha_nT_{0,*}G_nEW.                          \tag{2.2}
\]

The special leakage solution satisfies `z_0=0` by Note 1758.  Hence

\[
 c'_0=T_{0,*}c=T_{0,*}G_nEWz
       =\alpha_n^{-1}e_0^Tz=0,                         \tag{2.3}
\]

proving (1.3).  Thus the zero is forced by the cardinal leakage identity;
it is not extrapolated from exact packets.

## 3. An explicit primitive-row column operation

By Note 1778, the first row of `K_n` is

\[
 C_n(b)a^T,                                             \tag{3.1}
\]

where `a` is the falling-factorial coefficient vector of
`prod_(j=1)^n(z-j)`.  Its last coordinate is one, so `a` is primitive.

Construct `V in GL_(n+1)(Z)` explicitly: move the last column to the
first position, then subtract the appropriate multiple of that first
column from every other column.  Up to the permutation sign,

\[
 a^TV=(1,0,\ldots,0).                                  \tag{3.2}
\]

The coefficients `a_j` are finite differences of a monic degree-`n`
polynomial with roots `1,...,n`; hence

\[
 h(V)=O(n\log(n+1)).                                   \tag{3.3}
\]

Put `\widetilde K=K_nV`.  Equations (1.3) and (3.2) give

\[
 \widetilde K=
 \begin{pmatrix}C_n&0\\ r&L_n\end{pmatrix},
 \qquad c'=\binom0{c_+}.                               \tag{3.4}
\]

## 4. Correct homogenization for a rational leakage column

The column `c'` is generally rational.  Let `q_n` be the least positive
integer such that `bar c=q_n c'` is integral.  For `K_nx'=c'`, the
integral homogeneous Cramer tuple is

\[
 \left[q_n\det K_n:
  \det(K_n[0\leftarrow\bar c]):\cdots:
  \det(K_n[n\leftarrow\bar c])\right].                \tag{4.1}
\]

The base coordinate is `q_n det K_n`, not `det K_n`.  Define

\[
 \widehat\Delta_{n+1}=gcd\left(
 q_n\det K_n,
 \det(K_n[j\leftarrow\bar c])_{0\le j\le n}
 \right).                                              \tag{4.2}
\]

Only if `q_n=1` is this the usual maximal-minor gcd of `(K_n|c')`.

Apply `V`.  In (3.4), replacing column zero by `bar c` gives determinant
zero.  Replacing any other column leaves the top-left entry `C_n`, so its
determinant is `C_n` times the corresponding replacement minor of
`(L_n|q_nc_+)`.  Therefore

\[
 \boxed{
 \widehat\Delta_{n+1}(K_n,c')
 =|C_n|\widehat\Delta_n(L_n,c_+),}                     \tag{4.3}
\]

and

\[
 \boxed{
 {q_n|\det K_n|\over\widehat\Delta_{n+1}(K_n,c')}
 ={q_n|\det L_n|\over\widehat\Delta_n(L_n,c_+)}.}    \tag{4.4}
\]

Thus the whole factorial content (1.4) cancels projectively.  This is a
replacement-minor statement, not merely divisibility of the square
determinant.

## 5. Exact primitive data

At `b=3`, exact packets through `n=4` give

\[
\begin{array}{c|l|c}
n&q_n|\det K_n|/\widehat\Delta_{n+1}&\text{bit height}\\ \hline
1&2^{11}3^5&19\\
2&2^{23}3^{10}&39\\
3&2^{35}3^{16}&61\\
4&2^{52}3^{24}5&93.
\end{array}                                             \tag{5.1}
\]

The full primitive tuples have the same maximum bit heights.  These
values are consistent with a quadratic bound, but do not prove it.

At `b=2` the denominator coordinates are

\[
 2^4,\quad 2^{12}3,\quad 2^{19}3^2,\quad 2^{31}3^4 5. \tag{5.2}
\]

The universal factorial primes visible in the square Smith form are
almost entirely absorbed by augmented content.  No checked packet
exhibits a cubic primitive obstruction.

## 6. Remaining lemma

After the first cancellation the remaining task is recursive: find a
low-height primitive row of `L_n` annihilating `c_+`, or an equivalent
short Bezout combination of its replacement-column minors.  Iterating
such reductions with total cost

\[
 O(n^2(\log(n+1)+h(b)))
\]

would prove the desired primitive affine height bound.  This note proves
the first layer unconditionally; it does not assert that all later layers
have the same form.

## 7. Exact checker

`tools/check-shifted-leakage-augmented-content.py` uses the independently
audited exact special solutions at `b=3`, constructs the transformed
right side, verifies (1.3), performs the explicit primitive-row column
operation, checks (4.3), and reproduces (5.1).
