# Note 1983. The third-order ODE quartic is indefinite and the raw Bessel plane has the wrong sign

## 1. Compress the finite determinant to three initial values

Put

\[
 n=4N,\qquad A=62N+1,\qquad D=114N
\]

and

\[
 h_N(z)={}_2F_2\!\left(
 \begin{matrix}-n,-n\\1,A\end{matrix};-z\right),
 \qquad f_N=(1+\theta/D)h_N.                     \tag{1.1}
\]

The terminating `2F2` satisfies

\[
 \boxed{\theta^2(\theta+A-1)h_N
       +z(\theta-n)^2h_N=0.}                    \tag{1.2}
\]

Write

\[
 m_j=\theta^jh_N(1),\qquad q_j=\theta^jf_N(1)=m_j+{m_{j+1}\over D}.
\]

Applying `theta^k` to (1.2) and then putting `z=1` gives the exact recursion

\[
 m_{k+3}=-(A-1)m_{k+2}
 -\left[(\theta+1)^k(\theta-n)^2h_N\right]_{z=1}.            \tag{1.3}
\]

Thus `m_3,...,m_7` are linear forms in the three-state vector

\[
 (X_0,X_1,X_2)=(m_0,m_1,m_2),
\]

and

\[
 Q_N(X_0,X_1,X_2)=\det(q_{i+j})_{0\le i,j<4}                \tag{1.4}
\]

is a homogeneous ternary quartic.

## 2. The ODE-induced quartic is never positive semidefinite

At the simplest coordinate direction one obtains

\[
 Q_N(0,1,0)=-{16\over10556001N}P(N),                         \tag{2.1}
\]

where

\[
\begin{aligned}
P(N)={}&305695862784N^6-121091281536N^5+3702529664N^4\\
&-78004444N^3+1298340N^2-9923N+4.
\end{aligned}                                                \tag{2.2}
\]

Positivity of `P` is exact.  On putting `N=j+1`,

\[
\begin{aligned}
P(j+1)={}&305695862784j^6+1713083895168j^5
+3983684063744j^4\\
&+4917736554532j^3+3396507589392j^2
+1243297461105j\\
&+188230394889>0.                                             \tag{2.3}
\end{aligned}
\]

Hence

\[
 \boxed{Q_N(0,1,0)<0\quad\hbox{for every }N\ge1.}            \tag{2.4}
\]

If denominators are cleared by defining

\[
 \widehat Q_N=8\cdot10556001N^4Q_N,
\]

then the same certificate reads

\[
 \widehat Q_N(0,1,0)=-128N^3P(N).                            \tag{2.5}
\]

This explains the two superficially different normalizations of the same
negative direction.  No positive-semidefinite Gram matrix or global
sum-of-squares decomposition can follow from the third-order ODE alone.

## 3. The uncorrected Bessel slow plane also has the wrong sign

The leading Bessel scale from Note 1980 is

\[
 \rho_N={16N^2\over62N+1}.
\]

The exact Bessel equation would suggest the plane

\[
 X_2=-\rho_NX_0.                                             \tag{3.1}
\]

Substitution in the finite ODE quartic gives

\[
 Q_N(X_0,X_1,-\rho_NX_0)
 =\sum_{k=0}^4c_k(N)X_0^{4-k}X_1^k.                          \tag{3.2}
\]

Exact factorization shows

\[
 \boxed{c_k(N)<0\qquad(0\le k\le4,\ N\ge1).}                \tag{3.3}
\]

For each coefficient, after removing its explicit negative rational
prefactor, the remaining polynomial becomes coefficientwise positive on
writing `N=j+1`.  The five coefficient vectors, from highest to lowest
power of `j`, are

\[
\begin{array}{c|l}
k&\text{positive coefficients}\\ \hline
0&(9031424852736,34479303049008,49206690010716,
31100417423132,7341596801481)\\
1&(26857158067584,129474939191392,249278608690768,
239555979096408,114890078069770,21994926739695)\\
2&(4738285873152,27826497826572,68086552510621,
88847282755031,65213225557814,25528039136080,4163755774326)\\
3&(2171208866112,13039332699104,32627162668412,
43539513144086,32680757561733,13082216055028,2181932802075)\\
4&(305695862784,1713083895168,3983684063744,
4917736554532,3396507589392,1243297461105,188230394889).
\end{array}                                                   \tag{3.4}
\]

Thus merely proving that the actual state is close to (3.1) cannot prove
the determinant sign.  The first correction to the slow plane is singularly
important: although it is smaller entrywise, it supplies the first
nonvanishing positive term after the Hankel rank cancellations.

## 4. The next exact target

The actual terminating solution is selected by its value at `z=0`, so it
occupies one special curve in the three-dimensional ODE state space.  A
finite-parameter proof must use that selection condition.  The next target
is therefore an explicit corrected slow relation

\[
 X_2=-\rho_NX_0+a_NX_1+b_NX_0+R_N,                           \tag{4.1}
\]

with coefficients chosen through the first nontrivial WKB order and a
uniform bound on `R_N`.  The bound must be inserted into the quartic before
discarding terms; a coarse `R_N=o(\rho_NX_0)` estimate is not sign-stable.

Equivalently, on the Schur side one needs a deformed biorthogonal/Toeplitz
factorization that retains the `C,D` content multipliers.  The naked
Narayana square and the raw Bessel plane both lose precisely the correction
that decides the finite determinant sign.

Run

    python tools/check-note1983-finite-ode-quartic-no-go.py

