# Hermite cardinal inversion costs only quadratic-logarithmic height

## 1. The inverse matrix is a CRT basis

Use the balanced matrix of Note 1464 with nodes

\[
 0,1,\ldots,D,\qquad m=D+1,\qquad r=m(D+1)=(D+1)^2,
\]

and

\[
 A_{q,(j,k)}=\left.{d^k\over dx^k}x^q\right|_{x=j},
 \quad 0\leq q<r,\quad 0\leq j,k\leq D.             \tag{1.1}
\]

For every pair `(j,k)`, let `H_(j,k)` be the unique polynomial of degree
less than `r` such that

\[
 H_{j,k}^{(\ell)}(h)=\delta_{jh}\delta_{k\ell}
 \quad(0\leq h,\ell\leq D).                         \tag{1.2}
\]

Then

\[
 H_{j,k}(x)=\sum_{q=0}^{r-1}(A^{-1})_{(j,k),q}x^q.    \tag{1.3}
\]

Thus coefficient bounds for the Hermite cardinal polynomials bound
`A^(-1)` directly; no determinant or adjugate estimate is needed.

## 2. Explicit cardinal polynomial

Put

\[
 M_j(x)=\prod_{0\leq h\leq D,\ h\ne j}(x-h)^m,
 \qquad a_j=M_j(j),\qquad R_j(x)={M_j(x)\over a_j}.   \tag{2.1}
\]

Writing `z=x-j`, define

\[
 U_j(z)={1\over R_j(j+z)}
 =\prod_{h\ne j}\left(1+{z\over j-h}\right)^{-m}
 =\sum_{s\geq0}u_{j,s}z^s.                           \tag{2.2}
\]

Chinese remaindering in
`Q[x]/prod_h (x-h)^m` gives the exact formula

\[
 \boxed{
 H_{j,k}(x)=R_j(x){(x-j)^k\over k!}
       \sum_{s=0}^{m-k-1}u_{j,s}(x-j)^s.}             \tag{2.3}
\]

Indeed, at every other node the factor `R_j` has multiplicity `m`, while
at `j` the product of `R_j` and the truncated inverse is `1` modulo
`z^(m-k)`.  Its degree is at most `mD+m-1=r-1`, so (2.3) is the unique
cardinal polynomial.

## 3. A uniform coefficient bound

For `P=sum c_q x^q`, write `||P||_1=sum |c_q|`.  Since every node is
nonnegative,

\[
 \begin{aligned}
 \|R_j\|_1
 &=\prod_{h\ne j}\left({1+h\over |j-h|}\right)^m\\
 &=\left({(D+1)!\over(j+1)j!(D-j)!}\right)^m
 =\binom{D+1}{j+1}^{m}.                              \tag{3.1}
 \end{aligned}
\]

This exact cancellation is the reason a raw Vandermonde determinant bound
is much too pessimistic for the inverse operator.

Coefficientwise absolute values in (2.2) are bounded by
`(1-z)^(-mD)`.  Hence

\[
 |u_{j,s}|\leq\binom{mD+s-1}{s}.                     \tag{3.2}
\]

Also `||(x-j)^t||_1=(1+j)^t`.  Since every exponent `k+s` in (2.3) is at
most `m-1=D`, equations (2.3)--(3.2) give, for `D>=1`,

\[
 \boxed{
 \|H_{j,k}\|_1\leq U_A(D):=
 \binom{D+1}{\lfloor(D+1)/2\rfloor}^{D+1}
 (D+1)\binom{r-2}{D}(D+1)^D.}                        \tag{3.3}
\]

Consequently

\[
 \max_{a,b}|(A^{-1})_{a,b}|\leq U_A(D),\qquad
 \|A^{-1}\|_{\infty}\leq U_A(D).                   \tag{3.4}
\]

The elementary bounds on the central binomial coefficient and on
`binom(r-2,D)` yield

\[
 \boxed{\log\|A^{-1}\|_{\infty}
 \leq (D+1)^2\log 2+2D\log(D+1)+O(D).}              \tag{3.5}
\]

In particular, the ordinary confluent inverse has logarithmic height
`O(D^2)`, not quartic height.

## 4. Returning to normalized derivatives

Note 1464 uses

\[
 A=\operatorname {diag}(0!,1!,\ldots,(r-1)!)C,
 \qquad C^{-1}=A^{-1}\operatorname {diag}(q!).       \tag{4.1}
\]

Therefore

\[
 \max_{a,b}|(C^{-1})_{a,b}|\leq(r-1)!U_A(D),
 \qquad
 \|C^{-1}\|_{\infty}\leq (r-1)!U_A(D),             \tag{4.2}
\]

and Stirling's formula gives the strict asymptotic upper bound

\[
 \boxed{\log\|C^{-1}\|_{\infty}
 \leq 2D^2\log D+O(D^2).}                            \tag{4.3}
\]

The order is sharp.  Take the endpoint cardinal polynomial with
`j=0,k=D`.  Formula (2.3) reduces to

\[
 H_{0,D}(x)={x^D\over D!}\,{\prod_{h=1}^D(x-h)^m
                              \over(-1)^{mD}(D!)^m}.
\]

Its top coefficient gives the exact entry

\[
 \left|(C^{-1})_{(0,D),r-1}\right|
 ={(r-1)!\over D!(D!)^{D+1}},                         \tag{4.4}
\]

whose logarithm is

\[
 D^2\log D+O(D^2).                                   \tag{4.5}
\]

Combining (4.3) and (4.5),

\[
 \boxed{\log\|C^{-1}\|_{\infty}=\Theta(D^2\log D).} \tag{4.6}
\]

Thus inverse interpolation is asymptotically negligible compared with
the allowance `D^4 log(D)/24`:

\[
 {\log\|C^{-1}\|_{\infty}\over D^4\log D}\longrightarrow0.     \tag{4.7}
\]

This does not contradict Note 1464.  That note measures the determinant
lattice of all `r` normalized rows, whose factorial contributions add over
`q=0,...,r-1`.  The present note measures the largest coefficient/operator
norm of one inverse interpolation map, which pays only the largest single
factorial `(r-1)!`.  The two quantities answer different questions.

`tools/check-hermite-cardinal-inverse.py` constructs the exact rational
inverse for small `D`, verifies (2.3), checks (3.3)--(4.2), and confirms the
endpoint witness (4.4).
