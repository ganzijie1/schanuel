# Note 1679. The fixed-\(S\) saddle has a Vandermonde first coefficient

## 1. The normalized first layer

Let

\[
 0<x_1<\cdots <x_S,\qquad a_m=x_m^{-1},\qquad N=ST,
\]

and use the normalization of Notes 1676--1677,

\[
 M_{n,T}(\beta)={D_n(\beta)\over \binom{\beta}{N}}
 =\mathbf E_{T+e_n} Z^{\beta-N}.
\]

Here the expectation on the right has Dirichlet parameters
\((T,\ldots,T)+e_n\), and \(Z=\sum_mx_mU_m\).  Put

\[
 K_T=\left(\prod_{m=1}^Sx_m\right)^{-T},\qquad
 A(w)=\sum_{m=1}^Sa_mw_m.
\]

The projective change of variables

\[
 w_m={x_mU_m\over Z},\qquad
 U_m={a_mw_m\over A(w)},\qquad Z=A(w)^{-1}
\]

has Jacobian \((\prod_mx_m)^{-1}A(w)^{-S}\).  A direct cancellation of
all powers of \(A\) gives the exact identity

\[
 \boxed{
 M_{n,T}(\beta)=K_Ta_nH_{n,T}(\beta),\qquad
 H_{n,T}(\beta)=
 \mathbf E_{\operatorname {Dir}(T,\ldots,T)+e_n}
 A(W)^{-\beta-1}.}                                      \tag{1.1}
\]

Equivalently, if \(W\sim\operatorname {Dir}(T,\ldots,T)\), then

\[
 H_{n,T}(\beta)=S\mathbf E\{W_nA(W)^{-\beta-1}\}.       \tag{1.2}
\]

Thus all columns have the same Laplace phase.  Before normalization its
form is

\[
 \Phi(u)=\sum_m\log u_m-S\log Z(u).
\]

Under the projective change it becomes

\[
 \Phi=\sum_m\log w_m-\sum_m\log x_m,
\]

and its unique saddle is exactly \(w_m=1/S\).  On the tangent hyperplane
\(\sum v_m=0\),

\[
 d^2\Phi(v,v)=-S^2\sum_mv_m^2.                            \tag{1.3}
\]

This removes the moving saddle \(u_m\propto x_m^{-1}\) and leaves the
node dependence entirely in the amplitudes \(W_nA(W)^{-\beta-1}\).

## 2. A positive Andreief formula on the full moderate window

There is a second representation which is better for lower bounds.  Let
independent \(V_m\sim\operatorname {Gamma}(T,x_m)\), with \(x_m\) the
rate, and put \(R=\sum_mV_m\).  Gamma radial integration and

\[
 R^{-\beta-1}={1\over\Gamma(\beta+1)}
 \int_0^\infty s^\beta e^{-sR}\,ds
\]

give, for \(0<\beta<N\),

\[
 \boxed{
 M_{n,T}(\beta)=C_{N,\beta}\int_0^\infty
 {s^\beta\over x_n+s}\prod_{m=1}^S(x_m+s)^{-T}\,ds,\qquad
 C_{N,\beta}={\Gamma(N+1)\over
 \Gamma(N-\beta)\Gamma(\beta+1)}.}                         \tag{2.1}
\]

For increasing \(\beta_1<\cdots<\beta_S\), Andreief's identity becomes

\[
 \det M=\left(\prod_jC_{N,\beta_j}\right)
 \int_{0<s_1<\cdots<s_S}
 \det\left({1\over x_n+s_a}\right)_{n,a}
 \det(s_a^{\beta_j})_{a,j}
 \prod_{a,m}(x_m+s_a)^{-T}\,ds_a.                         \tag{2.2}
\]

Both determinants in the integrand are positive.  The first is the
Cauchy determinant

\[
 \det\left({1\over x_n+s_a}\right)=
 {\Delta(x)\Delta(s)\over\prod_{n,a}(x_n+s_a)},            \tag{2.3}
\]

and the second is a strictly positive generalized Vandermonde.

### Theorem 2.1 (uniform moderate-window lower bound)

Fix \(S\), the positive distinct nodes, and \(B>0\).  There are constants
\(c,C>0\), depending only on these data, such that, for all sufficiently
large \(T\) and

\[
 0<\beta_1<\cdots<\beta_S\le B\sqrt T,
\]

one has

\[
 \boxed{
 \det(M_{n,T}(\beta_j))
 \ge c\,K_T^S\,\Delta(x)\Delta(\beta)\,
 T^{-m}e^{-CT},\qquad m={S(S-1)\over2}.}                  \tag{2.4}
\]

In particular this has exactly the requested shape
\(e^{-C_{S,x}T}T^{-C_S}\Delta(\beta)\) times an explicit node factor.

To prove it, choose fixed disjoint intervals

\[
 J_a=[2a,2a+1],\qquad s_a=y_a/T,\quad y_a\in J_a.
\]

On their product, (2.3) is bounded below by

\[
 c_{S,x}\Delta(x)T^{-m}.                                  \tag{2.5}
\]

The HCIZ formula applied to \(e^{(\log y_a)\beta_j}\), all of whose
parameters are positive and ordered, gives

\[
 \det(y_a^{\beta_j})
 \ge {\Delta(\log y)\Delta(\beta)\over
 \prod_{r=1}^{S-1}r!}
 \ge c_S\Delta(\beta).                                    \tag{2.6}
\]

Also

\[
 \prod_{a,m}(x_m+y_a/T)^{-T}
 \ge K_T^S\exp\left(-\sum_{a,m}{y_a\over x_m}\right)
 \ge c_{S,x}K_T^S.                                        \tag{2.7}
\]

The changes \(s_a=y_a/T\), including the powers \(s_a^{\beta_j}\)
inside their determinant, contribute \(T^{-S-\sum_j\beta_j}\).  Finally,
integrating \(\psi(t)\ge\log(t-\tfrac12)\) and using
\(\beta\le B\sqrt T<N/2\), for all sufficiently large \(T\),

\[
 {C_{N,\beta}\over T^{\beta+1}}
 \ge {(S/2)^{\beta+1}\over\Gamma(\beta+1)}
 \ge e^{-C_{S,B}T}.                                      \tag{2.8}
\]

The sharper loss in the last inequality is only
\(e^{-O_{S,B}(\sqrt T\log T)}\); the displayed form is convenient and
uniform.  Multiplying (2.5)--(2.8) over the fixed-volume box proves
(2.4).  No asymptotic cancellation and no unproved conditional-spline
total positivity enter this argument.

## 3. The strict fixed-frequency asymptotic

Write

\[
 \bar a={1\over S}\sum_ma_m,\qquad
 m={S(S-1)\over2},\qquad
 \Delta(a)=\prod_{i<j}(a_j-a_i),\quad
 \Delta(\beta)=\prod_{i<j}(\beta_j-\beta_i).
\]

### Theorem 3.1

Fix \(S\), the positive distinct nodes, and distinct real numbers
\(\beta_1,\ldots,\beta_S\).  Then, as \(T\to\infty\),

\[
 \boxed{
 \det(H_{n,T}(\beta_j))_{n,j=1}^S
 =(-1)^m{\Delta(a)\Delta(\beta)\over(ST)^m}
 \bar a^{-\sum_j\beta_j-S-m}\{1+O(T^{-1})\}.}            \tag{3.1}
\]

The implied constant is locally uniform while the nodes stay distinct
and the frequencies range over a compact set away from collisions.
Consequently

\[
 \det M=
 K_T^S\left(\prod_na_n\right)(-1)^m
 {\Delta(a)\Delta(\beta)\over(ST)^m}
 \bar a^{-\sum_j\beta_j-S-m}\{1+O(T^{-1})\}.             \tag{3.2}
\]

Because \(x_1<\cdots<x_S\), the sequence \(a_n\) is decreasing and
\((-1)^m\Delta(a)>0\).  Thus (3.1) agrees with the strict total
positivity of Note 1676.

Here is a proof with the cancellation exposed.  Standard multivariate
Laplace expansion at (1.3), applied to the \(S\) amplitudes, gives a
common polynomial flag in the row variable \(a_n\).  After operations by
unit lower-triangular matrices independent of \(n\), its first \(S\)
levels have diagonal coefficients

\[
 c_r(\beta)=
 {(-1)^r(\beta+1)_r\over(ST)^r}
 \bar a^{-\beta-1-r}\{1+O(T^{-1})\},\qquad 0\le r<S.     \tag{3.3}
\]

The remainder after level \(S-1\), together with all corrections to
these levels, is \(O(T^{-m-1})\) after exterior multiplication.  This is
the ordinary finite-order Laplace theorem: the phase is fixed,
nondegenerate, and the amplitudes and their derivatives are bounded in
the stated compact frequency range.  Taking the exterior product of the
polynomial flag gives

\[
 \det(a_n^r)_{n,r=0}^{S-1}=\Delta(a)
\]

and

\[
 \det((\beta_j+1)_r)_{r=0}^{S-1} =\Delta(\beta).
\]

Multiplying the signs, powers of \(ST\), and powers of \(\bar a\) in
(3.3) proves (3.1).  This argument is a finite-dimensional Laplace
proof; it does not use qualitative total positivity to infer a size.

## 4. An exact calibration at \(S\) negative integer frequencies

The constant in (3.1) can be checked without asymptotics.  Set
\(\beta=-k\), \(1\le k\le S\), and \(d=k-1\).  The Dirichlet generating
function gives

\[
 H_{n,T}(-k)=
 {d!\over(ST+1)_d}[z^d]
 {\prod_{i=1}^S(1-a_iz)^{-T}\over1-a_nz}.                 \tag{4.1}
\]

If \(C(z)=\prod_i(1-a_iz)^{-T}=\sum_{q\ge0}c_qz^q\), then

\[
 H_{n,T}(-k)= {d!\over(ST+1)_d}
 \sum_{r=0}^dc_{d-r}a_n^r.                                \tag{4.2}
\]

The columns \(k=1,\ldots,S\) are therefore a common polynomial flag,
and exactly

\[
 \boxed{
 \det(H_{n,T}(-k))_{n,k=1}^S
 =\Delta(a)\prod_{d=0}^{S-1}{d!\over(ST+1)_d}.}           \tag{4.3}
\]

Reordering the frequencies increasingly as
\(-S<\cdots<-1\) contributes \((-1)^m\).  Since
\(\Delta(-S,\ldots,-1)=\prod_{d=0}^{S-1}d!\), formula (4.3)
recovers every constant and sign in (3.1).  For \(S=3\), in particular,

\[
 \det(H_{n,T}(-k))_{n,k=1}^3
 ={2\Delta(a)\over(3T+1)^2(3T+2)}.                        \tag{4.4}
\]

This is an all-\(T\), three-centre determinant, not a numerical guess.

## 5. What the saddle asymptotic does not say uniformly

The asymptotic equivalent of Section 3 does **not** presently hold by
the proof given there uniformly on the full moderate-deviation window
\(|\beta_j|\le C\sqrt T\).  In that window the factor
\(A(W)^{-\beta_j-1}\) moves the Gaussian saddle by its own width.
Infinitely many scalar Laplace terms then resum to a bounded exponential
column factor.  More importantly, after the leading rank-one term is
removed, the first \(S-1\) Hermite levels must be controlled with a
relative remainder uniformly near frequency collisions.

The calculation above strongly identifies the expected sharper form

\[
 \det H=
 e^{O_{S,C,x}(1)}(ST)^{-m}
 \bar a^{-\sum\beta_j-S-m}
 (-1)^m\Delta(a)\Delta(\beta),                             \tag{4.1}
\]

with two-sided constants independent of the frequencies, but this
sharper comparison is a **target**, not a theorem of this note.  The
coarser lower bound (2.4) is already rigorous on the whole window.
Proving the sharper comparison requires a uniform Edgeworth expansion
of the tilted Dirichlet law through Hermite level \(S-1\), or an
equivalent one-dimensional gamma-rate argument with uniform divided
differences.  Ordinary fixed-amplitude Laplace asymptotics cannot simply
be quoted when the amplitude derivatives grow like powers of
\(\sqrt T\).

Thus the first nonzero Gaussian/Hermite coefficient is rigorous for
every fixed \(S\) and fixed distinct frequencies, and it is exactly a
node Vandermonde times \(\Delta(\beta)\).  Independently, the positive
Andreief box proves the requested
\(e^{-C_{S,x,B}T}T^{-C_S}\Delta(\beta)\) lower bound on the entire positive
\(O(\sqrt T)\) window.  Only a sharp relative asymptotic remains open.

## 6. The arithmetic boundary

The gamma-rate identity behind (2.1) can also be written

\[
 M_{n,T}(\beta)=
 S\left(\prod_mx_m^{-T}\right)
 {\Gamma(ST)\over\Gamma(ST-\beta)}
 \mathbf E\{V_nR^{-\beta-1}\}.                            \tag{6.1}
\]

Even the desired uniform extension would bound the normalized analytic
minor.  It would not identify the primitive Fitting content of the
integral orbit--Hermite kernel, nor control the higher Schur tower.  The
distinction made in Note 1677 therefore remains essential: this saddle
calculation removes an analytic quadratic loss, but it does not by
itself prove the selected-place estimate, the anchored Gel'fond
statement, or Schanuel's conjecture.

`tools/check-fixed-s-saddle-determinant.py` verifies the projective
Jacobian bookkeeping, the gamma integral (2.1), the Cauchy and HCIZ sign
conventions, the exact negative-integer determinant, and numerical
convergence to the fixed-frequency asymptotic for three centres.
