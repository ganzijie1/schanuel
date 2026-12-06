# Note 1764. Every adjacent Darboux step has one rank-one boundary

## 1. The exact identity

Put

\[
 J=\begin{pmatrix}0&1\\-1&0\end{pmatrix}.
\]

Let two independent effective pivot columns be the columns of
`P=(p_0,p_1)`, put `delta=det P`, and let their nodes be `a,a+1`.
The monic degree-one matrix factor which kills them is

\[
 Q(t)=P\begin{pmatrix}t-a&0\\0&t-a-1\end{pmatrix}P^{-1}.
 \tag{1.1}
\]

Thus `Q(a)p_0=0`, `Q(a+1)p_1=0`, and
`det Q(t)=(t-a)(t-a-1)`.  If `z=t-a`, then

\[
 \boxed{
 Q(t)^T JQ(t+1)
 =z^2J+\delta(P^{-T}e_2)(e_1^TP^{-1}).}
 \tag{1.2}
\]

In particular the failure of exact symplectic covariance under a unit
shift has rank one.  It is not a new full matrix state.

For arithmetic work use the fraction-free factor

\[
 \widehat Q(t)=
 P\begin{pmatrix}t-a&0\\0&t-a-1\end{pmatrix}\operatorname {adj}P
 =\delta Q(t).
 \tag{1.3}
\]

Then (1.2) becomes the denominator-free formula

\[
 \boxed{
 \widehat Q(t)^TJ\widehat Q(t+1)
 =\delta^2z^2J+
 \delta(\operatorname {adj}P^Te_2)
 (e_1^T\operatorname {adj}P).}
 \tag{1.4}
\]

## 2. Proof

The two pivot columns form a basis, and (1.1) is the unique monic linear
matrix polynomial which has the stated eigenvectors and roots.  In
dimension two,

\[
 P^TJP=\delta J.                                         \tag{2.1}
\]

Writing `D_z=diag(z,z-1)`, direct multiplication gives

\[
 D_zJD_{z+1}
 =\begin{pmatrix}0&z^2\\-(z^2-1)&0\end{pmatrix}
 =z^2J+e_2e_1^T.                                       \tag{2.2}
\]

Conjugating (2.2) by `P^{-T}` and `P^{-1}`, and using (2.1), proves
(1.2).  Multiplication by `delta^2` proves (1.4).

## 3. Closed update of the adjacent-column state

For a polynomial matrix `S(t)` and a fixed orbit ratio `b`, set

\[
 \mathcal M_S(t)=
 S(t)^TJS(t+1)\begin{pmatrix}1&0\\0&b\end{pmatrix}.
 \tag{3.1}
\]

For `v_y=(1,y)^T`, the determinant of the two adjacent transformed
columns is exactly

\[
 \det\bigl(S(t)v_y,S(t+1)v_{by}\bigr)
 =v_y^T\mathcal M_S(t)v_y.                              \tag{3.2}
\]

If `S^+=\widehat Q S`, formula (1.4) gives

\[
 \boxed{
 \begin{aligned}
 \mathcal M_{S^+}(t)
 &=\delta^2(t-a)^2\mathcal M_S(t)\\
 &\quad+\delta\,
 [S(t)^T\operatorname {adj}P^Te_2]
 [e_1^T\operatorname {adj}P S(t+1)\operatorname {diag}(1,b)].
 \end{aligned}}
 \tag{3.3}
\]

Hence every legal adjacent Christoffel/Darboux step adds precisely one
separable boundary tensor to the three coefficient functions in (3.2).
This explains, uniformly and without inspecting small packets, why the
second interface in Notes 1748, 1752, and 1754 repairs the scalar-interface
exceptions: the new information entering under a shift is rank one.

The pivot matrix `P` is invertible at the true real exponential
specialization by Note 1761.  Formula (1.4), however, is a polynomial
identity and therefore remains valid symbolically before specialization.

## 4. What this closes and what remains

Equations (1.4) and (3.3) give the missing **bounded-state transition
law** behind Note 1760.  They show that row-to-row iteration does not create
four unrelated new matrix entries at every pivot: after removal of the
forced square factor there is only one rank-one boundary source.

This is not yet the economic-window coefficient-rank theorem.  One must
still prove that, after a complete horizontal interval is processed, the
successive rank-one boundary tensors occupy compatible coefficient windows
and that one global Cauchy--Binet allocation survives.  The advantage is
that this remaining claim is now a scalar/separable boundary problem, not
an uncontrolled matrix recurrence.

For height, (1.4) is the required form: no inverse of `P` occurs.  A global
quadratic or additive estimate still requires primitive-content removal
between steps; the identity alone does not bound the accumulated content.

## 5. Checker

`tools/check-rank-one-darboux-boundary.py` verifies (1.1)--(1.4) and the
state update (3.3) over a fully symbolic `2 by 2` pivot matrix and a generic
symbolic pair `S(t),S(t+1)`.
