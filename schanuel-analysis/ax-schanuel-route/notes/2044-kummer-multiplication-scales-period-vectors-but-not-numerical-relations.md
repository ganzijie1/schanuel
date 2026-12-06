# Note 2044. Kummer multiplication scales period vectors but not numerical relations

## 1. Question and verdict

Put

\[
 M_\alpha=[\mathbf Z\xrightarrow{,1\mapsto\alpha,}\mathbf G_m],
 \qquad b=\log\alpha,
 \qquad \tau=2\pi i,                                      \tag{1.1}
\]

where \(\alpha\in\overline{\mathbf Q}^{*}\) is not a root of unity and
the branch of \(b\) is fixed.  There are genuine multiplication morphisms
between \(M_\alpha\) and \(M_{\alpha^m}\), and the composite is the scalar
endomorphism \([m]\) of the 1-motive.  They realize the two numbers
\((m\tau,mb)\) as matrix coefficients, exactly as suggested in Note 2042.

They do **not** imply

\[
 F(\tau,b)=0\quad\Longrightarrow\quad F(m\tau,mb)=0.       \tag{1.2}
\]

The reason is precise.  The standard period matrix of
\(M_{\alpha^m}\) contains \((\tau,mb)\), not \((m\tau,mb)\); the latter
pair uses a nonprimitive loop.  More importantly, the tensor-degree-
\(d\) part of a relation is multiplied by \(m^d\).  A numerical linear
functional that kills one comparison vector need not kill its image under
the non-scalar diagonal operator
\(\bigoplus_d m^d\).  Period functoriality compares individual matrix
coefficients; it does not make the kernel of numerical evaluation stable
under this grading dilation.

The weakest relation-specific extra input is exactly a finite return packet
for the alleged relation.  A slightly more categorical formulation is
stability, through degree \(D\), of the selected numerical kernel under one
dilation \(F(X,Y)\mapsto F(mX,mY)\).  One integer \(m\ge2\) would suffice:
its first \(D+1\) iterates give a geometric-progression Vandermonde packet.
This stability is not supplied by 1-motive functoriality, a Kummer isogeny,
a Hecke correspondence, or a theta multiplication formula.  It is a
bounded numerical-weight-descent theorem, and must not be assumed as a
consequence of a period conjecture.

## 2. Exact comparison matrix

Choose the selected path from \(1\) to \(\alpha\) and a positive primitive
loop around zero.  In compatible Betti and de Rham bases, one may write the
comparison matrix as

\[
 \Pi_\alpha=
 \begin{pmatrix}
  1&0\\ b&\tau
 \end{pmatrix}.                                           \tag{2.1}
\]

Changing standard conventions transposes this matrix or changes harmless
signs; none of the assertions below depends on that choice.  Select the
branch

\[
 b_m=\log(\alpha^m):=mb.                                  \tag{2.2}
\]

Then

\[
 \Pi_{\alpha^m}=
 \begin{pmatrix}
  1&0\\ mb&\tau
 \end{pmatrix}.                                           \tag{2.3}
\]

There are two complementary morphisms of 1-motives:

\[
 p_m=(\operatorname{id}_{\mathbf Z},[m]_{\mathbf G_m}):
 M_\alpha\longrightarrow M_{\alpha^m},                    \tag{2.4}
\]

\[
 q_m=([m]_{\mathbf Z},\operatorname{id}_{\mathbf G_m}):
 M_{\alpha^m}\longrightarrow M_\alpha.                    \tag{2.5}
\]

The compatibility squares are simply
\([m]_{\mathbf G_m}(\alpha)=\alpha^m\) and
\(\alpha^m=u_\alpha(m)\).  With the bases in (2.1)--(2.3), their Betti
and de Rham matrices can both be taken to be

\[
 B(p_m)=D(p_m)=\operatorname{diag}(1,m),
 \qquad
 B(q_m)=D(q_m)=\operatorname{diag}(m,1).                 \tag{2.6}
\]

Indeed, the comparison squares read

\[
 D(p_m)\Pi_\alpha=\Pi_{\alpha^m}B(p_m)
 =\begin{pmatrix}1&0\\mb&m\tau\end{pmatrix},            \tag{2.7}
\]

\[
 D(q_m)\Pi_{\alpha^m}=\Pi_\alpha B(q_m)
 =\begin{pmatrix}m&0\\mb&\tau\end{pmatrix}.             \tag{2.8}
\]

Thus \(p_m\) sends the chosen path to the chosen path for \(\alpha^m\)
and a primitive loop to \(m\) times the primitive loop.  This realizes
\(mb\) and \(m\tau\), but only the first is an entry attached to a
standard primitive target basis.  The composite in either order is

\[
 q_m\circ p_m=[m]_{M_\alpha},\qquad
 p_m\circ q_m=[m]_{M_{\alpha^m}},
 \qquad B=D=mI_2.                                         \tag{2.9}
\]

Because both realizations are multiplied by the same scalar, (2.9) makes
the comparison square commute tautologically.  It is not a new point of
the fixed framed comparison torsor.

## 3. What functoriality really transports

Starting from a numerical relation \(F(\tau,b)=0\), the standard target
matrix gives the tautologically transported relation

\[
 F\!\left(\tau,{b_m\over m}\right)=0.                     \tag{3.1}
\]

Equivalently, the polynomial at the target is

\[
 F_m(X,Y)=F(X,Y/m),
 \qquad F_m(\tau,b_m)=0.                                  \tag{3.2}
\]

If both matrix coefficients are scaled, the equally tautological statement
is

\[
 G_m(X,Y)=F(X/m,Y/m),
 \qquad G_m(m\tau,mb)=0.                                  \tag{3.3}
\]

Neither (3.2) nor (3.3) uses a transcendence theorem.  They transport a
**changed polynomial**.  They say nothing about the required same-polynomial
return \(F(m\tau,mb)=0\).

Write

\[
 F=\sum_{d=0}^{D}H_d,\qquad
 H_d\text{ homogeneous of degree }d.                       \tag{3.4}
\]

Then

\[
 F(m\tau,mb)=\sum_{d=0}^{D}m^dH_d(\tau,b).               \tag{3.5}
\]

The original equality only says \(\sum_dH_d(\tau,b)=0\).  These two sums
agree up to one common nonzero factor precisely when the relation has only
one homogeneous degree (or when additional cancellations happen).  The
single-degree case is already excluded by Gel'fond--Schneider, as explained
in Note 2041.  Hence Kummer multiplication misses exactly the open
cross-degree part and no other part.

## 4. The tensor-category form of the obstruction

A degree-\(d\) monomial in \(\tau,b\) is a matrix coefficient in tensor
degree \(d\).  On the selected direct sum

\[
 T_{\le D}=\bigoplus_{d=0}^{D}\operatorname{Sym}^d M_\alpha, \tag{4.1}
\]

the scalar endomorphism \([m]_{M_\alpha}\) induces

\[
 E_m=\bigoplus_{d=0}^{D}m^d I_{\operatorname{Sym}^d M_\alpha}. \tag{4.2}
\]

The operator is not scalar on \(T_{\le D}\).  If a coefficient row \(c\)
annihilates the actual comparison vector \(v\), ordinary linear algebra
does not imply that it annihilates \(E_mv\):

\[
 cv=0\quad\centernot\Longrightarrow\quad cE_mv=0.          \tag{4.3}
\]

For example, \(c=(1,1)\), \(v=(1,-1)^t\), and
\(E_m=\operatorname{diag}(1,m)\) give \(cv=0\) but
\(cE_mv=1-m\ne0\).

This also pinpoints a frequent misuse of the word *functorial*.  The
comparison isomorphism commutes with every motivic morphism, so (2.7) and
(2.8) hold entry by entry.  But the equality \(cv=0\) is known only after
evaluation in \(\mathbf C\).  Unless this numerical kernel descends to an
appropriate stable formal/motivic kernel, there is no map to apply to the
zero.  Huber--Wustholz's linear theorem does not supply such stability
after the multiplication maps between tensor degrees, and Note 2033 shows
that tensor degree two has already left the proved 1-motive period category.

## 5. Why a self-isogeny or Hecke correspondence does not add a return

The pair \(p_m,q_m\) is an isogeny correspondence.  On standard Kummer
data it relates

\[
 (\alpha;\tau,b)\quad\hbox{to}\quad
 (\alpha^m;\tau,mb).                                     \tag{5.1}
\]

It preserves the primitive Tate loop and scales the extension coordinate.
To see \((m\tau,mb)\), one changes the loop framing to a nonprimitive one.
The composite self-isogeny scales both Betti and de Rham frames and hence
does not move the fixed comparison point.  Thus there are three different
operations which must not be conflated:

1. moving from \(M_\alpha\) to the standard object \(M_{\alpha^m}\);
2. replacing a primitive Betti cycle by its \(m\)-fold multiple; and
3. dilating the numerical period coordinates while keeping the polynomial
   \(F\) fixed.

The first two are functorial.  The third is the desired new theorem.
Hecke and theta multiplication formulae can encode the first two, but they
do not make an arbitrary subvariety \(F=0\) invariant under the
correspondence.  Likewise, the algebraic line

\[
 \lambda\longmapsto(\lambda\tau,\lambda b)                \tag{5.2}
\]

meets \(F=0\) once at \(\lambda=1\), but one ordinary intersection is not
an Ax--Schanuel defect and supplies no further intersection points.

There is therefore no existing same-object endomorphism or Hecke argument
which proves a second same-polynomial return.  Such a result would be new
numerical specialization information, rather than another comparison-
functor identity.

## 6. The exact weakest additional statements

Let

\[
 K_D(\alpha)=\{F\in\overline{\mathbf Q}[X,Y]_{\le D}:
 F(\tau,b)=0\},qquad
 \phi_mF=F(mX,mY).                                      \tag{6.1}
\]

For one alleged relation \(F=\sum_{d\in S}H_d\), the logically weakest
finite input is:

\[
 \boxed{
 \begin{array}{l}
 \text{there are }|S|\text{ distinct scalars }\lambda_j
 \text{ such that }F(\lambda_j\tau,\lambda_jb)=0,\\
 \text{and }(\lambda_j^d)_{j,\,d\in S}\text{ is invertible.}
 \end{array}}                                             \tag{6.2}
\]

The generalized Vandermonde inversion separates all \(H_d(\tau,b)\), and
Gel'fond--Schneider then gives \(F=0\).  Statement (6.2) is the sparse
relation-specific version of Note 2042 and asks for no stability outside
the one alleged relation.

A compact categorical sufficient statement is the **single-isogeny
numerical-kernel stability**

\[
 \mathrm{SIKS}_D(m):\qquad
 \phi_m(K_D(\alpha))\subseteq K_D(\alpha)                 \tag{6.3}
\]

for one integer \(m\ge2\).  Iteration gives

\[
 F(m^j\tau,m^jb)=0\qquad(0\le j\le D).                   \tag{6.4}
\]

The scalars \(1,m,\ldots,m^D\) are distinct, so their ordinary
Vandermonde determinant is nonzero.  Consequently

\[
 \mathrm{SIKS}_D(m)\Longrightarrow
 K_D(\alpha)=\{0\}.                                      \tag{6.5}
\]

For the TLS problem, (6.3) is therefore not an innocuous formal property:
combined with the known homogeneous independence, it is already the whole
bounded-degree conclusion.  Full stability of the numerical period ideal
under a motivic weight torus implies (6.3), while ordinary Kummer
functoriality proves only (2.7)--(2.9).  No period conjecture is used here
as a theorem.

## 7. Consequence for the Ax--Schanuel route

Kummer multiplication does sharpen the research target.  It constructs
all candidate return matrix coefficients inside one isogeny class, so the
remaining problem is not geometric existence of the scaled periods.  The
missing assertion is that one numerically defined cross-degree hypersurface
returns along that correspondence.

For a degree-\(D\) counterexample, either of the following would finish the
\(\mathrm{TLS}_1\) packet:

* prove the relation-specific finite return statement (6.2); or
* prove \(\mathrm{SIKS}_D(m)\) for one \(m\ge2\).

An exceptional-intersection theorem capable of doing this would have to
upgrade one isolated intersection at \(\lambda=1\) to correspondence
invariance of the **same** algebraic hypersurface.  Current Ax--Schanuel,
Hecke, theta, and 1-motive comparison theorems do not contain that upgrade.
This is the precise finite gap; the multiplication morphisms themselves
do not close it.
