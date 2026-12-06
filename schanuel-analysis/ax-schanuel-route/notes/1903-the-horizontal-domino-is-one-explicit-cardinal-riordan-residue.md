# The horizontal domino is one explicit cardinal--Riordan residue

## 1. Removing the singular collision

Let \(F_{D,k}(t)=\tau_{D,k}(0,t,t)\).  The collision formula of
Note 1900 can be normalized before taking coefficients.  Put

\[
 {\cal F}_j(t)={C_j(t)-C_j(0)\over t}
   =\sum_{e\geq0}t^e b_{e+1,j},
\]
\[
 {\cal G}_j(t)={C'_j(t)-{\cal F}_j(t)\over t}
   =\sum_{e\geq0}(e+1)t^e b_{e+2,j}.                  \tag{1.1}
\]

Matched column subtraction gives the exact nonsingular determinant

\[
 F_{D,k}(t)=
 \det\bigl(b_{0,j}\ (j<D),{\cal F}_j(t)\ (j<D),
                         {\cal G}_j(t)\ (j<k)\bigr).  \tag{1.2}
\]

In particular

\[
 F_{D,k}(0)=2^{a},\qquad
 {F''_{D,k}(0)\over F_{D,k}(0)}
 =2^{1-a}c_{20}(D,k),\qquad a=k(D-1).                 \tag{1.3}
\]

Thus the horizontal-domino lemma is exactly the assertion that the
logarithmic second jet in (1.3) is a \(2\)-adic integer.

## 2. The exponential Hermite frame

Write

\[
 E_{s,j}=J_N\!\left(e^{-sV}{V^j\over j!}\right).
\]

The constant columns satisfy

\[
 b_{0,j}=E_{0,j},\quad
 b_{1,j}=E_{0,j}-E_{1,j},\quad
 b_{2,j}={E_{0,j}-2E_{1,j}+E_{2,j}\over2}.
\]

The constant column change

\[
 E_0=b_0,\qquad E_1=b_0-b_1,\qquad
 E_2=b_0-2b_1+2b_2                                    \tag{2.1}
\]

turns the base matrix into the ordinary confluent Vandermonde with
nodes \(0,-1,-2\) and multiplicities \(D,D,k\).  Apply the same change
to (1.2), retaining terms through \(t^2\).  The moving node-\(-1\)
columns become

\[
 E_{1,j}+tX_{1,j}+t^2Y_{1,j},
\]
\[
 X_{1,j}=-\tfrac12E_{0,j}+E_{1,j}-\tfrac12E_{2,j},
\quad
 Y_{1,j}=-\tfrac16E_{0,j}+\tfrac12E_{1,j}
          -\tfrac12E_{2,j}+\tfrac16E_{3,j},            \tag{2.2}
\]

and the moving node-\(-2\) columns become

\[
 E_{2,j}+tX_{2,j}+t^2Y_{2,j},
\]
\[
 X_{2,j}=-\tfrac13E_{0,j}+E_{2,j}-\tfrac23E_{3,j},
\quad
 Y_{2,j}=-\tfrac1{12}E_{0,j}+\tfrac12E_{2,j}
          -\tfrac23E_{3,j}+\tfrac14E_{4,j}.            \tag{2.3}
\]

These identities are just the binomial expansions of \(b_2,b_3,b_4\).

## 3. Explicit cardinal polynomials

Let \(H_{1,\ell}\), \(0\leq\ell<D\), and \(H_{2,\ell}\),
\(0\leq\ell<k\), be the cardinal Hermite polynomials for the nonzero
nodes.  In local coordinates they have the closed forms

\[
\begin{aligned}
 H_{1,\ell}(-1+y)
 &=y^\ell(1-y)^D(1+y)^k
   \left[(1-y)^{-D}(1+y)^{-k}\right]_{<D-\ell},\\
 H_{2,\ell}(-2+y)
 &=y^\ell A(y)^D
   \left[A(y)^{-D}\right]_{<k-\ell},\\
 A(y)&=(1-y)(1-y/2).                                  \tag{3.1}
\end{aligned}
\]

Here \([\,]_{<r}\) means truncation before degree \(r\).  Formula (3.1)
is the standard construction \(y^\ell P(y)[P(y)^{-1}]_{<m-\ell}\);
it proves the cardinal conditions directly.  For an integer node
\(-s\), define the finite coefficient vector

\[
 R_s(j)_{i,\ell}=[z^j]H_{i,\ell}(-s+z),
 \qquad i=1,2.                                         \tag{3.2}
\]

This is exactly the coordinate vector of the functional \(E_{s,j}\)
in the confluent Vandermonde dual frame, after the rows belonging to
node zero are omitted.  No inverse matrix remains in (3.2).

Order the retained rows and columns as
\((1,0),\ldots,(1,D-1),(2,0),\ldots,(2,k-1)\), and denote the
corresponding unit vectors by \(e_{1,j},e_{2,j}\).  Define two explicit
\((D+k)\)-square rational matrices \({\cal X},{\cal Y}\) columnwise:

\[
\begin{aligned}
 {\cal X}_{*,(1,j)}
   &=e_{1,j}-\tfrac12R_2(j),\\
 {\cal Y}_{*,(1,j)}
   &=\tfrac12e_{1,j}-\tfrac12R_2(j)+\tfrac16R_3(j),
                                                        &&0\leq j<D,\\
 {\cal X}_{*,(2,j)}
   &=e_{2,j}-\tfrac23R_3(j),\\
 {\cal Y}_{*,(2,j)}
   &=\tfrac12e_{2,j}-\tfrac23R_3(j)+\tfrac14R_4(j),
                                                        &&0\leq j<k.
                                                               \tag{3.3}
\end{aligned}
\]

The omitted \(E_{0,j}\) terms in (2.2)--(2.3) have coordinates only in
the fixed node-zero block.  Since that block has zero moving columns,
they cannot occur in a cyclic trace and hence do not appear in (3.3).

## 4. The exact minimal residue

Jacobi's second formula applied in the exponential Hermite frame gives
the following all-order identity:

\[
\boxed{
 Q_{D,k}:=
 2\operatorname {tr}{\cal Y}
 +(\operatorname {tr}{\cal X})^2
 -\operatorname {tr}({\cal X}^2)
 =2^{1-k(D-1)}c_{20}(D,k).}                            \tag{4.1}
\]

Consequently

\[
\boxed{\mathbf {HD}(D,k)\quad\Longleftrightarrow\quad
       Q_{D,k}\in\mathbf Z_2.}                         \tag{4.2}
\]

Equations (3.1)--(4.2) are the promised exact residual formula.  They
replace an inverse of size \(2D+k\) and a singular coefficient
extraction by two truncated scalar power series and one matrix of size
\(D+k\).

The formula also localizes the obstruction.  The first line of (3.1)
is integral:

\[
 H_{1,\ell}\in\mathbf Z[x],
\]

because both \((1-y)^D(1+y)^k\) and its inverse power series are
integral.  Therefore every possible negative \(2\)-adic valuation in
(4.1) comes from the single family

\[
 y^\ell\bigl((1-y)(1-y/2)\bigr)^D
 \left[\bigl((1-y)(1-y/2)\bigr)^{-D}\right]_{<k-\ell}. \tag{4.3}
\]

This is exactly the upper Riordan symbol in Note 1886.  Thus there is
no second hidden block cancellation: HD is one finite truncated-Riordan
trace congruence.

## 5. The next-bit prediction

Exact evaluation supports the sharper statement

\[
 \boxed{Q_{D,k}\equiv
 \begin{cases}
 k\pmod2,&k<D,\\
 0\pmod2,&k=D.
 \end{cases}}                                          \tag{5.1}
\]

In particular every odd \(k<D\) attains the HD bound exactly.  Formula
(5.1) is consistent with the interpretation of the remaining term as
one truncated Toeplitz boundary: it vanishes when the flag reaches the
full boundary \(k=D\), and otherwise contributes one copy for each
retained column.

At present (5.1), and even the integrality assertion (4.2), still need
an all-order proof of cancellation in (4.3).  The precise remaining
task is now:

> Insert (4.3) into (3.2)--(3.3), reduce (4.1) in the Riordan lattice
> of Note 1886, and prove that its half-integral part vanishes.  The
> next integral residue should then equal \(k\) off the terminal
> boundary and zero on it.

This is strictly narrower than Note 1900's determinant statement and
contains no unspecified inverse, minor packet, or balanced-\(k\)
assumption.  It is an exact minimal residual formula, not a proof of HD.

Run

    python tools/check-note1903-cardinal-riordan-residue.py

to verify the cardinal conditions, formulas (2.2)--(4.1), and the
next-bit pattern in a small exact range.
