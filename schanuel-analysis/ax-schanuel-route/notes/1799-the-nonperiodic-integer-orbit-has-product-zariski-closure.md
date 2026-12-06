# Note 1799. The nonperiodic integer orbit has product Zariski closure

## 1. Statement

Let (c\in\mathbf C^n\setminus\{0\}), and let (A_c\subseteq\mathbf G_a^n)
be the smallest closed subvariety over \(\overline{\mathbf Q}\) containing
the scalar line \(\{tc:t\in\mathbf C\}\).  Equivalently, (A_c) is the
affine cone over the \(\overline{\mathbf Q}\)-locus of the projective
direction \([c]\in\mathbf P^{n-1}\).  Hence

\[
 \dim A_c=1+\operatorname{trdeg}_{\overline{\mathbf Q}}
             \overline{\mathbf Q}([c]).                         \tag{1.1}
\]

Assume the nonperiodicity condition

\[
  (u-v)\cdot c\notin2\pi i\mathbf Q
  \quad\text{for all distinct }u,v\in\mathbf Z^n.               \tag{1.2}
\]

It follows in particular if (c_1,\ldots,c_n,2\pi i) are linearly
independent over \(\mathbf Q\).

> **Integer-orbit closure theorem.**  Under (1.2),
> \[
> \overline{\{(qc,e^{qc}):q\in\mathbf Z_{>0}\}}^{\,\mathrm{Zar}/
> \overline{\mathbf Q}}
>       =A_c\times\mathbf G_m^n.                                \tag{1.3}
> \]

Thus the integer orbit has the same product closure as the full radial
analytic curve in the nonperiodic case.  Its dimension is

\[
 n+1+\operatorname{trdeg}_{\overline{\mathbf Q}}
                         \overline{\mathbf Q}([c]).              \tag{1.4}
\]

This produces an integer version of the OTCRC/LRC target.  A fixed
\(\overline{\mathbf Q}\)-variety (W) of dimension at most (n+1)
containing every integer orbit point forces \([c]\) algebraic; in the
equality case (W) must contain the full cylinder
(A_c\times\mathbf G_m^n).  If the proposed envelope is not that cylinder,
it is impossible.

The only extra branch, absent for a genuinely analytic radial germ, is
failure of (1.2), namely a rational relation between (c) and the
exponential period (2\pi i).

## 2. Proof of the product closure

Take a Laurent polynomial over \(\overline{\mathbf Q}\), written uniquely
as

\[
 F(X,Y)=\sum_{u\in U}A_u(X)Y^u.                                \tag{2.1}
\]

Suppose it vanishes at every positive integer orbit point.  Then

\[
 0=F(qc,e^{qc})=\sum_{u\in U}A_u(qc)\lambda_u^q,
 \qquad \lambda_u=e^{u\cdot c}.                                \tag{2.2}
\]

By (1.2), no quotient \(\lambda_u/\lambda_v\) for (u\ne v) is a root
of unity.  Note 1795, or directly the Skolem--Mahler--Lech theorem applied
to (2.2), therefore implies

\[
                         A_u(qc)=0
 \quad\text{for every }q>0\text{ and every }u.                  \tag{2.3}
\]

For fixed (u), the left side is a polynomial in (q), so (2.3) is
equivalent to (A_u(tc)=0) for every (t\in\mathbf C).  Since (A_u)
has algebraic coefficients, it then vanishes on the
\(\overline{\mathbf Q}\)-closure (A_c).  Hence

\[
 F\in I(A_c)\,
 \overline{\mathbf Q}[X,Y^{\pm1}].                             \tag{2.4}
\]

Conversely every polynomial in the extended ideal on the right vanishes
on all orbit points.  Therefore the vanishing ideal of the integer orbit
is exactly

\[
 I(A_c)\,\overline{\mathbf Q}[X,Y^{\pm1}],                     \tag{2.5}
\]

which is the ideal of (A_c\times\mathbf G_m^n).  This proves (1.3).

### 2.1 Generic-point amplification

There is an additional fact specific to the minimal-counterexample setup.
Let

\[
 V=\operatorname{Loc}_{\overline{\mathbf Q}}(P)
 \quad\text{for }P=(c,e^c).
\]

Then (P) is the \(\overline{\mathbf Q}\)-generic point of (V).  For an
integer (q\ge1) and a polynomial (H/\overline{\mathbf Q}),

\[
 H([q]P)=0
 \Longrightarrow ([q]^*H)(P)=0
 \Longrightarrow [q]^*H\in I(V)
 \Longrightarrow H|_{[q]V}=0.                                \tag{2.6}
\]

Consequently every fixed \(\overline{\mathbf Q}\)-variety containing
([q]P) also contains the whole image ([q]V).  For a set of integers
(S),

\[
 W\supseteq\{[q]P:q\in S\}
 \quad\Longrightarrow\quad
 W\supseteq\bigcup_{q\in S}[q]V.                              \tag{2.7}
\]

Thus the integer-envelope target is stronger than a collection of
accidental pointwise equations: any successful fixed envelope
automatically compresses the moving varieties themselves.  Note 1797's
generic-fibre degree theorem and counterexample apply precisely at this
interface.

## 3. Dimension and equality classification

Choose an index (j) with (c_j\ne0).  On the chart (X_j\ne0), the
scalar line has coordinates

\[
 X_j=t c_j,
 \qquad X_i/X_j=c_i/c_j\quad(i\ne j).                          \tag{3.1}
\]

The projective \(\overline{\mathbf Q}\)-locus of \([c]\) has dimension

\[
 \rho=\operatorname{trdeg}_{\overline{\mathbf Q}}
       \overline{\mathbf Q}(c_i/c_j:i\ne j),                   \tag{3.2}
\]

and taking its affine cone adds one dimension.  This proves (1.1), hence
(1.4).

If a closed (W/\overline{\mathbf Q}) contains all integer orbit points,
(1.3) gives

\[
                 A_c\times\mathbf G_m^n\subseteq W.            \tag{3.3}
\]

Therefore \(\dim W\ge n+1+\rho\).  Under the proposed bound
\(\dim W\le n+1\), one must have \(\rho=0\), and equality of dimensions
forces the irreducible component of (W) containing the orbit closure to
be exactly the cylinder (A_c\times\mathbf G_m^n).  This is the claimed
classification.

## 4. Exact revised bridge

For the minimal isolated Schanuel counterexample, there are now two
parallel sufficient targets.

* **Analytic/rational target:** OTCRC or LRC gives the full radial germ and
  works without any nonperiodicity assumption.
* **Integer target:** construct one fixed (W/\overline{\mathbf Q}) that
  contains all, or an infinite arithmetic progression of, the integer
  orbit points, has dimension at most (n+1), and is not the cylinder in
  the equality case.  The theorem closes this target whenever (1.2)
  holds.

An arithmetic progression (q=a+dk) gives the same conclusion after
replacing the bases by \(\lambda_u^d\); condition (1.2) again prevents
collisions.  Thus interpolation need only stabilize on one infinite
progression, not on every integer.

The remaining periodic branch is exact:

\[
 \exists m\in\mathbf Z^n\setminus\{0\},\ r\in\mathbf Q:
                         m\cdot c=2\pi i r.                     \tag{4.1}
\]

After a rational change of basis it is the case in which the tuple
contains the exponential period.  Minimality reduces the conjectural
content to the relative transcendence of \(\pi\) over the field generated
by the remaining exponential tuple; Lindemann--Weierstrass alone does not
prove that relative statement.

## 5. What is still missing

Finite stacking cannot produce (W), by Note 1794.  Direct transport of
generic equations has growing Newton complexity, by Notes 1792 and 1797.
Genericity upgrades every pointwise equation to an equation of the whole
moving image by (2.6).  The new
theorem says precisely what a successful multi-level theta/interpolation
argument must now do: stabilize a low-dimensional envelope along an
infinite integer progression, or separately exploit the period relation
(4.1).

No such stabilization theorem is currently proved, so (1.3) is a closure
theorem and a sharper proof interface, not a proof of Schanuel's
conjecture.
