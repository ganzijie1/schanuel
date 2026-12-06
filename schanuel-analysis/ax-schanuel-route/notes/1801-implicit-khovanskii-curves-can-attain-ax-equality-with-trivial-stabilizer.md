# Note 1801. Implicit Khovanskii curves can attain Ax equality with trivial stabilizer

## 1. General ledger

Let

\[
 P_1,\ldots,P_n\in
 \mathbf Q[X_1,\ldots,X_n,Y_1^{\pm1},\ldots,Y_n^{\pm1}]
\]

and suppose that \(c\in\mathbf C^n\) is a simple zero of
\(P_i(z,e^z)=0\). Thus the exponential Jacobian

\[
 J_{ij}(c)=
 \frac{\partial P_i}{\partial X_j}(c,e^c)
 e^{c_j}\frac{\partial P_i}{\partial Y_j}(c,e^c)
\]

is invertible. The implicit-function theorem gives a germ \(z(t)\) through
\(c\) satisfying

\[
 P_1(z(t),e^{z(t)})=t,\qquad
 P_i(z(t),e^{z(t)})=0\quad(2\le i\le n).
\]

In the field of meromorphic germs at \(t=0\), put

\[
 \rho=\dim_{\mathbf Q}\langle z_1,\ldots,z_n\pmod{\mathbf C}\rangle,
 \qquad
 \tau=\operatorname {trdeg}_{\mathbf C}
 \mathbf C(z_1,\ldots,z_n,e^{z_1},\ldots,e^{z_n}).
\]

The curve is nonconstant, so the one-derivation form of differential
Ax--Schanuel gives

\[
                         \tau\ge \rho+1.               \tag{1.1}
\]

The last \(n-1\) rows of the invertible exponential Jacobian are independent
at the base point. Hence \(P_2,\ldots,P_n\) give \(n-1\) independent
algebraic relations on the germ in the \(2n\) ambient coordinates, and

\[
                         \tau\le 2n-(n-1)=n+1.         \tag{1.2}
\]

Thus the exact general ledger is

\[
                         \boxed{\rho+1\le\tau\le n+1}. \tag{1.3}
\]

If one separately proves \(\rho=n\), both bounds are equalities. Simplicity
alone does not prove \(\rho=n\), and equality has no subgroup rigidity, as
the following example shows.

## 2. A parameter-free simple example

Take \(n=2\) and

\[
 P_1=Y_1-1,\qquad P_2=X_2-X_1^2+Y_2+Y_1.             \tag{2.1}
\]

Let \(c_1=0\), and let \(c_2\) be the unique real solution of

\[
                         c_2+e^{c_2}=-1.              \tag{2.2}
\]

Existence and uniqueness follow because \(x+e^x\) is strictly increasing
from \(-\infty\) to \(+\infty\). Put \(v=e^{c_2}>0\). Then
\(P_1(c,e^c)=P_2(c,e^c)=0\), while

\[
 J(c)=
 \begin{pmatrix}1&0\\1&1+v\end{pmatrix},
 \qquad \det J(c)=1+v>0.                              \tag{2.3}
\]

The implicit curve is

\[
 e^{z_1}=1+t,\qquad
 z_2-z_1^2+e^{z_2}+e^{z_1}=0.                        \tag{2.4}
\]

## 3. The branch is not affine in one common germ

Suppose \(z_2=A z_1+B\) for constants \(A,B\in\mathbf C\). Since
\(u=z_1=\log(1+t)\) is a local coordinate, substitution in (2.4) gives

\[
 Au+B-u^2+e^B e^{Au}+e^u=0.                          \tag{3.1}
\]

For \(A\notin\{0,1\}\), the Wronskian of
\(1,u,u^2,e^u,e^{Au}\) is

\[
                         2A^3(A-1)e^{(A+1)u}\ne0.     \tag{3.2}
\]

For \(A=0\) or \(A=1\), the nonzero quadratic term in (3.1) cannot cancel.
Hence no affine relation exists, even over \(\mathbf C\). In particular,
\(\rho=2\).

Differential Ax--Schanuel now gives \(\tau\ge3\), while the single relation
\(P_2=0\) gives \(\tau\le3\). Therefore

\[
                         \boxed{\tau=3=\rho+1=n+1}.   \tag{3.3}
\]

## 4. Exact closure and trivial stabilizer

The polynomial \(P_2\) is irreducible because it is monic linear in \(X_2\).
Since the germ has transcendence degree three, its Zariski closure in
\(\mathbf G_a^2\times\mathbf G_m^2\) is exactly

\[
 H:\quad X_2-X_1^2+Y_2+Y_1=0.                        \tag{4.1}
\]

Its stabilizer is trivial. Translate the additive coordinates by
\((a_1,a_2)\), multiply the toric coordinates by \((b_1,b_2)\), and suppose
the transformed irreducible equation is \(\lambda P_2\):

\[
 (X_2+a_2)-(X_1+a_1)^2+b_2Y_2+b_1Y_1
 =\lambda(X_2-X_1^2+Y_2+Y_1).                        \tag{4.2}
\]

Coefficient comparison gives

\[
 \lambda=1,\qquad a_1=a_2=0,\qquad b_1=b_2=1.         \tag{4.3}
\]

Thus \(H\) is not a coset of any positive-dimensional algebraic subgroup.
The absence of an affine relation between \(z_1,z_2\) also excludes a
constant integral toric character.

## 5. Consequence

For an implicit curve obtained from a simple Khovanskii zero, full additive
rank merely makes (1.3) an equality. The example attains equality at both
ends while its closure has trivial stabilizer. Therefore the proposed step

\[
 \text{simple zero + Ax equality}
 \Longrightarrow
 \text{positive-dimensional special subgroup germ}
\]

is false. A usable bridge must add a genuinely atypical-intersection,
fixed-envelope, or arithmetic-height hypothesis.

The companion checker
tools/check-khovanskii-implicit-curve-ax-equality.py verifies the finite
Jacobian, Wronskian, defining relation, irreducibility proxy, and stabilizer
computations. It does not claim to machine-prove differential
Ax--Schanuel.
