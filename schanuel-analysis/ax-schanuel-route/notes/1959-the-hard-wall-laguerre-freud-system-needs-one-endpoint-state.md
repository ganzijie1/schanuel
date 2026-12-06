# Note 1959. The hard-wall Laguerre--Freud system needs one endpoint state

## 1. Formal orthogonal polynomials and the target sign

Put

\[
 M=L-1,qquad A=L+s+1,qquad
 w_k=(-1)^k\rho_k\quad(0\leq k\leq M),
\]

and define the finite functional

\[
 \mathcal L[f]=\sum_{k=0}^M w_k f(k).
\]

Whenever the required leading Hankel determinants are nonzero, let
\(P_n\) be the monic formal orthogonal polynomials, let
\(h_n=\mathcal L[P_n^2]\), and write

\[
 xP_n=P_{n+1}+\alpha_nP_n+\beta_nP_{n-1},
 \qquad \beta_n={h_n\over h_{n-1}}.              \tag{1.1}
\]

The desired alternating pivot law is exactly

\[
 h_n\text{ has sign }(-1)^n
 \quad\Longleftrightarrow\quad
 h_0>0,\quad\beta_n<0.                           \tag{1.2}
\]

Thus a Laguerre--Freud proof must produce an invariant region with all
\(\beta_n<0\) through the target order.  This is the recurrence-coefficient
form of the inertia pattern observed in the positive OPE.  Indeed, if
\(G_m\) is the positive Gram matrix and \(O_m\) its odd-site part, then

\[
 G_m-2O_m=LDL^T,qquad D=\operatorname{diag}(h_0,\ldots,h_{m-1}).
\]

Consequently (1.2) is equivalent to exactly \(\lfloor m/2\rfloor\)
eigenvalues of \(G_m^{-1}O_m\) lying above \(1/2\).

## 2. The low-degree Pearson law has one hard-wall defect

The adjacent ratio is

\[
 {w_{k+1}\over w_k}
 ={k-2L\over(k-(L+s))(k+1-2L)}.                 \tag{2.1}

Set

\[
 \sigma(x)=x(x-A)(x-2L),
 \qquad
 \eta(x)=(x+1)(x-2L),                           \tag{2.2}
\]

and

\[
 \delta=\eta(M)w_M=-L(L+1)w_M.                 \tag{2.3}
\]

For \(0\leq k<M\), direct substitution in (2.1) gives

\[
 \sigma(k+1)w_{k+1}=\eta(k)w_k.                \tag{2.4}
\]

Since \(\sigma(0)=0\), summation and one shift give, for every polynomial
\(f\),

\[
 \boxed{
 \mathcal L[\eta(x)f(x)]
 =\mathcal L[\sigma(x)f(x-1)]+\delta f(M).}     \tag{2.5}
\]

Equivalently, with \(\nabla f(x)=f(x)-f(x-1)\),

\[
 \boxed{
 \mathcal L[\sigma\nabla f]
 =\mathcal L[(\sigma-\eta)f]+\delta f(M).}      \tag{2.6}
\]

The last term is not optional.  The infinite-support generalized
hypergeometric Pearson equation drops it, and therefore is not the
finite hard-wall equation.

One can remove the displayed defect by multiplying (2.4) by
\((k+1)(M-k)\).  This gives the boundary-free pair

\[
 \widetilde\sigma(x)=x(L-x)(x-A)(x-2L),
\]

\[
 \widetilde\eta(x)=(x+1)(M-x)(x-2L).            \tag{2.7}
\]

The price is a quartic/cubic Pearson system.  It is algebraically
equivalent to retaining the rank-one endpoint state below; it does not
turn the weight into a positive generalized-Hahn weight.

## 3. Exact ladder compatibility

Let

\[
 \mathbf P=(P_0,P_1,\ldots)^T,qquad
 x\mathbf P=J\mathbf P,qquad
 H=\operatorname{diag}(h_0,h_1,\ldots),
\]

where \(J\) is the monic Jacobi matrix with diagonal \(\alpha_n\), upper
diagonal one, and lower diagonal \(\beta_n\).  Let the lower unitriangular
shift matrix \(\Pi\) be defined by

\[
 \mathbf P(x+1)=\Pi\mathbf P(x).                \tag{3.1}
\]

It is determined by \(J\), not an independent variable, because

\[
 \boxed{J\Pi-\Pi J=\Pi,qquad\Pi_{nn}=1.}       \tag{3.2}
\]

Finally put \(p=(P_0(M),P_1(M),\ldots)^T\).  Applying (2.5) entrywise to
\(\mathbf P\mathbf P^T\) gives the hard-wall Laguerre--Freud string
equation

\[
 \boxed{
 \eta(J)H
 =\Pi^{-1}\sigma(J)H\Pi^{-T}+\delta pp^T.}     \tag{3.3}
\]

The remaining compatibility identities are

\[
 \boxed{JH=HJ^T,qquad Mp=Jp.}                  \tag{3.4}
\]

Equations (3.2)--(3.4) are a closed exact ladder system.  Their entries
are the Laguerre--Freud equations for \(\alpha_n,\beta_n\), with one
rank-one hard-wall state.  Conversely, expanding (3.3), using (3.2),
recovers (2.5), so no compatibility condition has been lost.

## 4. The minimal local endpoint variables

Where the endpoint evaluations are nonzero, put

\[
 r_n={P_n(M)\over P_{n-1}(M)},qquad
 q_n={\delta P_n(M)^2\over h_n}.                 \tag{4.1}
\]

Evaluation of (1.1) at \(M\), and \(h_n=\beta_nh_{n-1}\), give

\[
 \boxed{
 r_{n+1}=M-\alpha_n-{\beta_n\over r_n},
 \qquad
 q_n=q_{n-1}{r_n^2\over\beta_n}.}               \tag{4.2}

Thus a scalar local realization of the rank-one term needs two
first-order numbers \((r_n,q_n)\), equivalently one second-order endpoint
solution \(P_n(M)\) together with its normalization.  If an endpoint
evaluation vanishes, the vector form (3.3)--(3.4) remains regular.

There is no autonomous two-variable recurrence for
\((\alpha_n,\beta_n)\) obtained from the interior generalized-hypergeometric
Pearson ratio alone: the right side of (3.3) contains \(q_n\) and
\(q_n/r_n\).  Dropping them is exactly dropping the finite boundary.
The shift matrix \(\Pi\) is not a further missing variable, since its
lower diagonals are recursively fixed by (3.2).

## 5. Why the obvious positivity region does not close

Assume temporarily that \(h_0>0\) and \(\beta_j<0\) up to step \(n\).
Then (4.2) forces \(q_j\) to alternate sign.  More precisely,

\[
 \operatorname{sgn}\delta=(-1)^N,qquad
 \operatorname{sgn}q_j=(-1)^{N+j}               \tag{5.1}
\]

whenever \(P_j(M)\ne0\).  The Riccati update for \(r_n\) also has a pole
at zero and no fixed half-line invariant under arbitrary
\(\alpha_n\in\mathbb R,\beta_n<0\).

Therefore the standard positive generalized-Hahn invariant region does
not analytically continue to this signed hard-wall packet.  The exact
system isolates what a successful proof still needs: a coupled invariant
region for

\[
 \beta_n<0,qquad (-1)^{N+n}q_n>0,
\]

together with a pole-avoiding control of \(r_n\).  The Laguerre--Freud
compatibility alone does not provide those inequalities.

## 6. Relation to the generalized-Hahn literature

Dominici's generalized-Hahn type-I equations treat a positive or
analytically continued infinite-support Pearson weight whose ratio has
the prescribed hypergeometric form and no terminal defect.  Our ratio
(2.1) is a \({}_2F_2\)-coefficient ratio after cancellation, and the
support is cut at \(M=L-1\), well before its natural hypergeometric
termination at \(2L\).  Substituting the parameters into the infinite
equations therefore omits precisely \(\delta pp^T\).

The matrix Pearson formalism of the later generalized-hypergeometric
work does allow finite supports, but its structure matrix specializes
here to (3.2)--(3.3); it does not eliminate the endpoint state or prove
the sign of \(\beta_n\).

References used for comparison are D. Dominici, *Laguerre--Freud
equations for generalized Hahn polynomials of type I*, J. Difference
Equ. Appl. 24 (2018), 916--940, DOI 10.1080/10236198.2018.1441836, and
C. Alvarez-Fernandez et al., *Pearson equations for discrete orthogonal
polynomials: I. Generalized hypergeometric functions and Toda equations*,
Stud. Appl. Math. 148 (2022), 1145--1190, DOI 10.1111/sapm.12471.
All parameter substitutions and the boundary term above are derived
directly from (2.1).

Run

    python tools/check-note1959-hard-wall-laguerre-freud.py

