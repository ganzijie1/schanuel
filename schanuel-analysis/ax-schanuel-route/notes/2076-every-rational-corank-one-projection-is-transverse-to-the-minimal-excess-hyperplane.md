# Note 2076. Every rational corank-one projection is transverse to the minimal excess hyperplane

## 1. The residual conormal matrix

Let
\[
 p=(a,e^a),\qquad
 V=\operatorname {Zcl}_{\overline{\mathbf Q}}(p)
 \subset\mathbf G_a^n\times\mathbf G_m^n
\]
come from a hypothetical minimal-arity Schanuel counterexample.  Then
\(\dim V=n-1\), the point \(p\) is generic on \(V\), and the exponential
distribution is transverse to \(V\).

Put
\[
 \omega_i={dy_i\over y_i}-dx_i.
\]
In local parameters on \(V\), let
\[
 A=(\omega_i|_{T_V})\in\operatorname {Mat}_{n,n-1}
                                                        \tag{1.1}
\]
at the generic point.  It has rank \(n-1\).  Define its signed maximal
minors by
\[
 \lambda_i=(-1)^i\det A_{\widehat i},
 \qquad 1\le i\le n,                                  \tag{1.2}
\]
with one fixed zero- or one-based sign convention.  Then
\[
 \lambda^tA=0,                                        \tag{1.3}
\]
and \([\lambda]\in\mathbf P^{n-1}\) is the intrinsic logarithmic cofactor
map of Notes 1453 and 1489.  The covector
\[
 \eta=\sum_i\lambda_i\omega_i                         \tag{1.4}
\]
spans the excess conormal line
\[
 N^*_{V/G}\cap\operatorname {Ann}(\mathcal D).
\]

## 2. All rational corank-one quotients are finite etale and transverse

Let
\[
 M\in\operatorname {Mat}_{n-1,n}(\mathbf Z),
 \qquad\operatorname {rank}M=n-1.                     \tag{2.1}
\]
It defines the algebraic-group quotient
\[
 [M](x,y)=(Mx,y^M):
 G_n\longrightarrow G_{n-1}.                         \tag{2.2}
\]
Because \(a_1,\ldots,a_n\) are rationally independent, \(Ma\) has rational
linear rank \(n-1\).  Schanuel in arity \(n-1\), supplied by minimality,
gives
\[
 \operatorname {trdeg}_{\mathbf Q}
 \mathbf Q(Ma,e^{Ma})\ge n-1.                         \tag{2.3}
\]
This field is contained in \(\mathbf Q(a,e^a)\), whose transcendence degree
is \(n-1\).  Hence equality holds.  If \(V_M=\overline{[M]V}\), then
\[
 \dim V_M=\dim V=n-1,                                 \tag{2.4}
\]
so \([M]|_V\) is generically finite.  Characteristic zero and genericity of
\(p\) put \(p\) in its finite-etale locus.

The image point \(p_M\) is generic on \(V_M\).  If
\(V_M\cap\Gamma_{n-1}\) had a positive-dimensional germ at \(p_M\),
\(\overline{\mathbf Q}\)-Ax--Schanuel in the already known smaller arity
would give
\[
 \dim V_M\ge(n-1)+1,
\]
a contradiction.  Thus the intersection is isolated.  Generic
constant-rank Frobenius, as in Note 1368, makes it transverse.

Pullback of the residual logarithmic forms on \(G_{n-1}\) is \(M\omega\).
Since \([M]|_V\) is etale at \(p\), the transverse residual matrix is
\[
 MA\in\operatorname {Mat}_{n-1,n-1},
\]
and therefore
\[
 \boxed{\det(MA)\ne0\quad
 \text{for every rational corank-one }M.}             \tag{2.5}
\]

## 3. The exact Pluecker identity

Let \(k\) be the signed maximal-minor kernel vector of \(M\):
\[
 k_i=(-1)^i\det M_{\widehat i},\qquad Mk=0.            \tag{3.1}
\]
Cauchy--Binet gives
\[
\begin{aligned}
 \det(MA)
 &=\sum_i\det M_{\widehat i}\det A_{\widehat i}\\
 &=\boxed{\sum_i k_i\lambda_i}.                       \tag{3.2}
\end{aligned}
\]
Every nonzero rational line is the kernel of such an \(M\), after clearing
denominators.  Combining (2.5) and (3.2) proves
\[
 \boxed{\lambda\cdot k\ne0
 \quad\text{for every }0\ne k\in\mathbf Q^n.}         \tag{3.3}
\]
Equivalently,
\[
 \boxed{\lambda_1,\ldots,\lambda_n
 \text{ are linearly independent over }\mathbf Q.}   \tag{3.4}
\]
In particular every \(\lambda_i\) is nonzero, but (3.4) is substantially
stronger than the coordinate-deletion statement.

## 4. Relation with the full conormal matrix

Choose local equations \(f_0,\ldots,f_n\) for \(V\), and let
\[
 J_{\mathcal D}=(D_jf_i)_{(n+1)\times n}.
\]
Note 1368 proves \(\operatorname {rank}J_{\mathcal D}=n\).  If
\(\eta=\sum_i c_i\,df_i\), then
\[
 c^tJ_{\mathcal D}=0.                                 \tag{4.1}
\]
The vector \(c\) has \(n+1\) presentation-dependent coordinates, while
\(\lambda\) has \(n\) intrinsic coordinates in the invariant frame
\(\omega_1,\ldots,\omega_n\).  They represent the same line (1.4), but
must not be confused as projective maps.

Full column rank of \(J_{\mathcal D}\) shows that the first-order residue
map from exponential directions is injective.  Thus the multicusp
rank-drop target of Note 2074 cannot arise from the existing normal map
alone.  An immediate geometric contradiction would instead require a
second covector
\[
 \eta'\in
 N^*_{V/G}\cap\operatorname {Ann}(\mathcal D)
\]
independent of \(\eta\): it would make the kernel of conormal restriction
at least two-dimensional, force
\(\operatorname {rank}J_{\mathcal D}\le n-1\), and by Frobenius create a
positive-dimensional exponential germ.

## 5. Sharpened exceptional-intersection target

The first-order target is now exact:

> Construct, from an arithmetic or marked exceptional correspondence, a
> second logarithmic conormal at the selected generic point which is not a
> scalar multiple of the canonical excess covector.

Producing another residue column is insufficient because all rational
columns are transverse by (3.3).  Producing only another presentation of
the same excess line is also insufficient.  The correspondence must create
a genuinely independent left-kernel class, or else control compatible
higher jets of the unique class to all orders.

This reformulates PNRC for the full minimal locus and explains the exact
role of rational projection minimality: it maximizes, rather than lowers,
the first-order rational residue rank.

