# The terminal diagonal is the next column of a Pascal chain

The low-branch solution left by Note 1233 has an explicit all-order
diagonal.  It is the interpolation of the next column of the Pascal chain
in Note 1232, and its inverse coefficients are exactly the
Leibniz--Hasse coefficients of Note 1216.

## 1. Extending one chain

Fix a low chain `x`.  If its old depth range is

\[
                         0\le q<P,                  \tag{1}
\]

then its scalar parity matrix and the next current column are

\[
 A_{p,q}={R+p\choose q},
 \qquad v_p={R+p\choose P},
 \qquad0\le p<P,                                   \tag{2}
\]

where

\[
                         R=2s+1.                    \tag{3}
\]

The unique solution of `Ay=v` is

\[
 \boxed{
 y_q=(-1)^{P-q-1}{R+P-q-1\choose P-q}.}            \tag{4}
\]

## 2. Negative-binomial proof

Factor `A=LU` as in Note 1232.  Vandermonde also factors the next column:

\[
 {R+p\choose P}
 =\sum_{k=0}^{p}{p\choose k}{R\choose P-k},         \tag{5}
\]

because `p<P`.  Cancelling the unit lower factor `L`, it remains to solve
the upper Toeplitz system

\[
 \sum_{q=k}^{P-1}{R\choose q-k}y_q={R\choose P-k}. \tag{6}
\]

The coefficients of the inverse series are

\[
 [t^j](1+t)^{-R}=(-1)^j{R+j-1\choose j}.            \tag{7}
\]

The coefficient of `t^(P-k)` in
`(1+t)^R(1+t)^(-R)=1`, with its final `j=0` term moved to the other side,
is exactly (6) with (4).  This proves (4) for every `R,P`.

## 3. Return to rational wedge coordinates

The primitive old column of depth `q` was divided by `q!`, while the
outer current column of depth `P` is divided by `P!`.  Therefore the
coordinate in the original rational wedge is

\[
                         X_q={P!\over q!}y_q.         \tag{8}
\]

Put

\[
                         j=P-q.                     \tag{9}
\]

Using

\[
 {P!\over q!}=j!{P\choose j},
 \qquad
 j!{R+j-1\choose j}=R^{\overline j},               \tag{10}
\]

equations (4), (8) give

\[
 \boxed{
 X_q=(-1)^{j-1}{q+j\choose j}R^{\overline j}.}      \tag{11}
\]

Both parity diagonal entries have the same value.  Formula (11) is exactly
the terminal diagonal in Note 1217.  With `j=ell+1` it is the formula of
Notes 1214--1216.

## 4. Support and rank

An inner low column `(delta,0,q,x)` belongs to source distance

\[
                         j=m+1-q-x.                 \tag{12}
\]

Since `x>=0`, source `j` can only use

\[
                         0\le q\le m+1-j=s-2-j.     \tag{13}
\]

This is precisely the claimed support of `2(s-1-j)` scalar rows.  For
every allowed `q`, choose the current outer depth `P=q+j`; then its chain
coordinate has `x=m+1-P`, and (11) supplies a nonzero diagonal entry in
both parities.  Hence the source-`j` block has rank

\[
                         2(s-1-j).                  \tag{14}
\]

Thus the complete support, rank, and signed paired diagonal asserted for
the canonical wedge solution in Note 1217 now hold at every order.  The
separate slope-Popov compatibility bridge of Note 1216 is still required
before transferring this conclusion to every lower quotient row.

## 5. Verification

The checker verifies the abstract extension identity (2)--(4) and compares
(11) with the exact rational coordinate matrix:

```text
python tools/check-canonical-wedge-pascal-extension.py 3 4 5 6 7 8
```
