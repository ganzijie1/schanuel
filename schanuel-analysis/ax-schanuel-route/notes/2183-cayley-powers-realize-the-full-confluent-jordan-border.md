# Note 2183. Cayley powers realize the full confluent Jordan border

## 1. Cayley transform of a generalized exponential block

Let

\[
 E=\alpha I+N,qquad N^{r+1}=0,                       \tag{1.1}
\]

with (alpha\ne\pm1).  On a degree-(r)
polynomial--exponential row, (E) is exactly the shift operator in its
generalized eigenspace.  Put

\[
 X=(E-I)(E+I)^{-1},qquad
 x={\alpha-1\over\alpha+1}.                           \tag{1.2}
\]

Taylor expansion of the rational function
(phi(z)=(z-1)/(z+1)) at (alpha) gives

\[
 X=xI+c_1N+\cdots+c_rN^r,qquad
 c_h={(-1)^{h-1}2\over(\alpha+1)^{h+1}},              \tag{1.3}
\]

and in particular (c_1\ne0).

## 2. Exact confluent geometric form

For every (m\ge0), write

\[
 X^m=\sum_{h=0}^r A_h(m)N^h.                         \tag{2.1}
\]

Since (X=x(I+H)), where (H) is nilpotent with a nonzero linear term,
the binomial theorem gives

\[
 \boxed{A_h(m)=x^mP_h(m),\qquad\deg P_h=h.}           \tag{2.2}
\]

The leading coefficient is

\[
 [m^h]P_h(m)={1\over h!}\left({c_1\over x}\right)^h
 ={1\over h!}\left({2\over\alpha^2-1}\right)^h\ne0. \tag{2.3}
\]

Restricting to odd powers (m=2n+1),

\[
 \boxed{A_h(2n+1)=x(x^2)^nQ_h(n),\qquad\deg Q_h=h.}  \tag{2.4}
\]

Thus the first (r+1) nilpotent levels of the Cayley powers span exactly
the (r+1) confluent geometric sequences with rate (x^2).  Their
collocation matrix on any (r+1) consecutive cutoffs is a nonzero
Vandermonde--Pascal confluent determinant.

## 3. Match with the labelled polynomial thickness

For a row (p(h)\alpha^h), (deg p\le r), the shift in (h) acts as
the Jordan block (1.1) after the standard falling-factorial change of
basis.  Therefore the operator-level Cayley series

\[
 \log E=2\sum_{n\ge0}{X^{2n+1}\over2n+1}              \tag{3.1}
\]

does not merely have the correct scalar eigenvalue.  At every generalized
level it supplies exactly the confluent column space identified abstractly
in Note 2182.

For algebraic (alpha), all (c_h) are algebraic and their finite-place
denominators are powers of (alpha+1).  The block-covolume theorem of
Note 2152 applies to the whole Jordan block, so these denominators must be
charged collectively rather than once per entry.

This proves the Cayley/Jordan rate and column-space statement inside every
polynomial--exponential label block.  It does **not** by itself identify
the discrete exponent axis with the theta--Ferrers relation-jet axis; that
additional comparison is WPR, as clarified in Note 2184.  No equality such
as (q^2=\alpha) is required inside the Cayley block: its intrinsic rate is

\[
 x^2=\left({\alpha-1\over\alpha+1}\right)^2.          \tag{3.2}
\]

## 4. Remaining boundary equation

After choosing the falling-factorial Jordan basis, the (r+1) Cayley
border columns span the full generalized eigenspace.  If WPR identifies
the omitted theta-jet columns with this same discrete exponent module,
there is then a unique change-of-basis matrix (U_r(alpha)), triangular
with nonzero diagonal determined by (2.3).

The remaining CRBC statement is no longer a rank question.  It is the
exact scalar/matrix equality

\[
 \boxed{
 \text{theta leak vector}
 +\text{Cayley border vector}\,U_r(\alpha)=0.}         \tag{4.1}
\]

The transition determinant of (U_r(alpha)) is explicit from (2.3): up
to a rational factorial/Pascal unit,

\[
 \det U_r(\alpha)
 \sim\prod_{h=0}^r\left({2\over\alpha^2-1}\right)^h. \tag{4.2}
\]

Consequently its logarithmic height is (O(r^2h(\alpha)+r^2\log r)).
On a thin slice (r=o(\sqrt K)) this is (o(K)), hence
(o(K\log Q)) whenever (log Q\) has a positive scale.  The safer
condition (r^2\log r=o(K\log Q)) is the exact transition-height
requirement.

The next calculation is to write (U_r(alpha)) coefficientwise and test
(4.1) against the final-row theta leak.  Failure can now only be a scalar
normalization or truncation-endpoint term, not a missing column direction.

Run

    python tools/check-note2183-cayley-jordan-border.py
