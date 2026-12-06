# Note 1673. Three-knot conditional Dirichlet splines are totally positive through multiplicity two

## 1. Normalize the three knots

Let \(U\sim {\rm Dir}(T,T,T)\), let

\[
 Z=x_1U_1+x_2U_2+x_3U_3,
 \qquad h_{n,T}(z)=\mathbf E(U_n\mid Z=z),
\]

and assume \(x_1<x_2<x_3\).  An affine change of the knots reduces the
calculation to

\[
 x_1=0,\qquad x_2=c,\qquad x_3=1,
 \qquad 0<c<1.                                             \tag{1.1}
\]

The original variables are recovered by replacing

\[
 c={x_2-x_1\over x_3-x_1},\qquad
 z={Z-x_1\over x_3-x_1}.                                  \tag{1.2}
\]

On the fibre \(Z=z\), put \(U_2=t\).  Then

\[
 U_3=z-ct,\qquad U_1=1-z-(1-c)t,
 \qquad 0\leq t\leq L(z),                                 \tag{1.3}
\]

where

\[
 L(z)=\min\left({z\over c},{1-z\over1-c}\right).
\]

The conditional density in \(t\), up to a constant which cancels in every
conditional expectation, is

\[
 \{(1-z-(1-c)t)t(z-ct)\}^{T-1}.                            \tag{1.4}
\]

Thus the requested formula is an elementary one-dimensional beta integral.

## 2. The explicit \(T=1\) functions

For \(0\leq z\leq c\), uniform averaging on the fibre gives

\[
 (h_{1,1},h_{2,1},h_{3,1})
 =\left(1-{(1+c)z\over2c},{z\over2c},{z\over2}\right).    \tag{2.1}
\]

For \(c\leq z\leq1\), it gives

\[
 (h_{1,1},h_{2,1},h_{3,1})
 =\left({1-z\over2},{1-z\over2(1-c)},
 { (2-c)z-c\over2(1-c)}\right).                           \tag{2.2}
\]

The functions are nonnegative and sum to one.  In the column order
\(1,2,3\), all ordered collocation minors are nonnegative.  For three
ordered points \(a<b<d\), the third-order determinant is zero if all three
points lie on the same side of \(c\).  In the two crossing cases it is

\[
 \det h(a,b,d)=
 \begin{cases}
 -{(a-b)(c-d)\over2c(c-1)},&a<b<c<d,\\[4pt]
 -{(a-c)(b-d)\over2c(c-1)},&a<c<b<d,
 \end{cases}                                               \tag{2.3}
\]

and is positive.  The second-order minors follow either directly from
(2.1)--(2.2), or by monotonicity of the three ordered ratios.

Consequently \(\{h_{1,1},h_{2,1},h_{3,1}\}\) is a weak totally positive
partition of unity.  It is **not** a strict Chebyshev system: on either
open knot interval all three functions belong to the two-dimensional
space of affine functions, so a nonzero linear combination vanishes on an
entire interval.  This is the precise qualification hidden by a casual
appeal to B-spline total positivity.

## 3. The explicit \(T=2\) functions

For \(0<z<c\), put

\[
 \Delta_L(z)=2c-(1+c)z.
\]

Integrating \(s(1-s)(A-Bs)\) on \(0<s<1\), with
\(A=1-z\) and \(B=(1-c)z/c\), gives

\[
\begin{split}
h_{1,2}(z)&={3c^2z^2-10c^2z+10c^2+4cz^2-10cz+3z^2
 \over5c\Delta_L(z)},\\
h_{2,2}(z)&={z\{5c-(2c+3)z\}\over5c\Delta_L(z)},\\
h_{3,2}(z)&={z\{5c-(3c+2)z\}\over5\Delta_L(z)}.
\end{split}                                                \tag{3.1}
\]

For \(c<z<1\), put

\[
 \Delta_R(z)=2z-c(1+z).
\]

Reflection \(z\mapsto1-z,\ c\mapsto1-c,\ 1\leftrightarrow3\) gives

\[
\begin{split}
h_{1,2}(z)&={(1-z)\{5z-c(3z+2)\}\over5\Delta_R(z)},\\
h_{2,2}(z)&={(1-z)\{5z-c(2z+3)\}\over5(1-c)\Delta_R(z)},\\
h_{3,2}(z)&={3c^2z^2+4c^2z+3c^2-10cz^2-10cz+10z^2
 \over5(1-c)\Delta_R(z)}.
\end{split}                                                \tag{3.2}
\]

Both displays have the common value

\[
 (h_{1,2},h_{2,2},h_{3,2})(c)
 =\left({2(1-c)\over5},{2\over5},{2c\over5}\right).       \tag{3.3}
\]

## 4. \(T=2\) is strictly totally positive in the interior

All entries in (3.1)--(3.2) are positive.  Every ordered second-order
minor is positive because the ratios \(h_j/h_i\), \(i<j\), are strictly
increasing.  On the left interval, for example,

\[
 {d\over dz}{h_3\over h_2}
 ={5c^2(1-c)\over\{2cz-5c+3z\}^2}>0,                     \tag{4.1}
\]

and the other two derivatives have positive denominators and numerators

\[
\begin{split}
P_1&=c^2z^2-8c^2z+10c^2+6cz^2-12cz+3z^2,\\
P_2&=3c^2z^2-12c^2z+10c^2+6cz^2-8cz+z^2.
\end{split}
\]

Writing \(z=cv\), both quotients \(P_i/c^2\) decrease with \(c\in(0,1)\)
and at \(c=1\) equal \(10(1-v)^2\).  Hence they are positive in the open
left triangle.  Reflection proves the right triangle, and continuity at
\(c\) proves global ratio monotonicity.

For \(0<a<b<d<c\), direct cancellation gives

\[
 \det h(a,b,d)=
 {2c(1-c)(b-a)(d-a)(d-b)\over
 5\Delta_L(a)\Delta_L(b)\Delta_L(d)}>0.                   \tag{4.2}
\]

The reflected formula handles \(c<a<b<d<1\).  It remains to certify a
crossing triple.  Write the five positive gaps as

\[
 p=a,quad q=b-a,quad r=c-b,quad s=d-c,quad t=1-d,
 \quad G=p+q+r+s+t.                                       \tag{4.3}
\]

After allowing a common scale \(G\), the determinant for \(a<b<c<d\)
has numerator

\[
 2qG\,C(p,q,r,s,t),                                       \tag{4.4}
\]

and denominator

\[
\begin{split}
5&(s+t)(p+q+r)\\
&\cdot(pt+2ps+qt+2qs+rt+2rs+2st+2s^2)\\
&\cdot(2pr+pt+ps+2qr+qt+qs+2r^2+2rt+2rs)\\
&\cdot(2pq+2pr+pt+ps+2q^2+4qr+2qt+2qs
       +2r^2+2rt+2rs).
\end{split}                                               \tag{4.5}
\]

Here \(C\) is a homogeneous degree-six polynomial whose direct expansion
has 72 nonzero coefficients, all positive integers (minimum \(1\), maximum
\(55\)).  This is an exact positive-coefficient certificate, reproduced by
the checker rather than a floating-point sign scan.  The case
\(a<c<b<d\) follows from (4.4)--(4.5) by reflection, which reverses both
the row order and the columns \(1,3\), preserving the determinant sign.

Thus every ordered collocation minor is positive for distinct points in
\((0,1)\): the \(T=2\) conditional barycentric family is a normalized
strictly totally positive basis, and in particular a strict Chebyshev
system.

There are two kernels here and they must not be conflated.  Put

\[
 k_{n,T}(z)=h_{n,T}(z)\rho_T(z).
\]

The residual integral in Note 1672 uses \(k_{n,T}(z)\,dz\), not bare
\(h_{n,T}(z)\).  On the open support \(\rho_T(z)>0\), and hence

\[
 \det(k_{j,T}(z_i))_{i,j}
 =\left(\prod_i\rho_T(z_i)\right)
  \det(h_{j,T}(z_i))_{i,j}.                               \tag{4.6}
\]

Thus the collocation TP statements transfer exactly to the weighted kernel
actually occurring in the integral.  This positive row scaling does not
say that the original pointwise simplex kernel \(u_n\) is TP; Note 1671's
sign-changing determinant remains valid.

## 5. The general B-spline and knot-sensitivity identity

Let \(\rho_T(z;x)\) be the density of \(Z\), and let \(F_T\) be its CDF.
Differentiating the pushforward distribution in a knot gives, in the
distributional sense and pointwise away from knots,

\[
 \boxed{\quad k_{n,T}(z)=h_{n,T}(z)\rho_T(z)
 =-\partial_{x_n}F_T(z).\quad}                            \tag{5.1}
\]

Size biasing gives a second exact interpretation.  If
\(\rho_{T,n}^{+}\) is the Dirichlet-spline density with parameter \(T+1\)
at the \(n\)-th knot and parameter \(T\) at all other knots, then

\[
 \boxed{\quad 3k_{n,T}(z)=3h_{n,T}(z)\rho_T(z)
 =\rho_{T,n}^{+}(z).\quad}                               \tag{5.2}
\]

For integral \(T\), \(\rho_T\) is the univariate Dirichlet spline for the
knot multiset containing each \(x_i\) exactly \(T\) times, while
\(\rho_{T,n}^{+}\) repeats \(x_n\) once more.  Equations (5.1)--(5.2) are
the precise knot-sensitivity formula sought in Note 1672.

They do not by themselves prove total positivity for general \(S,T\).
The three functions in (5.2) use three different global knot multisets;
they are not consecutive local B-splines from one fixed knot vector.
What has been proved here is exact and limited: weak TP for \(S=3,T=1\),
strict TP for \(S=3,T=2\), and a general sensitivity/size-bias identity.
The sign-changing pointwise simplex determinant of Note 1671 remains
valid; conditional integration repairs its sign in these two cases.
No selected-place measure, anchored Gel'fond statement, or case of
Schanuel's conjecture follows yet.

`tools/check-three-knot-conditional-dirichlet-tp.py` derives the formulas,
checks the integral ratios, all local determinant identities, the
72-term crossing certificate, and the knot-sensitivity normalization.
