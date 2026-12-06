# Note 1974. The endpoint ray is an adjacent-kernel Hurwitz pencil

## 1. The ray gives an exact contiguous decomposition

Put

\[
 x=n+u,\qquad B=n+v.
\]

On the only parameter ray needed by the application,

\[
 33v=26n+59u,
\]

one has the much stronger identity

\[
 \boxed{B={59x\over33}.}                                      \tag{1.1}
\]

Let

\[
 \lambda_x(k)=(-1)^k{n\choose k}^2x^{\underline k},\qquad
 F_x(z)=\sum_{k=0}^n\lambda_x(k)z^k.
\]

Since

\[
 \lambda_{x-1}(k)={x-k\over x}\lambda_x(k),                  \tag{1.2}
\]

the ray weight of Note 1973 satisfies, term by term,

\[
 \lambda_x(k){59x-33k\over59x}
 ={26\over59}\lambda_x(k)+{33\over59}\lambda_{x-1}(k).       \tag{1.3}
\]

Consequently the corrected kernel is exactly

\[
 \boxed{Q_n={26\over59}F_x+{33\over59}F_{x-1}.}               \tag{1.4}
\]

Equivalently, with \(\theta=z\,d/dz\),

\[
 F_{x-1}=F_x-{1\over x}\theta F_x,
 \qquad
 Q_n=F_x-{33\over59x}\theta F_x.                             \tag{1.5}
\]

This is the ray-specific structure that is invisible in the failed
two-variable coefficient cones.

There is no literal hypergeometric order cancellation.  The Pearson quotient
remains

\[
 {a_{k+1}\over a_k}
 =-{(n-k)^2(x-k)[59x-33(k+1)]\over
        (k+1)^2[59x-33k]},                                    \tag{1.6}
\]

and the corresponding expression remains a generic terminating \({}_4F_2\).
What has dropped in complexity is not its hypergeometric order but its
parameter geometry: it is a fixed positive combination of two adjacent
\({}_3F_1\) kernels.

## 2. The Christoffel pencil

For arbitrary \(a,b>0\), let \(L_x\) be the moment functional with masses
\(\lambda_x(k)\), and put

\[
 M_x^{(d)}=(L_x(k^{i+j}))_{0\le i,j<d},\qquad
 H_x^{(d)}=(L_x(k^{i+j+1}))_{0\le i,j<d}.
\]

Equation (1.2) gives the exact adjacent Christoffel relation

\[
 \boxed{M_{x-1}^{(d)}=M_x^{(d)}-{1\over x}H_x^{(d)}}           \tag{2.1}
\]

and hence

\[
 M^{(d)}(a,b)=aM_x^{(d)}+bM_{x-1}^{(d)}
 =(a+b)M_x^{(d)}-{b\over x}H_x^{(d)}.                         \tag{2.2}
\]

Thus the ray is one point, \((a,b)=(26/59,33/59)\), in a positive
Christoffel pencil.  If \(M_x^{(d)}\) is nonsingular and

\[
 J_d=(M_x^{(d)})^{-1}H_x^{(d)},
\]

then

\[
 \det M^{(d)}(a,b)
 =\det M_x^{(d)}\det\!\left((a+b)I-{b\over x}J_d\right).       \tag{2.3}
\]

This turns mixed positivity into a half-plane spectral problem for the
finite Jacobi compression.

## 3. The spectrum is not positive real, but the half-plane statement survives

A real-root or positive-generalized-eigenvalue proof is impossible.  Already
at \(n=x=6,d=4\), after removal of the positive content,

\[
\begin{split}
 \det(M_{x-1}^{(4)}+zM_x^{(4)})={}&
 165158712z^4+264132846z^3+155165249z^2\\
 &+38907765z+3729850,                                        \tag{3.1}
\end{split}
\]

and a Sturm count gives no real zero.  The correct spectral target is instead

\[
 \boxed{\operatorname{Re}\operatorname{spec}(I-J_d/x)>0.}     \tag{3.2}
\]

There is a tempting Jacobi-matrix sufficient condition for (3.2).  Write the monic formal
orthogonal-polynomial recurrence as

\[
 p_{j+1}(t)=(t-\alpha_j)p_j(t)-\beta_jp_{j-1}(t).              \tag{3.3}
\]

If \(\beta_j<0\), its Jacobi matrix is diagonally similar over the reals to

\[
 \operatorname{diag}(\alpha_0,\ldots,\alpha_{d-1})+S,
 \qquad S^T=-S.                                               \tag{3.4}
\]

The Hermitian part is therefore the diagonal matrix of the \(\alpha_j\), so

\[
 \min_j\alpha_j\le\operatorname{Re}\zeta
 \le\max_j\alpha_j\quad(\zeta\in\operatorname{spec}J_d).     \tag{3.5}
\]

Accordingly, the two explicit inequalities

\[
 \boxed{\beta_1,\ldots,\beta_{d-1}<0,
 \qquad \alpha_0,\ldots,\alpha_{d-1}<x}                      \tag{3.6}
\]

would prove the whole positive \((a,b)\) pencil at once.  They are not true,
however.  With the standard normalization

\[
 \beta_j={D_{j+1}D_{j-1}\over D_j^2},\qquad
 D_j=\det(\mu_{r+s})_{0\le r,s<j},
\]

exact arithmetic gives

\[
 (n,x)=(10,10):\quad
 \beta_2={7753930747442149030323617906037\over
 2505897202372988834301018453316}>0,                       \tag{3.7}
\]

while

\[
 (n,x)=(5,7):\quad
 \alpha_0={\mu_1\over\mu_0}={16625\over1506}>7=x.          \tag{3.8}
\]

Thus scalar diagonal-plus-skew dissipativity is a genuine no-go, not the
remaining lemma.  The observed stability must arise only after at least a
two-level block grouping, equivalently from the quartic Hurwitz/subresultant
chain in Note 1975.

## 4. Exact quartic evidence: a mixed cone and a Hurwitz cone

For \(d=4\), put \(x=n+u\) and define

\[
 P_{n,u}(t)=\det(M_x^{(4)}+tM_{x-1}^{(4)})
 =C_0(u)+C_1(u)t+\cdots+C_4(u)t^4.                            \tag{4.1}
\]

Exact integer polynomial arithmetic gives the following finite theorem:

\[
 \boxed{C_j(u)\in\mathbb Z_{>0}[u]
 \quad(0\le j\le4,\ 4\le n\le100).}                         \tag{4.2}
\]

Every \(C_j\) has degree \(4n-6\).  In particular, (4.2) proves the desired
ray sign for every checked \(n\), and in fact proves it for every \(a,b>0\),
not merely the ratio \(26:33\).

There is a stronger observed invariant.  The quartic Routh--Hurwitz minors

\[
 \Delta_2=C_3C_2-C_4C_1,                                     \tag{4.3}
\]

\[
 \Delta_3=C_3C_2C_1-C_4C_1^2-C_3^2C_0                       \tag{4.4}
\]

also satisfy

\[
 \boxed{\Delta_2,\Delta_3\in\mathbb Z_{>0}[u]
 \quad(4\le n\le100).}                                      \tag{4.5}
\]

Their degrees are \(8n-12\) and \(12n-18\).  Hence every polynomial
\(P_{n,u}\) in the checked range is strictly Hurwitz stable: all its zeros
lie in the open left half-plane.  By (2.3), this is exactly the right-half-
plane statement (3.2), including the nonreal conjugate pairs missed by a
real-root argument.

## 5. What is proved and what remains

The ray specialization has therefore produced a viable replacement for the
dead bivariate monomial cone:

1. an exact adjacent-kernel decomposition, not a heuristic approximation;
2. a one-variable mixed cone verified exactly through \(n=100\);
3. a still stronger Hurwitz invariant verified through the same range; and
4. a concrete all-\(n\) target: positivity of the two-level quartic
   Hurwitz/subresultant chain.

This is not yet an all-\(n\) proof.  Equations (3.7)--(3.8) rule out the
scalar Jacobi shortcut.  The next useful symbolic calculation is instead to
derive the two Hermite--Biehler subresultants from the specialized Pearson
system, or to find a positive two-by-two block Lyapunov metric.  Either would
convert the finite evidence into a uniform quartic theorem without returning
to the false two-dimensional cone.
