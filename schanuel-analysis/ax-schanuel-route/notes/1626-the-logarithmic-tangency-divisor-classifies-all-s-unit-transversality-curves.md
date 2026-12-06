# Note 1626. The logarithmic tangency divisor classifies all \(S\)-unit transversality curves

## 1. From the constant-norm exception to a differential on the curve

Note 1624 reduces the constant or monomial resultant strategy to the
exceptional condition

\[
 \overline{{\cal D}P}\in B^\times,\qquad
 {\cal D}=\partial_X+\alpha Y\partial_Y,               \tag{1.1}
\]

where \(B\) is the normal affine coordinate ring of the irreducible curve

\[
 C^\circ=\{P(X,Y)=0\}\subset\mathbf A^1\times\mathbf G_m. \tag{1.2}
\]

This note classifies (1.1) completely. Let \(\overline C\) be the smooth
projective normalization, and denote the pullbacks of \(X,Y\) by \(x,y\).
On \(\overline C\) consider the meromorphic differential

\[
                         \omega={dy\over y}-\alpha\,dx. \tag{1.3}
\]

At a smooth affine point, a tangent vector to \(P=0\) is

\[
                  \tau=P_Y\partial_X-P_X\partial_Y.
\]

Consequently

\[
                         \omega(\tau)=-{{\cal D}P\over Y}. \tag{1.4}
\]

If \({\cal D}P\) is a unit, the affine curve is automatically smooth:
an affine singular point would have \(P_X=P_Y=0\), hence
\({\cal D}P=0\). Formula (1.4) then says that \(\omega\) has no zero on
\(C^\circ\).

## 2. Every point at infinity is a pole, never a zero

Put

\[
                          S=\overline C\setminus C^\circ. \tag{2.1}
\]

Every \(p\in S\) is of one of the following types.

1. The function \(x\) has a pole of order \(k\ge1\). Then \(dx\) has a
   pole of order \(k+1\), whereas \(dy/y\) has at most a simple pole.
   Hence

   \[
                         \operatorname {ord}_p(\omega)=-(k+1). \tag{2.2}
   \]

2. The function \(x\) is regular, while \(y\) has a zero or pole. Then
   \(dy/y\) has a simple pole and \(dx\) is regular, so

   \[
                         \operatorname {ord}_p(\omega)=-1. \tag{2.3}
   \]

These cases exhaust \(S\), because \(C^\circ\) is precisely the inverse
image of \(\mathbf A^1\times\mathbf G_m\). Thus every boundary point is a
pole of \(\omega\). In particular, if (1.1) holds, \(\omega\) has no zero
anywhere on \(\overline C\).

The differential is not identically zero. Indeed, if \(x\) had a pole,
the orders in (2.2) would prevent \(dy/y=\alpha\,dx\). Hence \(x\) would
have no pole and would be constant on the projective curve; then \(dy/y=0\)
would make \(y\) constant as well, contradicting that \(C\) is a curve.

## 3. The degree formula leaves only two coordinate lines

Let

\[
 d_x=\deg(x:\overline C\to\mathbf P^1),\qquad
 r_x=\#\{p:x\text{ has a pole at }p\},                 \tag{3.1}
\]

and let \(r_y\) be the number of boundary points at which \(x\) is regular
and \(y\) has a zero or pole. Equations (2.2)--(2.3) give

\[
 \deg\operatorname {Pole}(\omega)=d_x+r_x+r_y.        \tag{3.2}
\]

For a nonzero meromorphic differential on a genus-\(g\) curve,

\[
 \deg\operatorname {Zero}(\omega)
 =2g-2+\deg\operatorname {Pole}(\omega).              \tag{3.3}
\]

Under the unit hypothesis the left side is zero. Therefore

\[
                         2g-2+d_x+r_x+r_y=0.           \tag{3.4}
\]

### Theorem 3.1

If \(\overline{{\cal D}P}\) is a unit on \(C^\circ\), then \(C^\circ\) is
one of the coordinate lines

\[
                         X=c\quad\text{or}\quad Y=c     \tag{3.5}
\]

with \(c\in\overline K\).

### Proof

If \(x\) is constant, irreducibility makes \(C^\circ\) the vertical line
\(X=c\).

Assume \(x\) is nonconstant. Then \(d_x\ge1\) and \(r_x\ge1\). Equation
(3.4) forces

\[
             g=0,\qquad d_x=1,\qquad r_x=1,\qquad r_y=0. \tag{3.6}
\]

Thus \(x\) identifies \(\overline C\) with \(\mathbf P^1\). Every zero or
pole of \(y\) must lie at the unique pole of \(x\). But a principal divisor
supported at one point has degree zero only when it is zero. Hence \(y\)
is constant, and \(C^\circ\) is the horizontal line \(Y=c\). \(\square\)

Conversely, the two coordinate lines satisfy the unit condition:
\({\cal D}(X-c)=1\) and \({\cal D}(Y-c)=\alpha Y\), whose restriction to
\(Y=c\ne0\) is nonzero constant.

## 4. The monomial-resultant exit is closed in the surviving problem

For a hypothetical \(RAI_2\) counterexample,

\[
                         P(\lambda,\theta)=0,\qquad
 \theta=\beta^\alpha,                                  \tag{4.1}
\]

the two curves in (3.5) are already impossible:

1. \(X=c\) would make \(\lambda\) algebraic, contrary to
   Lindemann--Weierstrass because \(e^\lambda=\beta\) is algebraic and
   \(\lambda\ne0\);
2. \(Y=c\) would make \(\theta\) algebraic, contrary to
   Gelfond--Schneider.

Therefore every surviving relation curve has an affine tangency to the
exponential vector field, equivalently an affine zero of
\(\overline{{\cal D}P}\). Combining Theorem 3.1 here with Theorem 3.1 of
Note 1624 gives

\[
 \boxed{\text{No positive-order exact-contact packet can have constant or
 monomial first-residue norm.}}                         \tag{4.2}
\]

This removes the exceptional monomial-resultant case left by Note 1623's
conjugate-power audit. The only remaining arithmetic exit from Note 1620
is a genuinely nonconstant resultant together with a quantitative
transcendence measure. Note 1622 shows that the currently available
one-variable measure costs one more power of the degree than the present
two-variable Hermite packet supplies.

The checker tools/check-logarithmic-tangency-divisor.py verifies the pole
degree identity, exhausts its nonnegative integer solutions, and checks the
two coordinate-line transversality functions.
