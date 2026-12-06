# Note 1822. Relation-adapted interpolation has an exact window but no height surplus

## 1. Setup and verdict

Assume a fixed irreducible relation

\[
 P(e,g)=0,\qquad g=\log2.
\]

Use the endpoint-adapted parametrization

\[
 E(t)=e^{2t},\qquad G(t)=-\log(1-t),\qquad t_*=\frac12, \tag{1.1}
\]

so \(E(t_*)=e\), \(G(t_*)=g\), and the endpoint lies strictly inside the
unit Taylor disc.  Put

\[
 p(t)=P(E(t),G(t)),\qquad \mu=\operatorname {ord}_{t=0}p(t). \tag{1.2}
\]

Functional algebraic independence makes \(p\) nonzero, hence
\(\mu<\infty\).  For

\[
 A(X,Y)=B(Y)+P(X,Y)H(X,Y),                            \tag{1.3}
\]

one has

\[
 F(t):=A(E(t),G(t))=B(G(t))+p(t)H(E(t),G(t)),         \tag{1.4}
\]

and at the endpoint

\[
 F(1/2)=A(e,g)=B(g).                                  \tag{1.5}
\]

The invisible \(H\)-directions can conditionally create quadratic-order
vanishing while \(B\) has narrow support.  They do not yet give a proof:

* \(\mu>0\) forbids \(B=1\), and requires
  \(\operatorname {ord}_YB\ge\mu\);
* maximal order depends on a full mixed Wronskian and a specified cofactor;
* clearing the rational solution by cofactors gives only
  \(\log L(A)=O_P(T^2\log(d+T))\);
* analytic continuation rewards at most \(T\log2+o(T)\).

For \(T\asymp d^2\), the available primitive height is
\(O(d^4\log d)\), not an arithmetic surplus.

## 2. The \(\mu\)-shift and integral jet matrix

Let \(H\) have bidegrees at most \(a,b\), and set

\[
 N=(a+1)(b+1).
\]

Use the integral basis

\[
 (X-1)^iY^j,\qquad 0\le i\le a,\quad0\le j\le b.      \tag{2.1}
\]

Its restrictions are

\[
 h_{ij}(t)=(e^{2t}-1)^iG(t)^j.                        \tag{2.2}
\]

Changing between \(X^iY^j\) and (2.1) is integral unitriangular, so it does
not change primitivity.  Ordinary derivatives at zero of (2.2), of
\(p(t)\), and of their products are integers.

For \(T>\mu\), define the \((T-\mu)\times N\) matrix

\[
 M_H(T)_{n,(i,j)}
 =\left.\frac {d^{\,\mu+n}}{dt^{\mu+n}}
 \bigl(p(t)h_{ij}(t)\bigr)\right|_{t=0}.              \tag{2.3}
\]

If \(B(Y)=Y^vQ(Y)\), \(Q(0)\ne0\), then

\[
 \operatorname {ord}_0B(G(t))=v.                     \tag{2.4}
\]

Therefore:

* if \(v<\mu\), the leading term of \(B(G)\) cannot be cancelled by \(pH\);
* if \(v\ge\mu\), \(B(G)/p\) is analytic and shifted interpolation applies;
* if \(B=1\) and \(\mu>0\), then \(1+pH\) always has constant term \(1\).

No argument may silently assume \(P(1,0)\ne0\).

## 3. Order counts and the mixed-pivot condition

Define

\[
 \Delta_{a,b}=
 \det\left(
 \frac {d^n}{dt^n}h_{ij}(0)
 \right)_{\substack{0\le n<N\\0\le i\le a,\ 0\le j\le b}}. \tag{3.1}
\]

Multiplication by \(t^{-\mu}p(t)\) is an invertible lower-triangular
operation on jets.  Thus the consecutive shifted \(H\)-jet matrix is
invertible exactly when \(\Delta_{a,b}\ne0\).

This is a full mixed Wronskian condition of the same type isolated in Note
1818.  The checker verifies small rectangles only.  This note does not
claim an all-\((a,b)\) proof.

### 3.1 \(B=1\)

For \(\mu>0\), the order is zero.  For \(\mu=0\) and
\(\Delta_{a,b}\ne0\), rational interpolation gives

\[
 \operatorname {ord}_0(1+pH)\ge N.                   \tag{3.2}
\]

Order \(N+1\) needs one more compatibility.

### 3.2 \(B=Y^v\)

If \(v<\mu\), the order remains \(v\).  If
\(\mu\le v<\mu+N\) and the pivot is nonzero, one can obtain

\[
 \operatorname {ord}_0(Y^v+pH)\ge\mu+N.              \tag{3.3}
\]

If \(v\ge\mu+N\), making \(pH\) vanish up to order \(v-1\) generically
uses all \(N\) jets, leaving \(H=0\).  The generic ceiling is therefore

\[
 T_{\rm mono}=\max\{v,\mu+N\},                        \tag{3.4}
\]

conditional on the pivot and absence of an accidental next relation.

### 3.3 Width \(w\)

Let

\[
 B(Y)=Y^v(q_0+q_1Y+\cdots+q_wY^w),\qquad q_0\ne0.     \tag{3.5}
\]

There are \(K=w+1\) \(B\)-columns.  After deleting the common first
\(\mu\) zero rows, maximal dimension count uses \(N+K-1\) rows and gives

\[
 T=\mu+N+w.                                          \tag{3.6}
\]

Write the resulting matrix as

\[
 \mathcal M_T=[\,M_H(T)\mid M_B(T)\,].                \tag{3.7}
\]

If it has full row rank and a one-dimensional kernel, then the kernel has
\(q_0\ne0\) exactly when

\[
 C_{q_0}:=
 \det\bigl(\mathcal M_T\text{ with the }q_0
 \text{ column deleted}\bigr)\ne0.                   \tag{3.8}
\]

This is the required transpose/cofactor condition.  Dimension counting
alone gives a kernel but does not prove (3.8).  For \(v\ge\mu\), the
generic ceiling is

\[
 T_w=\max\{v,\mu+N+w\},                               \tag{3.9}
\]

subject to the mixed pivot and (3.8).

## 4. Primitive height

The rational kernel is not enough for the resultant argument.  At maximal
order, signed maximal minors provide a primitive integral candidate after
division by their common gcd.  Hadamard gives

\[
 \log L(A)
 \le T\log M_T+\frac T2\log T+O_P(d),                 \tag{4.1}
\]

where \(M_T\) is the largest jet entry.  Direct Leibniz estimates give

\[
 \log M_T=O_P\bigl(T\log(d+T)\bigr),                  \tag{4.2}
\]

and hence

\[
 \log L(A)=O_P\bigl(T^2\log(d+T)\bigr).               \tag{4.3}
\]

For \(a,b\asymp d\), \(N,T\asymp d^2\), so

\[
 \log L(A)=O_P(d^4\log d).                            \tag{4.4}
\]

This upper bound may be far from optimal, but it supplies no useful
surplus.

For a fixed \(B\), write \(b\in\mathbf Z^{T-\mu}\) for its derivative-jet
vector and

\[
 \Lambda_H=M_H(T)\mathbf Z^N\subseteq\mathbf Z^{T-\mu}.
\]

Rational solvability says only that some nonzero multiple of \(b\) lies in
\(\Lambda_H\).  The coefficient of \(B\) after primitive clearing is
controlled by the affine saturation order

\[
 c_{\min}=\min\{c\ge1:cb\in\Lambda_H\}.               \tag{4.5}
\]

When the lattice has full rank, this is the order of the class of \(b\) in
\(\mathbf Z^{T-\mu}/\Lambda_H\); equivalently it is the ratio of the gcd
of maximal minors of \(M_H\) to the gcd of maximal minors of
\([M_H\mid b]\).  Clearing a rational solution replaces the endpoint
\(B(g)\) by \(c_{\min}B(g)\), and \(\log c_{\min}\) is part of
\(\log L(A)\).

The exact full-order examples for \(p(t)=2-e^{2t}\), \(B=1\), and the
square rectangles \(0\le i,j\le d\) already show that this index is not
uniformly tiny.  It equals

\[
 1,\qquad 423911,\qquad
 195160300966438410006737928984812683
 \tag{4.6}
\]

for \(d=1,2,3\), respectively.  The last value is about
\(1.95\cdot10^{35}\).  These three values are finite evidence, not an
asymptotic lower bound, but they rule out treating affine saturation as a
harmless unit-content correction.  The \(d=3\) value is reproduced by the
checker's optional `--extended` mode.

Underinterpolation permits Siegel-lemma vectors, but a short homogeneous
kernel vector may have \(c=0\), equivalently \(q_0=0\).  It does not solve
this nonhomogeneous problem.  The missing arithmetic input is a saturation
bound for the \(H\)-jet lattice inside the augmented lattice, together
with primitive height linear in \(T\).

## 5. Analytic remainder: at most \(T\log2\)

Fix

\[
 \frac12<r<1.
\]

Both \(E\) and \(G\) are analytic on \(|t|\le r\).  If
\(\operatorname {ord}_0F\ge T\), Schwarz's lemma on the radius-\(r\) disc
gives

\[
 |B(g)|=|F(1/2)|
 \le(2r)^{-T}\max_{|t|=r}|F(t)|.                     \tag{5.1}
\]

Put

\[
 D_A=\max\{\deg_XA,\deg_YA\}.
\]

On the fixed radius-\(r\) circle,

\[
 \log\max_{|t|=r}|F(t)|
 \le\log L(A)+C_rD_A.                                \tag{5.2}
\]

With \(c_r=\log(2r)\), this becomes

\[
 -\log|B(g)|
 \ge c_rT-\log L(A)-C_rD_A.                          \tag{5.3}
\]

As \(r\uparrow1\), \(c_r\uparrow\log2\).  Thus the analytic reward is at
most \(T\log2+o(T)\), whereas (4.3) is quadratic in \(T\).
If \(a,b,v+w=O(d)\), then \(D_A=O_P(d)\) and the last term in (5.3) is
the previously advertised \(O_{r,P}(d)\).  For \(v\gg d\), one must retain
\(C_rD_A\); the large-\(v\) branch of (3.9) is not free.

## 6. Endpoint lower bounds and exact window

For \(B=1\), equation (5.3) forces

\[
 c_rT\le\log L(A)+C_rD_A.                            \tag{6.1}
\]

Any alleged construction violating (6.1) has underestimated its height or
boundary norm.

For \(B=Y^v\),

\[
 -\log|B(g)|=v\log(1/g),                              \tag{6.2}
\]

so necessarily

\[
 c_rT\le\log L(A)+C_rD_A+v\log(1/g).                 \tag{6.3}
\]

For \(B(Y)=Y^vQ(Y)\) of normalized width \(w\), Note 1817 gives

\[
 -\log|B(g)|
 \le v\log(1/g)+
 C(2)\frac{w^2\bigl(\log L(Q)+w\log w\bigr)}
 {1+\log w}.                                         \tag{6.4}
\]

Combining with (5.3), a contradiction would require

\[
 c_rT>
 \log L(A)+C_rD_A+v\log(1/g)+
 C(2)\frac{w^2\bigl(\log L(Q)+w\log w\bigr)}
 {1+\log w}.                                         \tag{6.5}
\]

This is the exact break-even window.  With \(T\asymp d^2\) and narrow
\(w\), it requires

\[
 \log L(A)\le\kappa d^2+o(d^2)
\]

with \(\kappa<c_r\) after all other leading constants are included.  The
cofactor estimate \(O(d^4\log d)\) is far outside the window.  Even a
generic \(O(d^2\log d)\) estimate misses the fixed \(c_rd^2\) reward.

## 7. Status

The relation-adapted construction does repair one logical gap from Note
1820: the invisible \(PH\) directions can, conditional on the full mixed
pivot, create \(T\asymp d^2\) vanishing while the endpoint equals a narrow
\(B(g)\).  It does not repair the height ledger.

A positive result now needs all three:

1. an all-degree mixed-pivot theorem and the selected cofactor (3.8);
2. primitive saturation with \(\log L(A)=O(T)\);
3. a leading constant that beats (6.5).

None is proved here.  The result is an exact conditional window, not an
algebraic-independence proof.

## 8. Finite audit

Run:

    python tools/check-relation-adapted-auxiliary-window.py

The checker verifies the \(\mu\)-shift, small mixed jet ranks, the
\(B=1\) obstruction for positive \(\mu\), monomial interpolation, the
width-one cofactor, derivative integrality, and the endpoint factor
\((2r)^{-T}\).  It does not prove the all-degree mixed determinant or a
height theorem.
