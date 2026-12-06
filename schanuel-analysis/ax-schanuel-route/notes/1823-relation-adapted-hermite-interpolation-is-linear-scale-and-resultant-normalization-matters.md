# Note 1823. Relation-adapted Hermite interpolation is linear-scale, and resultant normalization matters

## 1. Setup and verdict

Fix a nonzero irreducible polynomial

\[
 P(X,Y)\in\mathbf Z[X,Y],\qquad P(e,g)=0,\qquad g=\log2,
\]

and put

\[
 F(z)=(e^z,G(z)),\qquad G(z)=\log(1+z),\qquad
 p(z)=P(e^z,G(z)).
\]

The function \(p\) is not identically zero.  Indeed, after the change
\(z=e^Y-1\), an identity would make
\(\exp(e^Y-1)\) algebraic over \(\mathbf C(Y)\), contrary to its
double-exponential growth on the positive real axis.  Hence

\[
 \mu=\operatorname {ord}_{z=0}p(z)<\infty.
\]

We audit auxiliaries

\[
 A(X,Y)=B(Y)+P(X,Y)H(X,Y).
 \tag{1.1}
\]

There are two exact positive facts:

1. the case \(P(1,0)=0\) causes no logical gap: it is handled by the
   finite integer \(\mu>0\), and \(Y^\mu\mid B\) is the precise local
   divisibility condition;
2. after this division, a pure \(X\)-polynomial \(H\) solves the
   nonhomogeneous Hermite system with exact rank, and consecutive-integer
   Vandermonde content saves a full factor of the matrix size in the
   elementary height estimate.

The certified one-variable lift has no positive asymptotic slope.  A full
mixed \(d^2\)-column space exposes a sharper, genuinely open alternative:
ordinary Siegel lemma may return a vector in the huge \(B=0\) kernel.
What is needed is a quotient-lattice or avoidance estimate producing
\(B\ne0\).  If such an estimate had height \(o(T)\) for
\(d\ll T\ll d^2\) and bounded \(B\)-width, the route would close.
No such estimate is proved here.  Increasing the \(B\)-space dimension
may help avoidance, but it simultaneously increases the resultant width
charged quadratically by Note 1817.

## 2. The exact \(\mu\)-division

Since \(G(z)=z+O(z^2)\) is a local parameter at zero,

\[
 \operatorname {ord}_0 B(G(z))=\operatorname {ord}_{Y=0}B(Y).
\]

Write

\[
 p(z)=z^\mu u(z),\qquad u(0)\ne0.
\]

Then

\[
 {B(G(z))\over p(z)}
\]

is analytic at zero if and only if

\[
 Y^\mu\mid B(Y).
 \tag{2.1}
\]

This includes \(\mu=0\), so no assumption that \(P(1,0)\ne0\) is needed.
Put

\[
 B(Y)=Y^\mu C(Y),\qquad
 q_B(z)={B(G(z))\over p(z)}\in\mathbf Q[[z]].
\]

Along the curve,

\[
 A(F(z))=p(z)\bigl(H(F(z))+q_B(z)\bigr).
\]

Consequently, for \(N\ge\mu\),

\[
 \operatorname {ord}_0 A\circ F\ge N
 \quad\Longleftrightarrow\quad
 \operatorname {ord}_0\bigl(H\circ F+q_B\bigr)\ge T,
 \qquad T=N-\mu.
 \tag{2.2}
\]

This is the promised nonhomogeneous Hermite system.

## 3. Exact rank and kernel count

It is enough to give the construction every advantage and take

\[
 H(X,Y)=H(X)=\sum_{i=0}^{I-1}h_iX^i.
\]

The first \(T\) derivative rows at zero are

\[
 \sum_{i=0}^{I-1}i^t h_i=-q_B^{(t)}(0),
\qquad 0\le t<T.
\tag{3.1}
\]

The homogeneous matrix is

\[
 V_{t,i}=i^t.
\]

For \(I\ge T\), its first \(T\) columns form the consecutive-node
Vandermonde matrix, with

\[
 \det(V_{t,i})_{0\le t,i<T}
 =\prod_{k=1}^{T-1}k!\ne0.
\tag{3.2}
\]

Therefore:

* for every fixed admissible \(B\), (3.1) is solvable;
* its affine solution space over \(\mathbf Q\) has dimension exactly
  \(I-T\);
* if \(C\) is also allowed to vary in a \(K\)-dimensional polynomial
  space, the combined homogeneous system has rank exactly \(T\) and kernel
  dimension

\[
 I+K-T
\tag{3.3}
\]

whenever \(I\ge T\).

If \(I<T\), the \(H\)-block has rank exactly \(I\), but the exact rank
added by the \(B\)-block depends on \(P\) and the selected degrees.
No universal full-rank assertion for that regime is made here.  This is
where finite symbolic experiments must not be extrapolated.

For the actual mixed rectangle

\[
 H(X,Y)=\sum_{0\le i<I,\ 0\le j<J}h_{ij}X^iY^j,
\qquad M_H=IJ,
\]

the jet columns are \(e^{iz}G(z)^j\).  The \(j=0\) subblock proves rank
at least \(\min(I,T)\), and dimension gives rank at most
\(\min(M_H,T)\).
Exact computations in the checker give full rank in its small samples,
but this note does not prove that the first \(T\) jets have full row rank
for every \(I,J,T\le M\).  In particular, it does not promote those
samples into a \(d^2\)-multiplicity theorem.

There is also an explicit solution.  Define

\[
 \Phi_B(X)=q_B(\log X),
\]

which is analytic near \(X=1\).  Then

\[
 H_T(X)=-
 \sum_{k=0}^{T-1}{\Phi_B^{(k)}(1)\over k!}(X-1)^k
\tag{3.4}
\]

satisfies (2.2) with \(N=\mu+T\).

## 4. Integer height and determinant content

All derivatives at zero of \(e^z\) and \(G(z)\) are integers:

\[
 (e^z)^{(t)}(0)=1,\qquad
 G^{(t)}(0)=(-1)^{t-1}(t-1)!.
\]

The only denominators in \(q_B\) come from division by the fixed leading
coefficient of \(z^{-\mu}p(z)\), Taylor normalization, and the rational
coefficients of \(B\).  Standard power-series division and composition
give, uniformly through order \(T\),

\[
 \log D_T+
 h\!\left(D_TH_T\right)
 =
 O_P\!\left(
 h(B)+(T+D_B)\log(T+D_B+2)
 \right),
\tag{4.1}
\]

where \(D_B=\deg B\) and \(D_T\) is a common denominator.  For fixed \(B\),
this is \(O_P(T\log T)\).

For a combined homogeneous system, let \(K=w+1\) be the number of
coefficients of

\[
 B(Y)=Y^\mu\sum_{v=0}^{w}b_vY^v.
\]

After clearing the first \(T\) Taylor rows, suppose \(M_H+K>T\).
Ordinary Bombieri--Vaaler gives some nonzero kernel vector with schematic
height

\[
 {T\over M_H+K-T}
 O_P\!\left((T+w)\log(T+w+2)\right).
\tag{4.2}
\]

This estimate cannot be used directly.  If the \(H\)-block has full row
rank, then

\[
 \dim\ker J=M_H+K-T,\qquad
 \dim(\ker J\cap\{B=0\})=M_H-T.
\tag{4.3}
\]

The shortest vector may lie in this huge \(H\)-only subspace.  The correct
object is the projection lattice

\[
 \Lambda_B=\{b\in\mathbf Z^K:
             J_Bb\in J_H\mathbf Z^{M_H}\}\subset\mathbf Z^K.
\tag{4.4}
\]

A useful auxiliary requires both a short nonzero vector in
\(\Lambda_B\) and a short integral lift through \(J_H\).

The consecutive nodes contain a genuine determinant-content saving.
Changing the power rows \(i^t\) to falling-factorial rows makes the matrix
triangular with diagonal

\[
 0!,1!,\ldots,(T-1)!.
\]

Thus its determinant is the product in (3.2), but its largest Smith
denominator is only \((T-1)!\).  A raw cofactor estimate would book

\[
 \log\prod_{k<T}k!
 ={1\over2}T^2\log T+O(T^2),
\]

whereas primitive consecutive-node interpolation needs only

\[
 \log((T-1)!)=T\log T+O(T).
 \tag{4.5}
\]

This is a real content saving.  It is not an \(o(T)\) height theorem.
After row denominators are cleared, let \(\Delta_T\) be their common
factor times \((T-1)!\).  The explicit \(X\)-only block proves

\[
 \Delta_T\mathbf Z^K\subseteq\Lambda_B,\qquad
 \log\Delta_T=O_P((T+w)\log(T+w+2)).
\tag{4.6}
\]

This proves an avoidance lift with \(B\ne0\), but not a sublinear one.
If \(D_H\) is a nonzero full-row minor of a mixed \(H\)-block, then

\[
 [\mathbf Z^K:\Lambda_B]
\le|\operatorname {coker}J_H|
\le|D_H|.
\tag{4.7}
\]

Minkowski can bound the \(B\)-part by

\[
 {1\over K}\log|D_H|+O(\log K),
\tag{4.8}
\]

but Cramer's rule still prices a lift by \(O(\log|D_H|)\).
Controlling that lift modulo the \(M_H-T\)-dimensional \(H\)-only kernel
requires a quotient/avoidance Siegel theorem not supplied by ordinary
Bombieri--Vaaler.

This exposes the width conflict.  Bounded \(w=K-1\) gives essentially no
determinant averaging.  Large \(K\) may divide the projection-index cost,
but Note 1817 then charges approximately \(w^2\) times the remaining
height.  Additional cancellation for a particular \(P\) may occur, but
the finite checker below does not prove it uniformly.

## 5. A correction about the resultant

At the alleged relation point,

\[
 A(e,g)=B(g).
\tag{5.1}
\]

In the quotient algebra over \(\mathbf Q(Y)\), multiplication by the
class of \(A\) equals multiplication by \(B(Y)\).  Its normalized norm is
therefore exactly

\[
 \operatorname {Norm}_{\mathbf Q(Y)[X]/(P)}(A)=B(Y)^r,
\qquad r=\deg_XP.
\tag{5.2}
\]

For a monic \(P\) in \(X\), this is also the ordinary resultant, up to the
orientation convention:

\[
 \operatorname {Res}_X(P,A)=\pm B(Y)^r.
\]

For a general integral \(P\), however, the unnormalized Sylvester
resultant is not invariant under adding \(PH\) when the \(X\)-degree
changes.  If \(a_r(Y)=\operatorname {lc}_X(P)\) and
\(D=\deg_XA\), the root formula gives

\[
 \operatorname {Res}_X(P,A)
=\pm a_r(Y)^D B(Y)^r.
\tag{5.3}
\]

Thus the often written identity
\(\operatorname {Res}_X(P,B+PH)=B^r\) requires either \(P\) monic or a
normalized quotient norm.  Clearing the normalized norm in the nonmonic
case restores the fixed leading-coefficient factor in (5.3).  Its support
width grows linearly with \(D\) unless \(a_r\) is a monomial.

For the most favourable ledger one may bypass (5.3) and apply the
Note 1817 measure directly to the integer polynomial \(B\), since (5.1)
is exact.  Nothing is gained by charging the extra leading factor.

## 6. Analytic gain is only linear

The natural analytic domain of \(G\) is

\[
 {\cal D}=\mathbf C\setminus(-\infty,-1].
\]

The map \(w=\sqrt{1+z}\) sends \({\cal D}\) to the right half-plane.
The Green-function gain between the zero at \(0\) and the evaluation point
\(1\) is finite:

\[
 \gamma_0
=G_{\cal D}(1,0)
=\log{\sqrt2+1\over\sqrt2-1}
=2\log(1+\sqrt2).
\tag{6.1}
\]

For every bounded subdomain \(\Omega\Subset{\cal D}\) containing
\([0,1]\), the standard Green-function estimate gives

\[
 \log|A(F(1))|
\le
\log\|A\circ F\|_{\partial\Omega}
-N\,G_\Omega(1,0).
\tag{6.2}
\]

As the domains exhaust \({\cal D}\),
\(G_\Omega(1,0)\le\gamma_0\).  On a fixed \(\Omega\),

\[
 \log\|A\circ F\|_{\partial\Omega}
\le
h(A)+O_{\Omega,P}(\deg_XA+\deg_YA).
\tag{6.3}
\]

Consequently the useful analytic term is at most \(O(N)\), with no
\(N\log N\) multiplier.  The obstruction is geometric: the branch point
at \(-1\) fixes the maximal Green gain per zero.  Enlarging circles cannot
be used, and exhausting the slit plane does not make (6.1) diverge.

For fixed \(B\), the certified \(X\)-only construction has

\[
 N=\mu+T,\qquad \deg_XH\ge T-1,
\]

and (4.1) has height \(O_P(T\log T)\).  In the same certified block, a
variable \(K\)-coefficient \(B\)-space satisfies

\[
 N-\mu=T\le I+K,
\tag{6.4}
\]

while degree and avoidance height grow on the same linear or quasi-linear
scale.  Thus this proved subconstruction does not force \(B(g)\) to zero.

This is also visible without any height estimate: because \(A(F(1))=B(g)\)
is fixed once \(B\) is fixed, (6.2) itself forces the boundary norm of any
increasing-order interpolant to grow by at least the compensating linear
Green amount.

## 7. Polynomial-measure ledger

Write

\[
 B(Y)=Y^\mu C(Y),\qquad C(0)\ne0,\qquad
 W=\deg C.
\]

Then the normalized support width of \(B^r\) is \(rW\).  Note 1817 gives

\[
 -\log|B(g)^r|
\le
r\mu\log(1/g)
+C_P\,{W^2\bigl(h(B)+W\log(W+2)\bigr)
\over1+\log(W+2)}.
\tag{7.1}
\]

The cases \(W=0,1\) use the elementary monomial or linear-form version.

For the certified \(X\)-only lift, let \(D\) denote the common
degree/unknown scale.  Then \(N=O(D)\), and Section 6 gives at most
\(O(D)\) analytic decay before height and growth are paid.

* If \(W\to\infty\), the available polynomial measure adds a
  width-square charge and is strictly worse than the linear analytic
  scale in every ordinary full-width regime.
* If \(W=O(1)\), both the analytic and arithmetic-height ledgers are
  linear or quasi-linear; only constants and logarithmic boundary terms
  remain.  There is no strict asymptotic slope.
* If \(W=0\), then \(B=cY^\mu\) and
  \(B(g)=cg^\mu\) is elementary and nonzero.  Increasing \(T\) does not
  change this value; the interpolant's boundary norm necessarily absorbs
  the added zeros.

Therefore relation adaptation does achieve zero resultant width in the
monomial case, but the certified lift simultaneously removes the varying
small quantity and pays quasi-linear avoidance height.  There is no
positive slope in the presently proved subconstruction.

There is, however, an exact conditional mixed window.  Take
\(I,J\asymp d\), so \(M_H\asymp d^2\), and choose

\[
 d\ll T<M_H.
\]

Suppose one proves:

1. the first \(T\) mixed jets have full row rank;
2. the quotient lattice (4.4) contains a vector with \(B\ne0\) and an
   integral lift \(H\) of projective height \(h_{\rm av}\);
3. the specialization is nonzero, which here is simply \(B\ne0\), since
   \(g\) is transcendental.

Then (6.2), (6.3), and (7.1) contradict \(P(e,g)=0\) whenever

\[
 h_{\rm av}+d+w+
 {w^2\bigl(h(B)+w\log(w+2)\bigr)\over1+\log(w+2)}
 =o(T).
\tag{7.2}
\]

For fixed monomial \(B=Y^\mu\), this reduces to the sharp target

\[
 h_{\rm av}+d=o(T).
\tag{7.3}
\]

Ordinary Bombieri--Vaaler may appear to give a small vector when
\(T/(M_H-T)\) is small, but that vector may lie in the \(B=0\) kernel.
The explicit avoidance lift gives \(O(T\log T)\), which misses (7.3).
Thus (7.3) is a genuine quotient-Siegel theorem, not a consequence of the
existing dimension count.

For growing \(w\), determinant averaging has quotient rank \(K=w+1\), but
the last term of (7.2) is exactly the countervailing width-square tax.
This is the precise narrow-resultant versus low-avoidance-height tradeoff.
A sharp constant inequality for a special fixed \(P\) could also settle a
boundary case, but no such inequality is proved here.

## 8. Reproducible finite audit

Run

    python tools/check-relation-adapted-hermite-system.py

The checker treats examples with \(\mu=0,1,2\), constructs the exact
nonhomogeneous interpolant (3.4), verifies order \(\mu+T\), checks the
Vandermonde rank and factorial determinant, and verifies the normalized
norm/raw-resultant distinction.  The displayed denominator data are finite
examples only and are not used as a uniform lower or upper asymptotic
theorem.
