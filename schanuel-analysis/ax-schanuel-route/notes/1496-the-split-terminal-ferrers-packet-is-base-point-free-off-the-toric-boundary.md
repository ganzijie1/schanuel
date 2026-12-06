# The split Ferrers packet is base-point-free through degree five

## 1. Packet and finite theorem

Put

\[
 a=x_2-x_1,\qquad x=y_1=1+b,\qquad y=y_2=1+c,
\]

so the exponential derivations on the split leaf are

\[
 D_1=-\partial_a+x\partial_x,qquad
 D_2= \partial_a+y\partial_y.                         \tag{1.1}
\]

Use the actual total-degree source

\[
 P_D=\langle a^ib^jc^k:i+j+k\leq D\rangle_{\mathbf Q}. \tag{1.2}
\]

The translation \((b,c)\mapsto(x-1,y-1)\) is integral unitriangular and
preserves this filtration.  Let \(K_{D,T}\subset P_D\) consist of the
polynomials whose restriction to

\[
 \Phi(z_1,z_2)=(z_1,z_2,e^{z_1},e^{z_2})              \tag{1.3}
\]

has total Taylor order at least \(T\) at zero.  Its full first-layer packet
ideal is

\[
 \mathfrak b_{D,T}=
 \left(D_1^uD_2^{T-u}F:F\in K_{D,T},\ 0\leq u\leq T\right)
 \subset\mathbf Q[a,x,y].                              \tag{1.4}
\]

Write \(\tau_D=\lfloor(D+2)^2/4\rfloor\).  Exact computation proves

\[
 \boxed{
 \begin{aligned}
 \mathfrak b_{D,\tau_D}&=(x,y)&& (1\leq D\leq5),\\
 \mathfrak b_{D,\tau_D-1}&=(x,y)&& (2\leq D\leq5),\\
 \mathfrak b_{1,1}&=(1).&
 \end{aligned}}                                       \tag{1.5}
\]

Thus, in this range,

\[
 \sqrt{\mathfrak b_{D,T}}=(x,y),\qquad
 V(\mathfrak b_{D,T})=\{x=y=0\},\qquad
 \mathfrak b_{D,T}:(xy)^\infty=(1).                   \tag{1.6}
\]

The selected origin \((a,x,y)=(0,1,1)\) and the diagonal
\(a=0,x=y\) are not base-locus components.  The sole component through
degree five is the forced toric boundary, absent from
\(\mathbf G_a\times\mathbf G_m^2\).

This is a finite theorem, not an all-degree theorem.  Section 3 proves that
the tempting scheme-theoretic extrapolation \(\mathfrak b=(x,y)\) is false
in higher degree.

## 2. Exact total-degree matrix and Ferrers identification

In logarithmic target coordinates the matrix defining \(K_{D,T}\) has
columns \((i,j,k)\), \(i+j+k\leq D\), and rows \((r,s)\), \(r+s<T\):

\[
 A_{(r,s),(i,j,k)}=
 [b^rc^s]\,(L(c)-L(b))^ib^jc^k,
 \qquad L(q)=\log(1+q).                                \tag{2.1}
\]

This is the actual matrix of Notes 1472 and 1483, not a rectangular source
enlargement or a selected Mahler witness.  Its finite dual algebra is

\[
 A_D=\mathbf Q[K,S]/
 \bigcap_{s=0}^D\left(S-s,
       \prod_{k=0}^s(K-k)^{D-s+1}\right).              \tag{2.2}
\]

The central Ferrers lengths are

\[
\begin{array}{ll}
D=2d:&\lambda_0=(d+1)^2,quad
 \lambda_{2j-1}=\lambda_{2j}=(d+1)^2-j^2,\\[1mm]
D=2d+1:&\lambda_{2j}=\lambda_{2j+1}
 =(d+1)(d+2)-j(j+1).
\end{array}                                             \tag{2.3}
\]

Note 1483 proves that \(K^iS^v\), \(0\leq i<\lambda_v\), are the filtered
standard monomials.  Hence the top layer has dimension one in even degree
and dimension two in odd degree \(D\geq3\).  The checker constructs the
whole kernel at both \(T=\tau_D\) and \(T=\tau_D-1\), so (1.5) concerns the
full Ferrers packet.

## 3. What is true in every degree, and why linear peeling fails

For a homogeneous monomial in \((x,y)\),

\[
 D_1(a^ix^{s-k}y^k)=(-\partial_a+s-k)
                     (a^ix^{s-k}y^k),
 \quad
 D_2(a^ix^{s-k}y^k)=(\partial_a+k)
                     (a^ix^{s-k}y^k).                 \tag{3.1}
\]

Thus both derivations preserve homogeneous \((x,y)\)-degree.  At
\(x=y=0\), a word of length \(T>D\) reduces to
\((\pm\partial_a)^T\) on a polynomial of \(a\)-degree at most \(D\).
Consequently

\[
 \mathfrak b_{D,T}\subset(x,y)                        \tag{3.2}
\]

at the terminal and next-to-terminal cutoffs, except for \(D=T=1\).  This
proves the forced boundary component in every degree.

There is a stronger obstruction to the claimed equality.  For \(D=2d\),
Notes 1479 and 1480 show that the unique terminal direction is supported in
homogeneous blocks

\[
 s=d-1,d,d+1.                                          \tag{3.3}
\]

For \(D=2d+1\), Notes 1480 and 1482 show that the terminal plane is spanned
by two vectors whose combined support starts in block \(s=d-1\).  Equation
(3.1) therefore proves

\[
 \boxed{\mathfrak b_{D,\tau_D}\subset(x,y)^{d-1}}
 \qquad(D=2d\text{ or }2d+1,\ d\geq2).                 \tag{3.4}
\]

For \(d\geq3\), the right side is contained in \((x,y)^2\), so
\(\mathfrak b_{D,\tau_D}\ne(x,y)\).  This is a rigorous counterexample to
the former all-degree extrapolation, beginning no later than \(D=6\).

An earlier draft asserted that the central Newton recursion supplied unit
endpoint pivots \(x,y\).  That was unjustified and is withdrawn.  Note
1483 controls filtered rank and leading monomials in the dual
\((K,S)\)-algebra.  It does not give unimodular
\(\mathbf Q[a,x,y]\)-operations on the packet matrix, and (3.4) proves
that such linear pivots cannot exist in high degree.

The correct all-degree questions are only

\[
 \sqrt{\mathfrak b_{D,\tau_D}}\stackrel?=(x,y),\qquad
 \sqrt{\mathfrak b_{D,\tau_D-1}}\stackrel?=(x,y).      \tag{3.5}
\]

They allow a growing boundary thickening and would still imply toric
base-point-freeness.  The terminal question should be attacked using the
explicit even/odd Mahler spanning vectors.  The subterminal question needs
an explicit basis of the complete subterminal Ferrers layer.  Neither is
proved here.

## 4. Gröbner, radical, elimination, saturation, and Fitting in the audited range

For every nonspecial case in (1.5), exact reduction gives the reduced
Gröbner basis

\[
 \operatorname {GB}(\mathfrak b_{D,T})=\{x,y\}.        \tag{4.1}
\]

It is prime and radical.  Elimination of \(a\) gives

\[
 \mathfrak b_{D,T}\cap\mathbf Q[x,y]=(x,y).            \tag{4.2}
\]

Introducing a selector \(q\) gives

\[
 \big(\mathfrak b_{D,T},1-qxy\big)
 \cap\mathbf Q[a,x,y]=(1),                             \tag{4.3}
\]

which is the standard Gröbner certificate for (1.6).  On the diagonal
\(a=0,x=y\), the ideal restricts to \((x)\), hence has no toric zero.

If \(F_j\) is a basis of \(K_{D,T}\), let

\[
 B_{D,T}=\big(D_1^uD_2^{T-u}F_j\big)_
 {0\leq u\leq T,\ 1\leq j\leq\dim K_{D,T}}.           \tag{4.4}
\]

Then

\[
 \mathfrak b_{D,T}=I_1(B_{D,T})
 =\operatorname {Fitt}_{T}(\operatorname {coker}B_{D,T}), \tag{4.5}
\]

using \(\operatorname {Fitt}_i(\operatorname {coker}B)
=I_{T+1-i}(B)\).  Thus the computation determines the scheme-theoretic
simultaneous-zero support, not merely sampled points.

## 5. Consequence for the Massold route

Through \(D=5\), computational algebra rules out a split-leaf base point:
both terminal and next-to-terminal full packets are base-point-free on the
group chart.  This does not yet supply an asymptotic Massold input.

Three independent gates remain:

1. prove one or both radical statements (3.5) for every \(D\), retaining
   the boundary thickening forced by (3.4);
2. transport that result through the connection and excess-normal curvature
   of the actual minimal locus; and
3. overcome the factorial/height obstruction of Notes 1479--1483.

Therefore computation is useful: it identifies the exact finite Fitting
scheme and exposes the false linear-pivot extrapolation.  It has not closed
the all-degree Massold base-locus hypothesis.

## 6. Checker

`tools/check-split-ferrers-packet-base-locus.py` independently:

1. rebuilds the actual total-degree matrix (2.1);
2. computes exact rational bases of \(K_{D,T}\);
3. applies (1.1) to every kernel direction;
4. computes the entry/Fitting ideal and reduced Gröbner basis;
5. checks the radical, elimination, diagonal restriction, and selector
   saturation; and
6. proves (1.5) through \(D=4\) by default and through \(D=5\) with
   `--extended`.

The extended computation passes.  No all-degree base-locus claim is encoded
in the checker.
