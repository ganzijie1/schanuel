# Note 1644. The relation tangent does not lower the Roy--Waldschmidt rank or create a second-order nonzero minor

## 1. The precise question

Note 1640 identifies the critical equality in the proof of the
Roy--Waldschmidt simultaneous approximation measure for

\[
 \lambda=\log b,\qquad \theta=e^{\alpha\lambda},
\]

with \(\alpha\) quadratic irrational.  Under a hypothetical irreducible
relation

\[
                         P(\lambda,\theta)=0,              \tag{1.1}
\]

sufficiently accurate algebraic approximants
\((\gamma_1,\gamma_2)\) are forced by Liouville's inequality to satisfy

\[
                         P(\gamma_1,\gamma_2)=0.           \tag{1.2}
\]

The two coordinate errors then have one tangent direction, and their
normal component is quadratic.  The remaining question is whether the
interpolation determinant underlying Roy--Waldschmidt Theorem 5.1
automatically turns this normal quadratic collision into an unbounded
saving over the critical \(D^2h\) scale.

It does not.  There are three exact reasons:

1. Theorem 5.1 already records the one-dimensional true logarithmic
   direction by its parameter \(r=1\).
2. The two-generator orbit still has \(S^2\) points; the relation at its
   generator does not put that orbit on one fixed relation curve.
3. Restriction to the relation curve makes a general determinant vary to
   first order in the tangent parameter.  Forcing second-order variation
   by an algebraic relation makes the corresponding minor identically
   zero on the curve, destroying the nonzero arithmetic minor.

Thus the tangent constraint in Note 1640 is a well-defined possible input
for a genuinely new relation-sensitive theorem, but it is not a saving
already latent in Theorem 5.1.

## 2. The proof already uses rank one

To avoid a collision of notation, write \(q\) for the quadratic number
called \(\beta\) in Roy--Waldschmidt, and write

\[
                         m q^2-b_1q-a_1=0.                \tag{2.1}
\]

In Section 9 of their paper, the true logarithmic vectors supplied to
Theorem 5.1 are

\[
 \eta'_1=(\lambda,\lambda,q\lambda)
          =\lambda(1,1,q),                               \tag{2.2}
\]

\[
 \eta'_2=(mq\lambda,mq\lambda,mq^2\lambda)
          =mq\,\eta'_1.                                  \tag{2.3}
\]

Together with \(w'_1=(1,1,q)\), they span a one-dimensional complex
space.  Roy--Waldschmidt therefore set

\[
                              r=1.                        \tag{2.4}
\]

The main condition of Theorem 5.1 contains the power

\[
                  \left(\frac V{\log E}\right)^r.         \tag{2.5}
\]

The one-dimensionality that one might hope to obtain from the tangent
line of \(P=0\) has therefore already been used on the analytic side.
The relation cannot reduce \(r\) from one to zero: the true logarithmic
vector is nonzero.  In particular, substituting (1.2) into the existing
theorem leaves every parameter inequality, including the critical
\(S_0S^2>6T_0T^2\), unchanged.

## 3. The square \(S^2\) is an orbit count, not an error-dimension count

The algebraic points used in Section 9 are generated in
\(\mathbf G_a\times\mathbf G_m^2\) by

\[
 g_1=(\gamma_1,b,\gamma_2),\qquad
 g_2=(mq\gamma_1,\gamma_2^m,b^{a_1}\gamma_2^{b_1}).       \tag{3.1}
\]

Their interpolation grid contains

\[
                         s_1g_1+s_2g_2,\qquad
                         0\leq s_1,s_2<S,                 \tag{3.2}
\]

and hence \(S^2\) labelled points before quotienting by an obstructing
algebraic subgroup.  This square counts two group generators.  It does
not count two independent coordinate errors
\(\gamma_1-\lambda\) and \(\gamma_2-\theta\).

The relation \(P(\gamma_1,\gamma_2)=0\) constrains the initial generator,
but it gives no fixed equation for all points (3.2).  Even the simpler
one-generator subsequence

\[
                         (n\gamma_1,\gamma_2^n)            \tag{3.3}
\]

lies on the pairwise distinct image curves \(C_n\) of Note 1635.  Their
projection-degree ratio is \(n\deg_XP/\deg_YP\), so they cannot be
compressed into one fixed curve.  The mixed two-generator grid has still
less reason to lie on one.

Consequently, (1.2) neither replaces \(S^2\) by \(S\) nor inserts an
additional factor \(S\) on the favorable side of the zero estimate.

## 4. Tangent locking does not make a general minor quadratic

Let \(p=(\lambda,\theta)\) be a nonsingular point of \(C:P=0\), and let
\(t\) be a local analytic parameter.  Write

\[
                         p(t)=(x(t),y(t)),\qquad p(0)=p.
\]

An algebraic approximant on the same branch has the form \(p(\tau)\).
For any analytic determinant or minor \(\Delta\) restricted to this
branch,

\[
 \Delta(p(\tau))-\Delta(p)
   =(\Delta\vert_C)'(0)\tau+O(\tau^2).                    \tag{4.1}
\]

The relation itself says only

\[
 P_X(p)(x(\tau)-x(0))
 +P_Y(p)(y(\tau)-y(0))=O(\tau^2).                         \tag{4.2}
\]

Equation (4.2) controls the conormal functional \(dP\).  It does not
control the tangent derivative of an arbitrary \(\Delta\).  A quadratic
gain requires the additional condition

\[
                         (\Delta\vert_C)'(0)=0,            \tag{4.3}
\]

which is not present in Theorem 5.1 and is not implied by (1.2).

A model calculation makes the distinction exact.  On

\[
                         C:X^2+Y-3=0
\]

near \(p=(1,2)\), take

\[
 p(\tau)=(1+\tau,\,2-2\tau-\tau^2).
\]

Then

\[
 2\{x(\tau)-1\}+\{y(\tau)-2\}=-\tau^2,                   \tag{4.4}
\]

but the perfectly ordinary minor \(\Delta=X\) satisfies

\[
                         \Delta(p(\tau))-\Delta(p)=\tau.  \tag{4.5}
\]

The normal collision is quadratic while generic restricted data remain
first order.

## 5. Genericity creates a zero-versus-first-order dichotomy

The point \((\lambda,\theta)\) is the generic point of \(C\) over the
fixed coefficient field \(K\): the kernel of

\[
 K[X,Y,Y^{-1}]\longrightarrow\mathbf C,\qquad
 (X,Y)\longmapsto(\lambda,\theta)
\]

is exactly \((P)\).  Hence any algebraic polynomial minor
\(\Delta(X,Y)\) over \(K\) satisfies

\[
 \Delta(\lambda,\theta)=0
 \quad\Longleftrightarrow\quad
                         P\mid\Delta.                     \tag{5.1}
\]

If \(P\mid\Delta\), then every locked approximant (1.2) gives

\[
                         \Delta(\gamma_1,\gamma_2)=0       \tag{5.2}
\]

exactly.  Such a minor has unlimited contact but cannot be the nonzero
algebraic minor to which Liouville's inequality is applied.

If \(P\nmid\Delta\), then its restriction to \(C\) is a nonzero rational
function.  Let \(\partial_C\) be any nonzero rational tangent derivation
of \(K(C)\).  Since evaluation at \((\lambda,\theta)\) embeds \(K(C)\)
into \(\mathbf C\),

\[
 (\partial_C\Delta)(\lambda,\theta)=0
 \quad\Longrightarrow\quad
                         \partial_C\Delta=0\text{ in }K(C). \tag{5.3}
\]

In characteristic zero this says that \(\Delta\vert_C\) is constant over
the algebraic constant field.  A nonconstant restricted minor therefore
has a genuinely nonzero first tangent derivative at the generic point.
A constant restricted minor is either zero, or a fixed nonzero algebraic
quantity with no approximation smallness.  Thus accidental second-order
contact at the generic point is not a third possibility.

This gives the exact dichotomy:

\[
 \boxed{\text{relation-forced high contact is identically zero;
 nonconstant minors retain first-order tangent variation.}}           \tag{5.4}
\]

Allowing coefficients depending on \(\lambda\) or \(\theta\) can impose
(4.3), but then the determinant is no longer an algebraic number of
controlled number-field height.  That removes the arithmetic lower bound
rather than improving it.

For determinants depending on the full orbit grid, the same argument is
applied after pulling the determinant back along the algebraic generator
map from \(C\).  Its restriction is a rational function on \(C\).  If it
vanishes at the generic point, it vanishes identically; otherwise the
relation alone supplies no positive order of vanishing.

## 6. Specialization shows why the critical scale persists

Roy--Waldschmidt Theorem 1.1 says that a transcendental number admits
algebraic approximants at the critical \(D^2h\) scale, in the precise
sense that every approximation measure \(\varphi\) satisfies, for
sufficiently large fixed \(h\),

\[
 \limsup_{D\to\infty}\frac{\varphi(D,h)}{D^2}
                         \geq 10^{-7}h.                   \tag{6.1}
\]

Their Proposition 1.3 transports approximation measures through a fixed
finite algebraic extension with only fixed rescalings of \(D\) and \(h\).
For the fixed relation (1.1), this transport is the implicit-function
lift described in Note 1635:

\[
 \gamma_2\approx\theta,\quad P(\gamma_1,\gamma_2)=0
 \quad\Longrightarrow\quad
 |\gamma_1-\lambda|\ll_P|\gamma_2-\theta|,                \tag{6.2}
\]

with joint degree and height changed only by constants depending on \(P\).

Therefore a fixed algebraic curve, its local parameter, and its tangent
constraint are fully compatible with the \(D^2h\) approximation scale.
They cannot by themselves yield an \(o(D^2h)\) lower-bound measure.
Any proof crossing the boundary must use the special exponential origin
of the point in a way not shared by a generic transcendental point on a
fixed curve.

## 7. Exact conclusion for the proposed upgrade

The tangent relation in Note 1640 does not save an unbounded factor inside
the existing Roy--Waldschmidt determinant:

* \(r=1\) already incorporates the one-dimensional true direction;
* \(S^2\) counts group generators and survives the curve constraint;
* a generic restricted minor has first-order tangent variation;
* a relation-forced higher-order algebraic minor is identically zero on
  every relevant approximant and cannot feed Liouville's inequality.

This rules out the direct replacement of one first-order error column by
an \(O(\varepsilon^2)\) column.  It does not prove that no new
relation-sensitive interpolation theorem can exist.  Such a theorem would
need additional exponential arithmetic structure producing a controlled
nonzero minor whose restriction has growing approximate, rather than
exact, contact.  Neither the fixed relation, its tangent cone, nor the
integer-power orbit supplies that structure.

Primary source: D. Roy and M. Waldschmidt,
[Simultaneous Approximation and Algebraic Independence](https://webusers.imj-prg.fr/~michel.waldschmidt/articles/pdf/xq22667638726378.pdf),
especially Theorem 5.1 and Section 9.

The checker tools/check-rw-relation-tangent-rank.py verifies the
rank-one vectors, the quadratic conormal versus linear tangent model, the
critical normalization, and representative distinct power-image curves.
