# Note 2195. The Cayley-to-confluent transition matrix is explicit

## 1. Setup

Let

\[
 E=\alpha I+N,\qquad N^{r+1}=0,
 \qquad X=(E-I)(E+I)^{-1},
\]

and put

\[
 x=\frac{\alpha-1}{\alpha+1},\qquad y=x^2,
 \qquad Z=\frac{X^2-yI}{y}.                           \tag{1.1}
\]

The matrix \(Z\) is nilpotent with a nonzero linear coefficient.  Since

\[
 X^{2n+1}=X(X^2)^n=Xy^n(I+Z)^n,
\]

the binomial theorem gives an exact coefficientwise transition.

## 2. Closed transition matrix

Define the lower triangular matrix \(U_r(\alpha)=(U_{h,k})_{0\le h,k\le r}\)
by

\[
 \boxed{
 U_{h,k}=y^k[N^h]\,XZ^k.}                            \tag{2.1}
\]

Then, for every \(n\ge0\),

\[
 \boxed{
 [N^h]X^{2n+1}
 =\sum_{k=0}^hU_{h,k}{n\choose k}y^{n-k}.}           \tag{2.2}
\]

Thus \(U_r\) is the exact map from the standard confluent geometric
basis \({n\choose k}y^{n-k}\) to the nilpotent coefficients of the odd
Cayley powers.  There is no interpolation remainder.

The linear coefficient of \(Z\) is \(4/(\alpha^2-1)\), so

\[
 \boxed{
 U_{h,h}=x y^h\left(\frac4{\alpha^2-1}\right)^h.}   \tag{2.3}
\]

Writing \(\sigma=r(r+1)/2\),

\[
 \boxed{
 \det U_r
 =x^{r+1}y^\sigma
  \left(\frac4{\alpha^2-1}\right)^\sigma.}          \tag{2.4}
\]

This replaces the proportional determinant statement of Note 2183 by an
exact equality in the standard falling-factorial normalization.

## 3. Arithmetic cost

For algebraic \(\alpha\ne\pm1\), every entry of \(U_r\) lies in
\(\mathbf Q(\alpha)\).  Equations (2.1)--(2.4) show that its only moving
local factors come from \(\alpha-1\), \(\alpha+1\), the fixed integer
\(2\), and the binomial/falling-factorial change of basis.  In particular,

\[
 h(U_r^{\pm1})=O\bigl(r^2(h(\alpha)+\log(r+1))\bigr). \tag{3.1}
\]

Hence the previously stated condition

\[
 r^2\bigl(h(\alpha)+\log(r+1)\bigr)=o(K\log Q)       \tag{3.2}
\]

is sufficient for this transition to be negligible on the main theta
scale.  No beta-period factor occurs, because Note 2194 inserts that block
by direct sum.

## 4. Exact remaining CRBC issue

The Cayley side of CRBC is now completely normalized.  What remains is
not another rank or scalar calculation inside the Jordan block.  It is
the WPR identification of the theta omitted-row covectors with the same
falling-factorial exponent module on which \(E=\alpha I+N\) acts.

Once that labelled identification is established, the required Cayley
border coefficients are uniquely

\[
 -b_{\theta}U_r(\alpha)^{-1},                         \tag{4.1}
\]

and (2.4) gives their complete transition determinant.  Until WPR is
proved, (4.1) is a conditional formula, not a proof of boundary
cancellation.

Run

```text
python tools/check-note2195-explicit-cayley-transition.py
```

The checker verifies (2.1)--(2.4) symbolically through \(r=4\); the
displayed binomial expansion proves them in every order.
