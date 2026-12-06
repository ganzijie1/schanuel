# Note 1927. The six-state displacement bound follows from two shifted kernel flags

## 1. Canonical kernel polynomials

Work in a coefficient chart in which the first \(n\) endpoint columns
and the first \(n\) Jacobi columns are nonsingular.  Write

\[
 U=[U_0\ U_1],\quad H^{\mathsf T}=[V_0\ V_1],
 \qquad X=U_0^{-1}U_1,\quad Y=V_0^{-1}V_1.            \tag{1.1}
\]

For \(0\le j<d=L+1-n\), define

\[
\begin{aligned}
 q_j^U(t)&=t^{n+j}-p_j^U(t),
 &p_j^U(t)&=\sum_{i=0}^{n-1}X_{i,j}t^i,\\
 q_j^J(t)&=t^{n+j}-p_j^J(t),
 &p_j^J(t)&=\sum_{i=0}^{n-1}Y_{i,j}t^i.
\end{aligned}                                         \tag{1.2}
\]

The coefficient vectors of the \(q_j^U\) form the canonical basis of
\(\ker U\), and those of \(q_j^J\) form the canonical basis of
\(\ker H^{\mathsf T}\).

## 2. The Jacobi shift defect has dimension two

Put

\[
 R_j^J=p_{j+1}^J-tp_j^J
 =-(q_{j+1}^J-tq_j^J).                               \tag{2.1}
\]

Every \(q_j^J\) is orthogonal to \(1,t,\ldots,t^{n-1}\) for the beta
weight.  Therefore, for \(0\le k<n-1\),

\[
 \int t^kR_j^J(t)\,t^b(1-t)^qdt
 =\int t^{k+1}q_j^J(t)\,t^b(1-t)^qdt=0.              \tag{2.2}
\]

The polynomials \(R_j^J\) have degree at most \(n\).  They lie in the
common kernel of \(n-1\) independent moment functionals on the
\((n+1)\)-dimensional space \(\operatorname {Pol}_{\le n}\).  Hence

\[
 \boxed{\dim\operatorname {span}\{R_j^J\}\le2.}      \tag{2.3}
\]

This proves \(\operatorname {rank}\nabla Y\le2\) without using a Jacobi
closed formula.

## 3. The endpoint shift defect has dimension four

Let the endpoint kernel conditions be

\[
\begin{aligned}
 A_a(Q)&=\int t^aQ(t)\,d\mu_A(t)=0,
 &&A_0\le a\le A_1,\\
 D_a(Q)&=\int t^a(Q(t)-Q(0))\,d\mu_B(t)=0,
 &&B_0\le a\le B_1,
\end{aligned}                                         \tag{3.1}
\]

with respectively \(n-g\) and \(g\) conditions.  Put

\[
 R_j^U=p_{j+1}^U-tp_j^U
 =-(q_{j+1}^U-tq_j^U).                               \tag{3.2}
\]

For every non-top \(A\)-index,

\[
 A_a(R_j^U)=A_{a+1}(q_j^U)=0.                        \tag{3.3}
\]

For the shifted \(D\)-conditions, let
\(m_a^B=\int t^a\,d\mu_B(t)\).  Directly from (3.1),

\[
 \boxed{D_a(R_j^U)=q_j^U(0)m_{a+1}^B,
 \qquad B_0\le a<B_1.}                              \tag{3.4}
\]

Thus each \(R_j^U\), together with the one scalar state
\(\xi_j=q_j^U(0)\), belongs to the solution space

\[
\begin{cases}
 A_a(R)=0,&A_0\le a<A_1,\\
 D_a(R)=\xi m_{a+1}^B,&B_0\le a<B_1.
\end{cases}                                           \tag{3.5}
\]

There are \((n-g-1)+(g-1)=n-2\) independent equations on
\((R,\xi)\in\operatorname {Pol}_{\le n}\times\mathbb Q\), a space of
dimension \(n+2\).  Independence follows from that of the corresponding
subset of the original endpoint rows in the chosen nonsingular chart.
Therefore

\[
 \boxed{\dim\operatorname {span}\{R_j^U\}\le4.}      \tag{3.6}
\]

The fourth state is exactly the rank-one constant-term boundary; it is
not an unexplained numerical artifact.

## 4. The compressed pairing has displacement rank at most six

Let \(\langle f,g\rangle_c\) denote the ordinary coefficient dot
product.  The canonical compressed pairing is

\[
 \mathcal P_{ij}=\langle q_i^J,q_j^U\rangle_c
 =(I+Y^{\mathsf T}X)_{ij}.                            \tag{4.1}
\]

Since multiplication by \(t\) preserves this coefficient pairing,
and

\[
 q_{i+1}^J=tq_i^J-R_i^J,qquad
 q_{j+1}^U=tq_j^U-R_j^U,                              \tag{4.2}
\]

one obtains the exact displacement factorization

\[
\boxed{
 \mathcal P_{i+1,j+1}-\mathcal P_{ij}
 =-\langle q_{i+1}^J,R_j^U\rangle_c
  -\langle R_i^J,tq_j^U\rangle_c.}                   \tag{4.3}
\]

The first matrix on the right has rank at most four by (3.6), and the
second has rank at most two by (2.3).  Consequently

\[
 \boxed{\operatorname {rank}\nabla\mathcal P\le6.}    \tag{4.4}
\]

This proves the structural conjecture of Note 1925 in every nonsingular
canonical chart.  Equality is not needed for the algorithm; the exact
audits show equality in the nontruncated packets.

## 5. What remains genuinely unproved

Two different nonvanishing issues must not be conflated:

1. prove that the selected endpoint chart \(U_0\) is nonsingular for
   every \(N\), or construct a uniformly valid alternative chart;
2. prove that the six-generator generalized Schur/Bareiss pivots of
   \(\mathcal P\) never vanish.

The beta chart \(V_0\) is a positive beta Hankel matrix and is already
nonsingular.  Formula (4.4) reduces the second issue to bounded-state
generator elimination, but it does not by itself prove the pivots.

Run

    python tools/check-note1927-six-state-displacement-factorization.py

