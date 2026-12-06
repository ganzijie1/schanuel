# Note 1937. The high Gamma border is a strict Laplace--Chebyshev column

## 1. Put the border and the ordinary columns under one integral

Retain

\[
 L=59N,\qquad s=7N,\qquad q=L-s=52N,\qquad g=4N.
\]

The identity

\[
 {x^r\over r+L}=x^{-L}\int_0^x y^{r+L-1}\,dy
\]

and Fubini put the adapted border column of Note 1932 into the same
continuous pairing as the ordinary columns.  For the high monomial
\(S_{L+1}(y)=y^{L+1}/(1+y)\), the complete high-component matrix is

\[
 M^{H}_{k,j}=\int_0^\infty {y^{2L}\over1+y}
 H_k^{(2L+1)}((1+y)^{-1})v_j(y)\,dy,               \tag{1.1}
\]

where

\[
 \begin{split}
 v_0(y)&=\int_y^\infty e^{-x}x^{-q}\,dx,\\
 v_j(y)&=e^{-y}y^{-q+j},\qquad1\le j<g.            \tag{1.2}
 \end{split}
\]

All integrals converge.  Near zero, the common weight times the worst
column is \(O(y^{L+s+1})\); at infinity the exponential factor wins.

## 2. The incomplete-Gamma border is a Laplace transform

Factor the positive quantity \(e^{-y}y^{1-q}\) from every row of the
column evaluation determinant.  The reduced border is

\[
 \begin{split}
 H(y)&={v_0(y)\over e^{-y}y^{1-q}}\\
 &=e^yy^{q-1}\int_y^\infty e^{-x}x^{-q}\,dx\\
 &=\int_0^\infty {e^{-yt}\over(1+t)^q}\,dt.        \tag{2.1}
 \end{split}
\]

The last equality follows from \(x=y(1+t)\).  Hence, for every
\(m\ge0\),

\[
 (-1)^mH^{(m)}(y)
 =\int_0^\infty {t^me^{-yt}\over(1+t)^q}\,dt>0.   \tag{2.2}
\]

Thus \(H\) is strictly completely monotone, not merely positive.

There is also a useful prefix-Wronskian form.  Put
\(h(y)=e^{-y}y^{-q}\), so that \(v_0=hF\), \(v_j=hy^j\), and
\(F=yH\).  The Euler-operator identity

\[
 \prod_{m=1}^k(\theta-m)F
 =y^{k+1}H^{(k)}
 =(-1)^ky^{k+1}\int_0^\infty
 {t^ke^{-yt}\over(1+t)^q}\,dt
\]

gives, after the matching \(k\) column swaps,

\[
 \boxed{W(v_0,\ldots,v_k)(y)
 =h(y)^{k+1}\left(\prod_{m=1}^{k-1}m!\right)y^{k+1}
 \int_0^\infty {t^ke^{-yt}\over(1+t)^q}\,dt>0.}   \tag{2.3}
\]

Thus every prefix, not only the full family, is a positive ECT system.

## 3. The full column determinant has one strict sign

For \(0<y_1<\cdots<y_g\), row factorization gives

\[
 \det(v_j(y_i))_{i,j=0}^{g-1}
 =\prod_{i=1}^g e^{-y_i}y_i^{1-q}
 \det\begin{pmatrix}
 H(y_i)&1&y_i&\cdots&y_i^{g-2}
 \end{pmatrix}_{i=1}^g.                            \tag{3.1}
\]

Move the first column to the end and use the divided-difference
alternant identity.  Since a divided difference is an average of the
corresponding derivative, (2.2) yields

\[
 H[y_1,\ldots,y_g]\quad\hbox{has sign}\quad(-1)^{g-1}.
\]

The column move contributes the same sign.  Therefore

\[
 \boxed{\det(v_j(y_i))_{i,j=0}^{g-1}>0}            \tag{3.2}
\]

for every strictly increasing positive node set.  Strictness also
follows directly by inserting (2.1): the divided difference of
\(e^{-ty}\) has strict sign for every \(t>0\), and the density in (2.1)
is positive there.

## 4. High-component normality, including the border

By Note 1934, the row determinant

\[
 \det H_k^{(2L+1)}((1+y_i)^{-1})
\]

has the fixed reversal sign on \(y_1<\cdots<y_g\).  Equation (3.2) has
the opposite factor independent of the nodes.  Andreief's identity
applied to (1.1) therefore has a strictly signed integrand on the whole
ordered chamber.  Consequently

\[
 \boxed{\det M^H\ne0\quad\hbox{for every }N\ge1.}  \tag{4.1}
\]

This closes the rational-border gate for the high Gamma component.  It
does not yet prove the original two-component determinant nonzero: the
low component must still be compared with the smallest singular angle
of this now-proved high pairing.  Note 1936 supplies the measure-norm
smallness, but not yet that angle conversion.

Run

    python tools/check-note1937-high-gamma-border.py
