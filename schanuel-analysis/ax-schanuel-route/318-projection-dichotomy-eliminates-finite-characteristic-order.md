# The torus projection eliminates finite characteristic order

## 1. Setup

Let

\[
E=L_a\times\mathbb G_m^m,\qquad
L_a=\{ta:t\in\mathbb A^1\},
\]

where \(a=(a_1,\ldots,a_m)\in\overline{\mathbb Q}^m\) has
\(\mathbb Q\)-linearly independent coordinates.  Let

\[
W/\overline{\mathbb Q}\subset E,\qquad \dim W=m-1,
\]

be the irreducible Zariski closure of a hypothetical minimal
counterexample

\[
p=(\alpha a,y),\qquad
y=(e^{a_1\alpha},\ldots,e^{a_m\alpha}).
\]

Write

\[
\pi:E\longrightarrow\mathbb G_m^m,\qquad
Y=\overline{\pi(W)}.
\]

The point \(y\) is an \(\overline{\mathbb Q}\)-generic point of \(Y\).
Since every fibre of \(\pi|_W\) has dimension at most one,

\[
m-2\leq\dim Y\leq m-1.                                    \tag{1.1}
\]

Near \(p\), use the invariant analytic coordinates

\[
\Psi(t,y')=(Q_1,\ldots,Q_m),\qquad
Q_i=y_i'e^{-a_it},
\]

and let \(M\) be the formal image germ of \(W\) at
\(\Psi(p)=1\).  It is the hypersurface germ denoted by
\(h(Q)=0\) in notes 243 and 246.  Its characteristic order is

\[
k=\min\{j\geq1:A^jh(1)\ne0\},\qquad
A=\sum_i a_iQ_i\partial_{Q_i},                             \tag{1.2}
\]

with \(k=\infty\) when all these derivatives vanish.

## 2. Projection dichotomy

**THEOREM.**  Exactly one of the following occurs.

1. \(\dim Y=m-1\).  Then \(a\notin T_1M\), so
   \(dh_1(a)\ne0\) and \(k=1\).
2. \(\dim Y=m-2\).  Then
   \[
   W=L_a\times Y,
   \]
   the formal curve \(s\mapsto\exp(sa)\) lies in \(M\), and
   \(k=\infty\).

In particular, the finite characteristic orders

\[
2\leq k<\infty                                             \tag{2.1}
\]

cannot occur for a minimal counterexample envelope.

### Proof: the generically finite case

Assume \(\dim Y=m-1\).  The dominant map

\[
\pi|_W:W\longrightarrow Y
\]

is generically finite.  In characteristic zero it is generically
separable, so at the generic smooth point \(p\) its tangent map is an
isomorphism.  In logarithmic torus coordinates, write its inverse as

\[
v\longmapsto(\ell(v),v),\qquad
v\in T_yY,                                                 \tag{2.2}
\]

where \(\ell:T_yY\to\mathbb C\) is the differential of the additive
coordinate \(t\).

The differential of \(\Psi\) sends this vector to

\[
v-a\ell(v).                                                \tag{2.3}
\]

Consequently

\[
T_1M=\{v-a\ell(v):v\in T_yY\}.                             \tag{2.4}
\]

Suppose \(a\in T_1M\).  Then some \(v\in T_yY\) satisfies

\[
v-a\ell(v)=a,
\]

and hence

\[
v=(1+\ell(v))a.                                            \tag{2.5}
\]

The coefficient \(1+\ell(v)\) cannot vanish: otherwise \(v=0\), whence
\(\ell(v)=0\), contradicting \(1+\ell(v)=0\).  Thus (2.5) implies that
the logarithmic radial vector \(D_a(y)\) belongs to \(T_yY\).

This contradicts the generic radial noncharacteristicity theorem of
note 317, because \(Y\subsetneq\mathbb G_m^m\) and \(a_1,\ldots,a_m\)
are rationally independent.  Therefore \(a\notin T_1M\), which is exactly

\[
dh_1(a)\ne0.
\]

The first derivative \(Ah(1)\) is nonzero, so \(k=1\).

### Proof: the one-dimensional-fibre case

Assume \(\dim Y=m-2\).  The generic fibre of \(\pi|_W\) is then an
irreducible one-dimensional closed subvariety of

\[
L_a\otimes_{\overline{\mathbb Q}}\overline{\mathbb Q}(Y)
\simeq\mathbb A^1_{\overline{\mathbb Q}(Y)}.
\]

The only such subvariety is the whole affine line.  Hence the generic
fibre is \(L_a\), and taking its closure gives

\[
W=L_a\times Y.                                             \tag{2.6}
\]

Keep the torus coordinate equal to \(y\) and vary the additive coordinate
from \(\alpha\) to \(\alpha-s\).  These points remain in \(W\), while

\[
\Psi(\alpha-s,y)=\exp(sa).                                 \tag{2.7}
\]

Thus the complete formal radial curve lies in \(M\).  Equivalently,

\[
A^jh(1)=0\qquad(j\geq0),
\]

so \(k=\infty\).
\(\square\)

## 3. What this changes in the old proof tree

Notes 243 and 246 allowed three formal possibilities:

\[
k=1,\qquad 2\leq k<\infty,\qquad k=\infty.
\]

The theorem removes the middle possibility.  The actual algebraic
dichotomy is

\[
\begin{array}{ccl}
\dim\overline{\pi(W)}=m-1
&\Longrightarrow& \text{ordinary noncharacteristic branch},\\[2mm]
\dim\overline{\pi(W)}=m-2
&\Longrightarrow& \text{additive cylinder }L_a\times Y.
\end{array}                                                \tag{3.1}
\]

No weighted Hasse repair for a finite characteristic order is needed.
The geometric-symbol part of the minimal-envelope proof therefore has
only two branches.

This also clarifies the rank-three reduction.  There

\[
\dim W=2,\qquad
\dim Y=1,
\]

so it is exactly the second line of (3.1):

\[
W=L_a\times C,
\]

where \(C\subset\mathbb G_m^3\) is the counterexample curve of notes
296--317.  Note 317 proves that \(D_a\) is transverse to \(C\), but the
free additive factor still makes \(a\) tangent to the invariant image
germ \(M\).  There is no contradiction between the two statements.

## 4. Remaining obstruction

Historically, notes 244--253 proposed excluding the two branches through a
bounded global opposite-pivot realization.  Note 271 later found that the
terminal Hasse comparison used there omits a row-dependent factorial and
complementary confluent content.  Thus those exclusions remain conditional;
the missing term is of the same leading size as their analytic gain.

Thus the new theorem removes an entire artificial branch but does not
repair that arithmetic normalization.  In the rank-three curve
formulation, the authoritative endpoint is the residual normal determinant
of notes 315--317: after the universal factorial/confluent Vandermonde
factor is removed, one still needs a genuine arithmetic saving at finite
or conjugate places.  Note 319 explains why the explicit diagonal adjoint
of \(D_a\) does not by itself provide this saving.

