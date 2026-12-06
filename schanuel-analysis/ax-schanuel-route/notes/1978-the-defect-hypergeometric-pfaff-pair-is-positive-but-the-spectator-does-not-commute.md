# Note 1978. The defect Pfaff pair is positive, but the spectator does not commute

## 1. Exact `d=4` value

Use the endpoint-defect formula of Note 1977 and put

\[
 M=n-3,\qquad b=118N-n,\qquad C=66N-n+4.
\]

For `n<=4N`, all of `b+3`, `b+4`, and `C` are positive.  The normalized
four-particle sum is exactly

\[
 \boxed{
 {}_3F_3^{(1)}\!\left(
 \begin{matrix}-M,-M,b+4\\4,b+3,C\end{matrix};-I_4\right).}       \tag{1.1}
\]

Here

\[
 {}_pF_q^{(1)}(\mathbf a;\mathbf c;X)
 =\sum_\lambda {\prod_i(a_i)_\lambda\over\prod_j(c_j)_\lambda}
 {s_\lambda(X)\over h_\lambda}.                              \tag{1.2}
\]

This is the precise Jack/Schur matrix-hypergeometric identification;
no limiting passage is involved.

## 2. The tempting positive Pfaff subpair

Ignore the second `-M` and the denominators `4,C` momentarily.  Matrix
Pfaff gives

\[
 {}_2F_1^{(1)}(-M,b+4;b+3;X)
 =\det(I-X)^M
 {}_2F_1^{(1)}\!\left(-M,-1;b+3;X(X-I)^{-1}\right).       \tag{2.1}
\]

At `X=-I_4`, the new argument is `I_4/2`.  The parameter `(-1)_lambda`
forces `lambda_1<=1`, so only columns `(1^r)`, `0<=r<=4`, remain.
On these columns, `(-M)_lambda(-1)_lambda>0`; all denominators and
Schur values at `I_4/2` are positive.  Thus the transformed isolated
`2F1` is manifestly positive.

This is the closest available Euler/Pfaff positivity mechanism in the
actual parameter chamber.

## 3. Why it does not transform the full `3F3`

The omitted Schur-diagonal multiplier is

\[
 \eta_\lambda={(-M)_\lambda\over(4)_\lambda(C)_\lambda}.          \tag{3.1}
\]

It has sign `(-1)^|lambda|`, and a Pfaff transformation mixes Schur
degrees through both the determinant prefactor and the rational change
of matrix argument.  Therefore this multiplier cannot be carried
through (2.1) coefficientwise.

There is a short exact disproof of the naive lift.  If it were valid,
one would have

\[
 {}_3F_3^{(1)}(-M,-M,b+4;4,C,b+3;X)
 \stackrel?=\det(I-X)^M
 {}_3F_3^{(1)}(-M,-M,-1;4,C,b+3;X(X-I)^{-1}).             \tag{3.2}
\]

Set `X=tI_4` and compare the coefficient of `t`.  The left side gives

\[
 {M^2(b+4)\over C(b+3)},                                  \tag{3.3}
\]

whereas the right side gives

\[
 -4M+{M^2\over C(b+3)}.                                   \tag{3.4}
\]

Their difference is

\[
 {M(4C+M)\over C}>0.                                      \tag{3.5}
\]

Thus (3.2), and the
proposed direct Euler reduction to positive parameters, is false
already in Schur degree one.

The obstruction is also visible after the formal parameter change:
the pair `(-M,-1)` contributes a positive sign, but the spectator
`(-M)` in (3.1) restores the alternating parity.

## 4. Complementation does not remove the parity

The series terminates in the rectangle `lambda subseteq M^4`.  Under
rectangle complementation `lambda -> mu=M^4/lambda`,

\[
 (-1)^{|\lambda|}=(-1)^{4M-|\mu|}=(-1)^{|\mu|}.           \tag{4.1}
\]

Hence endpoint complementation can rearrange the Pochhammer factors but
cannot turn the alternating Schur sum into a positive one at even
matrix size.

## 5. Remaining viable use of the hypergeometric form

There is no standard `3F3` Euler transformation analogous to (2.1),
and the only unit-separated pair is in the reverse beta-integral
orientation `(b+4)/(b+3)`.  A proof must therefore add a new ingredient:

1. a signed Schur involution compatible with the spectator multiplier;
2. a contiguous/Sekiguchi inequality for the unit-separated pair; or
3. a direct positivity theorem for this terminating `3F3` at `-I_4`.

The Pfaff calculation is still useful: it identifies exactly which
two-parameter subsystem is positive and localizes the remaining sign
to one diagonal Schur multiplier.

Run

    python tools/check-note1978-defect-pfaff-obstruction.py
