# Note 2132. Minimal degree makes the gradient rationally full, but two variables is critical

## 1. Choose a genuinely minimal relation

Let (L=(L_1,\ldots,L_n)) be rationally independent logarithms of
algebraic numbers.  Suppose a rational polynomial relation exists.  Choose

\[
 P\in\mathbf Q[X_1,\ldots,X_n]\setminus0,qquad P(L)=0,       \tag{1.1}
\]

first with least total degree (d), and then with least essential arity
under rational linear changes of coordinates.

The least-degree condition makes the selected point smooth.  Indeed, if
every nonzero partial derivative of (P) vanished at (L), one of them
would be a relation of degree at most (d-1).  Thus

\[
 \nabla P(L)\ne0.                                             \tag{1.2}
\]

## 2. Rational tangent directions are exactly translation stabilizers

For (v\in\mathbf Q^n), put

\[
 D_vP=\sum_i v_i\partial_iP.                                 \tag{2.1}
\]

If

\[
 v\cdot\nabla P(L)=0,                                       \tag{2.2}
\]

then (D_vP(L)=0).  Since (D_vP) has degree at most (d-1), minimality
gives the dichotomy

\[
 \boxed{D_vP=0\quad\text{as a polynomial}.}                  \tag{2.3}
\]

The vectors satisfying (2.3) form the rational translation stabilizer

\[
 T_P=\{v\in\mathbf Q^n:D_vP=0\}.                             \tag{2.4}
\]

After a rational linear change of variables, (P) is independent of the
coordinates spanning (T_P).  Hence least essential arity forces

\[
 T_P=0.                                                       \tag{2.5}
\]

Combining (2.2)--(2.5),

\[
 \boxed{
 v\cdot\nabla P(L)\ne0\quad
 \text{for every }v\in\mathbf Q^n\setminus0.}               \tag{2.6}
\]

Thus the gradient coordinates are linearly independent over (\mathbf Q).
Unlike the rational Veronese normal of Note 2131, this normal cannot force
a sufficiently small rational tangent defect to become exactly zero.

## 3. Dirichlet tangent defects

For positive-real logarithms, the theorem on one linear form in (n)
integer variables supplies infinitely many (v\in\mathbf Z^n\setminus0)
with

\[
 \|v\|_\infty\le H,qquad
 0<|v\cdot\nabla P(L)|\ll H^{-(n-1)}.                        \tag{3.1}
\]

The strict positivity is (2.6).  If a tangent-jet interpolation determinant
has coefficient-height cost (H) per use of (v), the raw exponent surplus
is

\[
 (n-1)-1=n-2.                                                \tag{3.2}
\]

This is positive for (n\ge3), but exactly zero for (n=2).  Consequently
ordinary first-tangent lifting cannot prove the first hard case
((\log2,\log3)): its Dirichlet saving and coefficient height are at the
critical boundary.

## 4. Why multilevel osculation is now the correct target

For (n=2), write locally (P_y(L)\ne0) and let the tangent slope be

\[
 \tau=-{P_x(L)\over P_y(L)}.                                 \tag{4.1}
\]

Rational approximants (p/q\) have the generic scale

\[
 |q\tau-p|\ll q^{-1},                                       \tag{4.2}
\]

which again only matches the height (q).  A strict gain must use more
than the first tangent:

1. simultaneous approximation of the tangent, curvature and higher jets;
2. a Ferrers/Hermite determinant whose forced small-entry order exceeds
   the combined jet-denominator degree;
3. adaptive nonvanishing after the osculating rows are imposed.

This is the exact arithmetic role of the previously proposed multilevel
theta lift: not an extra geometric factor, but a way to turn one critical
tangent approximation into several coherently small jet levels.  The next
finite problem is the order-two osculating determinant in two variables.

## 5. Connection back to Ax--Schanuel

The stabilizer alternative (T_P\ne0) is already arity descent and belongs
to the minimal-counterexample induction.  The full-gradient alternative
(T_P=0) is the only arithmetic case that remains.  Therefore a successful
two-variable osculating determinant would provide the missing base case;
higher arity can then combine tangent surplus (3.2) with the same induction.

Run: `python tools/check-note2132-gradient-stabilizer.py`

