# The finite right wall is a relative `D`-Toeplitz/Ferrers border

## 1. The finite active Toeplitz map

Use the active block of Note 1133,

\[
 D(t)=\sum_{k\ge0}D_kt^k,
\]

with deficit rows `2,...,R-1` and chart columns `C_s^sharp`.  At source
cutoff `B`, define the finite block Toeplitz matrix

\[
 \mathcal T_B(D)_{(q,d),(u,c)}
 =[t^{q-u}]D_{d,c}(t),
 \quad 0\le q,u<B.                                      \tag{1}
\]

The coefficient is understood to be zero for `q<u`.  Let `W_m(D)` be the
same coefficient matrix restricted to the complete actual Ferrers wall at
level `m`, including its row-dependent source mask and source
normalization.  Thus the active lower-kernel/right-wall problem is

\[
 \mathcal T_B(D)y=0,
 \qquad W_m(D)y=e_{r_m},
 \quad r_m=(B+m,2).                                      \tag{2}
\]

This formulation removes the two inert chart channels, but keeps the
finite right wall exactly.

## 2. Exact relative-border condition

Put `r=rank T_B(D)`.  Choose lower-row and source-column sets `I,J`, both
of size `r`, with

\[
 A=\mathcal T_B(D)[I,J],\qquad \det A\ne0,                \tag{3}
\]

and let `U` be complementary source columns.  Reduction of the actual wall
modulo the lower Toeplitz image is the Schur matrix

\[
 \boxed{
 S_m=W_m[:,U]-W_m[:,J]A^{-1}\mathcal T_B(D)[I,U].}        \tag{4}
\]

The deficit-two right-wall no-backflow/isolated-probe condition is exactly

\[
 \boxed{
 \operatorname{rank}S_m
 =\operatorname{rank}S_m[\text{rows}\ne r_m]+1.}          \tag{5}
\]

Put `k=rank S_m`.  Equivalently, all three of the following hold:

1. there are wall rows `R` containing `r_m` and probe columns
   `U_0 subset U`, with `|R|=|U_0|=k`, such that

\[
 \det S_m[R,U_0]\ne0;                                    \tag{6}
\]

2. every `k x k` minor using only rows different from `r_m` vanishes;
3. some `(k-1) x (k-1)` minor using only those rows is nonzero.

The last two conditions say exactly that deleting `r_m` leaves rank
`k-1`; a single nonzero cofactor of (6) would not by itself exclude a
different full-rank minor away from the target.  Clearing the lower pivot
denominator turns the first determinant into the finite
Toeplitz/Ferrers border

\[
 \boxed{
 \det\begin{pmatrix}
  \mathcal T_B(D)[I,J]&\mathcal T_B(D)[I,U_0]\\
  W_m[R,J]&W_m[R,U_0]
\end{pmatrix}\ne0.}                                     \tag{7}
\]

The cleared form of condition 2 is the complete family

\[
 \boxed{
 \det\begin{pmatrix}
  \mathcal T_B(D)[I,J]&\mathcal T_B(D)[I,U']\\
  W_m[R',J]&W_m[R',U']
 \end{pmatrix}=0}
 \quad
 \begin{matrix}
 r_m\notin R',\\ |R'|=|U'|=k,
 \end{matrix}                                             \tag{7a}
\]

for every such pair `(R',U')`.  The cleared rank-`k-1` witness is

\[
 \boxed{
 \det\begin{pmatrix}
  \mathcal T_B(D)[I,J]&\mathcal T_B(D)[I,U_-]\\
  W_m[R_-,J]&W_m[R_-,U_-]
 \end{pmatrix}\ne0}
 \quad
 \begin{matrix}
 r_m\notin R_-,\\ |R_-|=|U_-|=k-1.
 \end{matrix}                                             \tag{7b}
\]

The triple (7), (7a), (7b) is the precise right-wall condition missing
after the active-chart minor theorems.  Note 1135 on the transition to the
plateau now supplies every associated-graded transition/plateau pivot
column and matched row, with cumulative determinant `+-1`.  It therefore
gives a complete associated-graded candidate for `A`.  It does not by
itself lift that candidate through the exact finite Toeplitz convolution,
nor prove the nonvanishing wall border (7), the vanishing family (7a), or
the lower-rank witness (7b).

## 3. Why reflection does not close the border

The arm polynomials in the associated graded packet have elementary
reflection identities, but the exact entries of `D(t)` contain both

\[
 (1+tw)^{-a}
 \quad\text{and}\quad
 (e^{tw^2}-1)^v.                                          \tag{8}
\]

They are infinite power series in `t`.  Truncation at `u=B-1` is therefore
not coefficient reversal of the unsaturated left edge.  In particular
there is no proved identity of the form

\[
 \mathcal T_B(D)=P\mathcal T_B(D)^TQ                         \tag{9}
\]

with row/column permutations and diagonal units that preserve the actual
Ferrers mask.  The known polynomial reflection exchanges associated
symbols, but does not commute with the finite source projection.  Hence it
does not turn the `+-1` minors of Note 1134 into (7).

## 4. Exact first reciprocal-factorial border

If the relative Schur matrix in (4) is identified, up to sign-controlled
unitriangular factors, with the reciprocal-factorial kernel of Note 1106,
then its first genuinely nontrivial border has order two.  For consecutive
indices beginning at `a>=0` it is

\[
 H_a=
 \begin{pmatrix}
  1/a!&1/(a+1)!\\
  1/(a+1)!&1/(a+2)!
 \end{pmatrix},
\]

and its exact factor is

\[
 \boxed{
 \det H_a=-{1\over
 (a+2)(a+1)^2(a!)^2}.}                                    \tag{10}
\]

At the first indices this is `-1/2`.  More generally, for row gap `rho>0`
and column gap `gamma>0`, putting `a=r_0+c_0`, the order-two factor is

\[
 {1\over a!(a+\rho+\gamma)!}
 -{1\over(a+\gamma)!(a+\rho)!}<0.                         \tag{11}
\]

This is exactly the order-two case of Note 1106 and includes the required
column-sorting sign.

Equation (10) is the first exact factor of the reciprocal-factorial
**model**.  It is not yet an exact factor of the actual right-wall border
(7), because no existing note proves the required factorization

\[
 S_m=U_mH_mV_m                                             \tag{12}
\]

with `U_m,V_m` invertible triangular and `H_m` an ordered
reciprocal-factorial minor.  Note 1106 proves nonvanishing after (12); it
does not prove (12).

## 5. The smallest actual finite obstruction

Page `s=1` has only the terminal logarithm border and its normalized factor
is `1`; it is the trivial order-one case.  The next possible border is the
order-two transition on page `s=2`.  The transition theorem now specifies
the associated-graded pivot columns and rows, but it has not yet proved
that their exact finite Toeplitz lift is a full-rank lower pivot `A`.
Before that lift and its ordering are fixed, there is no basis-independent
scalar that can be called "the" page-two border factor: changing the lower
pivot chart multiplies individual Schur minors by nonzero pivot minors.

The exact rational page-two computation of Note 1136 now shows that the
level-one actual border in the canonical lower pivot chart is

\[
 {251493034078961987\over 2^{74}3^{10}5^6 7^2 29},
\]

not `-1/2`.  Thus (10) was only a model candidate and cannot be identified
with the actual page-two factor without substantial nontrivial triangular
factors.  A valid all-page completion must do one of
the following:

1. lift the prescribed transition/plateau Ferrers pivots through the exact
   finite Toeplitz convolution and factor (7) directly; or
2. prove the uniform triangular equivalence (12), after which Note 1106
   supplies every sign and nonvanishing statement.

The `d=2` endpoint symbol and the unsaturated `+-1` packets alone do not
imply either assertion.

## 6. Verification of the model factor

Run

```text
python tools/check-right-wall-reciprocal-border.py --limit 8
```

The checker uses exact rational arithmetic.  It verifies (10) for
`0<=a<=8` and the negative sign of every order-two reciprocal-factorial
minor with row and column indices in the displayed range.  This is a
regression test for the model factor, not evidence for the unproved actual
factorization (12).
