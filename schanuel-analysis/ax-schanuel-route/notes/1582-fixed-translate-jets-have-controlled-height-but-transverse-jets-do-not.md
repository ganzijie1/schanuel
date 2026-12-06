# Note 1582. Fixed-translate jets have controlled height but transverse jets do not

Note 1580 constructs a smooth analytic hypersurface germ
\(\Sigma_p\subset G_n\) which is Zariski dense and contains every local
translate \(\Gamma_n v^{-1}\), \(v\in V\).  This note applies Laurent
interpolation to one fixed translate, gives the exact jet matrix and parameter
inequalities, and identifies where an arithmetic zero estimate stops.

## 1. A finite Laurent polynomial space

For integers \(D,M\ge0\), put

\[
 {\cal P}_{D,M}
 =\operatorname {span}_{\mathbf Q}
 \{X^uY^m:0\le u_j\le D,\ -M\le m_j\le M\}.                    \tag{1.1}
\]

Here \(X^u=\prod_jX_j^{u_j}\) and \(Y^m=\prod_jY_j^{m_j}\).  Its dimension is

\[
 N=N_0^n,\qquad N_0=(D+1)(2M+1).                               \tag{1.2}
\]

The box in \(u\) is chosen so that the jet matrix factors exactly.  Replacing
it by total additive degree changes only the dimension constants, not the
height obstruction below.

## 2. Exact jet matrix on a fixed translate

Write \(v=(a,b)\in G_n(\mathbf C)\).  Parameterize
\(\Gamma_nv^{-1}\) near the point corresponding to \(t=a\) by

\[
 X=t-a,\qquad Y=b^{-1}e^t.
\]

Put \(c_j(v)=e^{a_j}/b_j\).  For a multi-index \(\alpha\),

\[
 \left.
 \partial_t^\alpha\bigl(X^uY^m\bigr)\right|_{t=a}
 =c(v)^m
 \prod_{j=1}^n
 \begin{cases}
 \displaystyle{\alpha_j!\over(\alpha_j-u_j)!}
 m_j^{\alpha_j-u_j},&\alpha_j\ge u_j,\\[6pt]
 0,&\alpha_j<u_j.
 \end{cases}                                                   \tag{2.1}
\]

For the distinguished point \(v=p=(z,e^z)\), one has \(c(p)=1\).  Hence the
entire fixed-leaf jet matrix has integer entries independent of the unknown
point \(p\).

In one variable, take rows \(\alpha=0,\ldots,N_0-1\), columns
\((u,m)\), and write \(r=D+1\), \(q=2M+1\).  Its determinant has absolute
value

\[
 \left(\prod_{u=0}^{r-1}u!\right)^q
 \prod_{-M\le m<m'\le M}(m'-m)^{r^2}\ne0.                     \tag{2.2}
\]

This is the confluent Vandermonde/Wronskian of
\(x^ue^{mx}\).  In \(n\) variables, the coordinatewise jet box

\[
                       0\le\alpha_j<N_0                         \tag{2.3}
\]

is the \(n\)-fold Kronecker product of (2.2), so it is invertible.  Therefore
a nonzero \(P\in{\cal P}_{D,M}\) cannot satisfy

\[
 \partial^\alpha P(x,e^x)|_{x=0}=0
 \quad\text{for every }|\alpha|<T                              \tag{2.4}
\]

once

\[
                         T\ge n(N_0-1)+1.                       \tag{2.5}
\]

Indeed, the total-order jet set then contains the box (2.3).

## 3. Interpolation range and coefficient height

The number of total-order conditions in (2.4) is

\[
                         R_T={T+n-1\choose n}.                  \tag{3.1}
\]

Thus linear algebra produces a nonzero rational, hence integral, polynomial
whenever

\[
                         {T+n-1\choose n}<N_0^n.                \tag{3.2}
\]

The entries of the matrix in this range obey

\[
 \log |J_{\alpha,(u,m)}|
 \le (T-1)\log\max(T,M,2).                                     \tag{3.3}
\]

A standard integer Siegel lemma consequently gives a nonzero kernel vector
with the coarse explicit bound

\[
 \log\|P\|_\infty
 \le {R_T\over N-R_T}
 \left({1\over2}\log N+
 (T-1)\log\max(T,M,2)\right).                                  \tag{3.4}
\]

The important point is qualitative as well as quantitative: no height of
\(p\) occurs in (3.4).

For \(n=1\), (3.2) is \(T<N_0\), while (2.2) says that \(T=N_0\)
already forces \(P=0\).  Hence the interpolation range and the exact
multiplicity threshold meet with no surplus:

\[
 \boxed{\operatorname {ord}_0P(x,e^x)\le N_0-1
 \quad(P\ne0).}                                                \tag{3.5}
\]

This is the minimal counterexample to a strategy claiming that high
multiplicity on one fixed translate must first force an algebraic subgroup:
every multiplicity below \(N_0\) is attained by ordinary interpolation, and
at \(N_0\) no nonzero auxiliary polynomial remains.

For general \(n\), (3.2) asymptotically allows
\[
 T<(n!)^{1/n}N_0+O_n(1),
\]
whereas the elementary uniqueness bound (2.5) is
\(T\ge nN_0+O_n(1)\).  A sharper multiplicity estimate may improve the
constant gap, but it cannot cure the transverse height problem below.

## 4. Why fixed-leaf vanishing does not control \(\Sigma_p\)

The fixed translate at \(v=p\) is

\[
                         \Gamma_np^{-1}=\Gamma_n.               \tag{4.1}
\]

It is only an \(n\)-dimensional subgerm of the
\((2n-1)\)-dimensional hypersurface \(\Sigma_p\).  Vanishing in the \(t\)
directions therefore says nothing about the remaining \(n-1\) directions
coming from \(V\).

Choose local parameters \(s=(s_1,\ldots,s_{n-1})\) on \(V\) at \(p\), and
write a local parametrization \(v(s)\).  Full contact with \(\Sigma_p\) asks
for

\[
 \left.
 \partial_t^\alpha\partial_s^\beta
 P\bigl((t,e^t)v(s)^{-1}\bigr)\right|_{(t,s)=(z,0)}=0,
 \qquad |\alpha|+|\beta|<T.                                   \tag{4.2}
\]

There are

\[
                       Q_T={T+2n-2\choose 2n-1}                 \tag{4.3}
\]

such hypersurface-jet conditions.  A complex interpolation kernel can exist
only in the dimensional range

\[
                       {T+2n-2\choose 2n-1}<N_0^n.             \tag{4.4}
\]

Thus even before heights, full-hypersurface contact has the scale
\[
                       T\lesssim N_0^{\,n/(2n-1)},              \tag{4.5}
\]
far below the fixed-leaf scale \(T\asymp N_0\).

More decisively, the coefficients of (4.2) are not the integer matrix (2.1).
The first transverse derivatives contain the tangent space \(T_pV\) and its
excess conormal cofactor \(c(p)\).  Higher derivatives contain the higher
jets of \(V\) at \(p\).  If \(V\) is presented over a number field by
equations \(f_0,\ldots,f_n\), solving for a local parametrization introduces

\[
 \Delta(p)^{-1},\Delta(p)^{-2},\ldots,\Delta(p)^{-|\beta|},     \tag{4.6}
\]

where \(\Delta\) is a nonzero Jacobian minor, together with values of higher
derivatives of the \(f_i\) at \(p\).  These lie in
\(\overline{\mathbf Q}(p)\) as function values, but \(p\) is a transcendental
generic point.  They are not elements of a fixed number field with controlled
Weil height.

Consequently:

* solving (4.2) over \(\mathbf C\) gives coefficients with no arithmetic
  height;
* solving symbolically over \(\overline{\mathbf Q}(V)\) gives function-field
  coefficients whose specialization at \(p\) has no number-field height;
* clearing \(\Delta(p)\) controls algebraic denominators symbolically but
  does not turn their values into algebraic numbers.

## 5. The missing Philippon inequality

An arithmetic zero-estimate contradiction would require all three clauses:

1. **construction:** \(Q_T<N\), as in (4.4);
2. **multiplicity/subgroup alternative:** \(T\) exceeds the relevant
   degree threshold unless the zero set contains a positive-dimensional
   algebraic subgroup or translate;
3. **arithmetic comparison:** for a nonzero algebraic jet determinant
   \(\Delta_T(p)\),
   \[
   -\log|\Delta_T(p)|
   \le C\bigl(h(\Delta_T)+\deg(\Delta_T)h(p)+[K:\mathbf Q]\bigr). \tag{5.1}
   \]

Clause 1 is explicit above.  Clause 2 has no room in the one-dimensional
fixed-leaf model and would need a genuinely multivariate zero estimate.
Clause 3 is unavailable in the proposed application: \(p\notin
G_n(\overline{\mathbf Q})\), so \(h(p)\) in (5.1) is not a finite Weil
height, and the transverse jet coefficients (4.6) do not lie in a controlled
number field.

This identifies the exact failure.  The Laurent interpolation determinant
does control all jets along each fixed exponential translate.  It does not
arithmetically control the variation of those jets with \(v\in V\), which is
precisely the all-order transverse jet of the Zariski-dense hypersurface
\(\Sigma_p\).

## 6. Verification

The checker tools/check-translate-laurent-jet-matrix.py verifies (2.1) and
(2.2) for small \(D,M\), verifies the Kronecker invertibility in two
variables, and computes exact total-jet ranks and interpolation nullities.
