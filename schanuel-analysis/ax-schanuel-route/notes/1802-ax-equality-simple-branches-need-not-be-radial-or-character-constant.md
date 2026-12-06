# Note 1802. Ax-equality simple branches need not be radial or character-constant

## 1. The explicit system

Set \(n=2\), with additive coordinates \(X_1,X_2\) and toric coordinates
\(Y_1,Y_2\). Consider the parameter-free polynomial system

\[
 P_1=X_1-2,
 \qquad
 P_2=Y_2-X_1Y_1.                                      \tag{1.1}
\]

Both equations lie in
\(\overline{\mathbf Q}[X_1,X_2,Y_1^{\pm1},Y_2^{\pm1}]\); in fact no
negative toric exponents are needed. Let

\[
 c=(2,2+\log2),
 \qquad
 e^c=(e^2,2e^2),                                      \tag{1.2}
\]

where \(\log2\) is the real logarithm. Then

\[
                         P(c,e^c)=0.                  \tag{1.3}
\]

Deform only the target value, keeping the system itself fixed:

\[
 P_1(z,e^z)=t,
 \qquad
 P_2(z,e^z)=0.                                        \tag{1.4}
\]

The unique local branch through \(c\) is

\[
 z_1(t)=2+t,
 \qquad
 z_2(t)=z_1(t)+\Log z_1(t),                            \tag{1.5}
\]

where \(\Log\) is the analytic branch near \(2\) with
\(\Log2=\log2\). Indeed,

\[
 e^{z_2}=z_1e^{z_1}.                                  \tag{1.6}
\]

This gives the requested low-dimensional counterexample: the branch is
simple, its exponential function field has transcendence degree exactly
the Ax lower bound \(n+1=3\), yet the branch lies in no affine line and no
nonzero constant integer character occurs.

## 2. The exponential Jacobian is invertible

For an exponential-polynomial system, write

\[
 D_j={\partial\over\partial X_j}
       +Y_j{\partial\over\partial Y_j}.                \tag{2.1}
\]

The exponential Jacobian of (1.1) is

\[
 J_P=
 \begin{pmatrix}
  1&0\\
  -(1+X_1)Y_1&Y_2
 \end{pmatrix},
 \qquad
 \det J_P=Y_2.                                        \tag{2.2}
\]

At (1.2),

\[
                         \det J_P(c,e^c)=2e^2\ne0.    \tag{2.3}
\]

Thus the analytic implicit-function theorem applies to the fixed map
\(z\mapsto P(z,e^z)\), and (1.5) is genuinely its simple target
deformation, not a curve inserted by hand into coefficients.

## 3. The numerical base direction is rationally independent

Suppose \(a,b\in\mathbf Q\) and

\[
                    2a+b(2+\log2)=0.                  \tag{3.1}
\]

If \(b\ne0\), then \(\log2=-2(a+b)/b\) is algebraic. This contradicts
Lindemann--Weierstrass, since a nonzero algebraic logarithm exponentiating
to the algebraic number \(2\) cannot exist. Hence \(b=0\), and then
\(a=0\). Therefore

\[
                         \operatorname{ldim}_{\mathbf Q}(c)=2. \tag{3.2}
\]

This check concerns the numerical base point. The function-field rank used
by Ax is checked separately below.

## 4. Exact transcendence degree

Work in the differential field of meromorphic germs at \(t=0\), whose
constant field is \(\mathbf C\). Let

\[
 K=\mathbf C(t,z_1,z_2,e^{z_1},e^{z_2}).              \tag{4.1}
\]

Equations (1.5)--(1.6) give the exact generator identity

\[
 K=\mathbf C\bigl(t,\Log(2+t),e^t\bigr).              \tag{4.2}
\]

Indeed \(z_1=2+t\), \(z_2-z_1=\Log(2+t)\),
\(e^{z_1}=e^2e^t\), and \(e^{z_2}=z_1e^{z_1}\). Thus

\[
                         \operatorname{trdeg}_{\mathbf C}K\le3. \tag{4.3}
\]

For the reverse inequality, first check independence modulo constants. If
\(a,b\in\mathbf Q\) and \(az_1+bz_2\in\mathbf C\), differentiation gives

\[
 (a+b)+{b\over2+t}=0.                                 \tag{4.4}
\]

Multiplying by \(2+t\) and comparing the coefficient of \(t\) and the
constant term yields \(a+b=0\) and \(b=0\), hence \(a=b=0\). Therefore
\(z_1,z_2\) have \(\mathbf Q\)-rank two modulo constants. The derivative
vector is nonzero, so the one-derivation form of Ax's differential
Schanuel theorem gives

\[
 \operatorname{trdeg}_{\mathbf C}
 \mathbf C(z_1,z_2,e^{z_1},e^{z_2})\ge2+1=3.          \tag{4.5}
\]

Combining (4.3) and (4.5),

\[
                         \boxed{\operatorname{trdeg}_{\mathbf C}K=3}. \tag{4.6}
\]

Thus equality in the Ax lower bound does occur on this branch.

## 5. The branch is neither radial nor character-constant

The curve is not contained in any affine line over \(\mathbf C\). If

\[
                         A z_1+B z_2=C                 \tag{5.1}
\]

held identically, differentiating twice would give

\[
                         -{B\over(2+t)^2}=0.           \tag{5.2}
\]

Hence \(B=0\), and the first derivative then gives \(A=0\). In
particular the branch is not a radial line through the origin. Explicitly,

\[
 {z_2\over z_1}=1+{\Log z_1\over z_1}                \tag{5.3}
\]

is nonconstant.

For an integer character \(m=(m_1,m_2)\), restriction to the branch gives

\[
 Y^m=e^{m_1z_1+m_2z_2}
     =z_1^{m_2}e^{(m_1+m_2)z_1}.                      \tag{5.4}
\]

Its logarithmic derivative is

\[
                         (m_1+m_2)+{m_2\over z_1}.     \tag{5.5}
\]

This vanishes identically only when \(m_2=0\) and
\(m_1+m_2=0\), hence only for \(m=0\). So there is no nonzero constant
integer character.

Notice the exact geometric mechanism: (1.1) does impose the moving
character equation

\[
                         {Y_2\over Y_1}=X_1,           \tag{5.6}
\]

but its right side varies with the additive coordinate. Ax equality does
not turn this function-field character coset into a constant torus
character or a radial direction.

## 6. What this example disproves, and what it does not

The example disproves the proposed implication

\[
 \left.
 \begin{array}{c}
 \text{parameter-free simple exponential system}\\
 \text{one-parameter branch with Ax equality }n+1
 \end{array}
 \right\}
 \Longrightarrow
 \begin{array}{c}
 \text{radial branch, or}\\
 \text{nonzero constant integer character.}
 \end{array}                                           \tag{6.1}
\]

Accordingly, an equality-case argument in the main Schanuel route needs
more than dimension and simplicity. It must control the dependence of
character constants on additive coordinates, exactly as Notes 1796--1797
warn.

This is not a numerical counterexample to Schanuel's conjecture. The note
claims only a function-field deformation counterexample to an attempted
geometric rigidity inference. Nor does it show that every simple numerical
Khovanskii zero admits such a branch with the extra properties required by
OTCRC.

## 7. Reproducibility

Run

    python tools/check-ax-equality-nonradial-simple-branch.py

The checker verifies the polynomial equations, exponential Jacobian,
branch identities, generator reductions, nonlinearity, and the exact
coefficient test excluding constant integer characters. The numerical use
of Lindemann--Weierstrass and the transcendence-degree lower bound from Ax
are theorem inputs, not claims of symbolic computation.
