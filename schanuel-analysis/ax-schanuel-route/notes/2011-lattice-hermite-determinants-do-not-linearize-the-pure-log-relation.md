# Note 2011. Lattice Hermite determinants do not linearize the pure-log relation

## 1. The DLL experiment

Let \(K\) be a number field and

\[
 a=(a_1,\ldots,a_n),\qquad e^{a_i}=\beta_i\in K^*,
\]

where \(a\) is generic on the irreducible hypersurface

\[
 F(X)=0,\qquad F\in K[X_1,\ldots,X_n],\qquad d=\deg F\ge2. \tag{1.1}
\]

We test Hermite/interpolation packets on

\[
 a+2\pi i k\quad(k\in\mathbf Z^n),\qquad
 ma\quad(m\in\mathbf Z_{>0}).                             \tag{1.2}
\]

A useful determinant must simultaneously have algebraic coefficients for
a product formula, distinguish the selected zero \(F(a)=0\), and return a
kernel vector over \(\overline{\mathbf Q}\), not merely over
\(\overline{\mathbf Q}(a)\).  Neither packet does.

## 2. Exact zero propagation

Genericity gives

\[
 \ker\bigl(K[X]\longrightarrow K(a)\bigr)=(F).             \tag{2.1}
\]

Therefore every algebraic-coefficient determinant polynomial satisfies

\[
 \Delta(a)=0\Longrightarrow F\mid\Delta.                   \tag{2.2}
\]

If \(\deg\Delta<d\), then \(\Delta\) is identically zero and its rank loss
is not selected-point information.  If \(\Delta\ne0\), it has degree at
least \(d\) and merely repackages the nonlinear equation.  A nonzero
affine-linear \(\Delta\) cannot result unless \(d=1\), already DLL.

The model \(F=X_2-X_1^2,\ a=(t,t^2)\) makes the descent failure exact:

\[
 0=F(a)=\det\begin{pmatrix}a_2&a_1\\a_1&1\end{pmatrix},
 \qquad \ker=\overline{\mathbf Q}(t)(1,-t).                \tag{2.3}
\]

The determinant is zero, but its kernel line is not defined over
\(\overline{\mathbf Q}\).  Determinantal linearization over \(K(a)\) is
automatic; descent of that line to \(K\) is the missing theorem.

## 3. The \(2\pi i\)-translation grid

Put \(\tau=2\pi i\).  Along one integral direction, evaluation of
\(1,X,\ldots,X^{N-1}\) at \(a+\tau k_j\) gives

\[
 \det\bigl((a+\tau k_j)^q\bigr)_{0\le j,q<N}
 =\tau^{N(N-1)/2}\prod_{i<j}(k_j-k_i).                    \tag{3.1}
\]

It is nonzero for distinct \(k_j\), independent of \(F(a)\), and not an
algebraic number.  Tensor grids and confluent Hermite rows give the same
integer Vandermonde times a power of \(\tau\).

Meanwhile

\[
 e^{a+\tau k}=\beta.                                      \tag{3.2}
\]

Toric columns thus either repeat, causing an identity-level zero unrelated
to \(F\), or leave (3.1).  There is no selected rank defect.

Also \(g(k)=F(a+\tau ku)\) is a polynomial of degree at most \(d\), with
\(g(0)=0\), so

\[
 \sum_{k=0}^{d+1}(-1)^{d+1-k}\binom{d+1}{k}g(k)=0.         \tag{3.3}
\]

This is only \(\Delta^{d+1}g=0\).  It reconstructs the isolated value
\(g(0)\); it neither makes the other values algebraic nor propagates
another zero.

## 4. The multiplication grid

A mixed monomial at \((ma,\beta^m)\) is

\[
 X^\nu Y^u(ma,\beta^m)
 =a^\nu m^{|\nu|}(\beta^u)^m.                             \tag{4.1}
\]

Every square evaluation determinant factors columnwise:

\[
 \det\bigl(a^{\nu_j}m_i^{|\nu_j|}
               (\beta^{u_j})^{m_i}\bigr)_{i,j}
 =a^{\sum_j\nu_j}
  \det\bigl(m_i^{|\nu_j|}(\beta^{u_j})^{m_i}\bigr)_{i,j}. \tag{4.2}
\]

The second factor is an algebraic generalized exponential Vandermonde.  It
is generically nonzero for the standard distinct/confluent support, while
support collisions make it identically zero.  Its rank is decided before
\(F(a)=0\) enters.  Mixing columns until the determinant is divisible by
\(F\) only invokes (2.2), and the resulting null vector remains in \(K(a)\).

Likewise

\[
 h(m)=F(ma)\in K(a)[m],\qquad\deg h\le d,\qquad h(1)=0.    \tag{4.3}
\]

Generically \(m=1\) is its only positive integral root.  Interpolation
reconstructs this isolated root; it does not create an infinite zero set.

## 5. Height ledger

For the algebraic core of (4.2), take \(1\le m_i\le M\),
\(|\nu_j|\le Q\), and \(h(\beta^{u_j})\le U h(\beta)\), where
\(h(\beta)=\sum_\ell h(\beta_\ell)\).  For an \(N\)-square core matrix \(A\),

\[
 h(A_{ij})\le Q\log M+MUh(\beta),
\]

and the Leibniz expansion gives

\[
 h(\det A)\le
 N\bigl(Q\log M+MUh(\beta)\bigr)+\log(N!).                 \tag{5.1}
\]

This usable number-field bound applies only after factoring away the
transcendental \(a^\nu\), exactly where \(F(a)=0\) lives.  Translation
determinants instead have the form \((2\pi i)^S\alpha\), with
\(\alpha\in\overline{\mathbf Q}^*\), and have no Weil height.  Centering
at \(a\) uses the nonalgebraic change \(Z=X-a\), so Siegel's lemma does not
apply to the selected matrix.

\[
\begin{array}{c|c|c}
\text{packet}&\text{number-field height}&\text{sees }F(a)\\ \hline
2\pi i\text{ translation}&\text{no}&\text{no}\\
\text{periodic toric block}&\text{yes}&\text{no}\\
\text{multiplication core}&\text{yes, (5.1)}&\text{no}\\
\text{full multiplication determinant}&\text{generally no}&\text{yes}
\end{array}                                                \tag{5.2}
\]

## 6. The minimal new estimate

The missing input is a lower bound for algebraic linear forms in product
periods, not another Vandermonde identity:

> **Tensor-logarithm measure \(TLM_{d-1}\).**  For every nonzero
> \(P\in K[X_1,\ldots,X_n]\) with \(\deg P<d\), bound
> \[
> -\log|P(a)|\le
> \Phi_{K,\beta,a,d}\bigl(h(P),\log\operatorname {den}(P)\bigr). \tag{6.1}
> \]

This is a linear-form estimate on
\(\{a^\nu:|\nu|\le d-1\}\).  Baker supplies \(TLM_1\); already the span of
\(1,a_i,a_ia_j\) is outside the linear 1-period theorem.

For a Hermite route, (6.1) must beat the analytic selected-value upper
bound after paying (5.1).  Qualitatively, the same missing step is a
nonzero degree drop

\[
 \Delta(a)=0,\qquad 0<\deg\Delta<d.                        \tag{6.2}
\]

By (2.1), (6.2) contradicts minimality of \(F\); iterating to degree one is
DLL.  The ordinary lattice identities supply neither (6.1) nor (6.2).

## 7. Verdict

The translation packet has exact nonzero interpolation but no algebraic
height and no new zero.  The multiplication packet has an algebraic core
and the explicit height (5.1), but only after every \(a\)-factor carrying
the nonlinear relation has been removed.  An imposed determinant zero
only restates \(F(a)=0\), with a kernel over \(K(a)\).

The next honest arithmetic target is \(TLM_{d-1}\) with a slope strong
enough to beat (5.1), or an equivalent degree-drop theorem.  Integer-grid
Hermite interpolation alone does not linearize DLL.

Run

    python tools/check-note2011-lattice-hermite-dll.py

The checker verifies (3.1), (3.3), (4.2), the nonlinear kernel and
divisibility model, and the rational instance of (5.1).
