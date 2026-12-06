# Note 1712. Curvilinear CRT reduces the box kernel to a Hermite--Pade module

## 1. Geometric formulation

Let

\[
 R=K[\Theta],\qquad P=R[X,Y],\qquad
 D=X\partial_X+\alpha Y\partial_Y,                            \tag{1.1}
\]

where \(K\) contains \(b,\alpha\), \(b\ne0,1\), and has characteristic
zero.  For \(0\le n<S\), define

\[
 \phi_n:P\longrightarrow R[s]/(s^T),\qquad
 F\longmapsto F(b^ne^s,\Theta^ne^{\alpha s})\pmod {s^T}.     \tag{1.2}
\]

Then

\[
 \phi_n(F)=\sum_{t=0}^{T-1}\frac{D^tF(b^n,\Theta^n)}{t!}s^t.
                                                                    \tag{1.3}
\]

Hence, for

\[
 F(X,Y)=\sum_{0\le i,j<r}c_{ij}X^iY^j,                      \tag{1.4}
\]

the old Hermite matrix equation \(Ac=0\) is exactly

\[
 F\in I\cap V_r,qquad
 I=\bigcap_{n=0}^{S-1}I_n,quad I_n=\ker\phi_n,quad
 V_r=\operatorname{span}_R\{X^iY^j:0\le i,j<r\}.            \tag{1.5}
\]

This is an equality of polynomial modules over \(R\), not merely equality
after evaluation at the selected value of \(\Theta\).

## 2. Each local jet ideal is an explicit complete intersection

Put \(a_n=b^n\), \(Z_n=X/a_n-1\), and

\[
 B_{n,T}(X)=\sum_{k=0}^{T-1}\binom\alpha k Z_n^k.             \tag{2.1}
\]

Then

\[
 \boxed{
 I_n=\bigl((X-a_n)^T,\;Y-\Theta^nB_{n,T}(X)\bigr).}          \tag{2.2}
\]

Indeed, under \(\phi_n\), \(Z_n\mapsto e^s-1\), so the truncated binomial
theorem gives

\[
 B_{n,T}(a_ne^s)\equiv e^{\alpha s}\pmod {s^T}.              \tag{2.3}
\]

The right side of (2.2) is therefore contained in \(I_n\).  Its quotient has
basis

\[
 1,(X-a_n),\ldots,(X-a_n)^{T-1}                              \tag{2.4}
\]

and rank \(T\) over \(R\).  The map induced by \(\phi_n\) is an isomorphism,
because \(e^s-1\) has invertible linear coefficient and hence generates
\(R[s]/(s^T)\).  This proves (2.2) and

\[
 P/I_n\simeq R[s]/(s^T).                                    \tag{2.5}
\]

## 3. Chinese remainder gives a two-generator global ideal

For \(n\ne m\), the constants \(a_n-a_m\) are units in \(K\), so
\(I_n+I_m=P\).  Consequently

\[
 P/I\simeq\bigoplus_{n=0}^{S-1}R[s]/(s^T),                  \tag{3.1}
\]

a free \(R\)-module of rank

\[
 N=ST.                                                        \tag{3.2}
\]

Let

\[
 P_T(X)=\prod_{n=0}^{S-1}(X-a_n)^T.                          \tag{3.3}
\]

There is a unique polynomial \(H_T(X)\in R[X]\), \(\deg_XH_T<N\), such
that

\[
 H_T(X)\equiv\Theta^nB_{n,T}(X)\pmod{(X-a_n)^T}
 \quad(0\le n<S).                                            \tag{3.4}
\]

The local descriptions (2.2) and CRT now give the exact global normal form

\[
 \boxed{I=(P_T(X),\;Y-H_T(X)).}                              \tag{3.5}
\]

Thus

\[
 P/I\simeq R[X]/(P_T),                                      \tag{3.6}
\]

with the one-variable staircase \(1,X,\ldots,X^{N-1}\).

For fixed \(S,b,\alpha\), standard confluent Newton interpolation gives

\[
 \deg_XH_T<N,qquad \deg_\Theta H_T\le S-1,qquad
 h(H_T)=O_{S,b,\alpha}(T\log(T+2)).                          \tag{3.7}
\]

One way to see the height bound is to use the fixed-node Hermite idempotents:
their factors are powers of fixed linear polynomials, while derivatives and
the change between \(s^t\) and \((X-a_n)^t\) contribute binomial and Stirling
coefficients of logarithmic size \(O(T\log T)\).  This is an individual-entry
bound; the much larger determinant of the full confluent evaluation matrix
must not be charged to every entry.

## 4. The balanced box is an approximant module

Write every \(F\in V_r\) uniquely as

\[
 F(X,Y)=\sum_{j=0}^{r-1}f_j(X)Y^j,qquad\deg f_j<r.           \tag{4.1}
\]

Using (3.5),

\[
 F\in I
 \quad\Longleftrightarrow\quad
 \sum_{j=0}^{r-1}f_j(X)H_T(X)^j\equiv0\pmod {P_T(X)}.        \tag{4.2}
\]

Therefore the full polynomial approximant module is

\[
 {\cal M}_T=\left\{
 (f_0,\ldots,f_{r-1})\in R[X]^r:
 \sum_jf_jH_T^j\equiv0\pmod {P_T}
 \right\},                                                   \tag{4.3}
\]

and the economical-box kernel is exactly

\[
 \boxed{\ker A={\cal M}_T\cap R[X]_{<r}^{\,r}.}           \tag{4.4}
\]

This is a simultaneous Hermite--Pade, or order-basis, problem for
\((1,H_T,\ldots,H_T^{r-1})\) modulo \(P_T\).  Popov/minimal-approximant
language is therefore appropriate, but it does not by itself prove the
required arithmetic height estimate.

## 5. Saturation and the exact staircase-conversion obstruction

The restricted map

\[
 \Psi_r:V_r\longrightarrow R[X]/(P_T),qquad
 F\longmapsto F(X,H_T(X))\pmod {P_T}                         \tag{5.1}
\]

has matrix equal to the old Hermite matrix after an invertible target-basis
change over \(K\): the target changes from the monomial CRT staircase to the
local divided jets.  In particular, its kernel is (4.4).

The kernel is saturated over \(R\) without any determinant estimate:

\[
 V_r/\ker\Psi_r\simeq\operatorname{im}\Psi_r
 \subset R[X]/(P_T),                                        \tag{5.2}
\]

and a submodule of a free module over the PID \(R\) is torsion-free.

However, a polynomial right inverse

\[
 R[X]/(P_T)\longrightarrow V_r                              \tag{5.3}
\]

exists if and only if \(\Psi_r\) is surjective, equivalently if and only if
the maximal-minor determinantal divisor \(\Delta_N(A)\) is a unit.  Note 1707
shows that all its irreducible factors away from \(\Theta\) disappear in the
active-set range, but it can still be a power of \(\Theta\).

Thus CRT solves the long one-variable staircase cheaply, but conversion to
the balanced \(r\times r\) staircase has exactly the same Smith obstruction
identified in Notes 1707 and 1709.  The generators \(P_T\) and \(Y-H_T\)
have \(X\)-degrees \(N\) and \(N-1\), whereas the box permits degree only
\(r-1\) in each variable.  When \(r\asymp\sqrt N\), short box relations must
arise from cancellations among the powers
\(1,H_T,\ldots,H_T^{r-1}\), not from direct truncation of the two global
generators.

## 6. Height ledger and the remaining theorem

The CRT polynomial \(H_T\) itself has acceptable height (3.7).  A generic
construction of the powers \(H_T^j\pmod {P_T}\), however, permits the bound

\[
 h(H_T^j\bmod P_T)
 \le jh(H_T)+O(jN\log(N+2)),                                 \tag{6.1}
\]

which can charge the large input height \(r\) times.  Generic approximant-
basis and fraction-free algorithms faithfully reflect this possibility;
their degree optimality does not imply an additive arithmetic-height bound.

The useful Hermite-specific target is now precise:

> Construct a shifted Popov or border basis for \({\cal M}_T\) whose rows of
> component degree below \(r\) generate the saturated module (4.4), and a
> short residual certificate for the appended Ferrers row, with combined
> logarithmic height
> \[
> O\bigl(B+q^2\log(q+2)\bigr),                               \tag{6.2}
> \]
> while charging the height of \(H_T\) only once.

The orbit formula (3.4), not generic approximant-basis theory, must provide
that saving.  Possible mechanisms are a Newton basis simultaneously adapted
to the fixed centres \(b^n\), a displacement-rank recurrence for multiplication
by \(H_T\) modulo \(P_T\), or a fraction-free border basis whose exact
divisions remove the repeated Hermite content.

No such height theorem is proved here.  What is proved is the ideal/quotient
normal form, CRT freeness, saturation of the box kernel, and the exact
reduction of the short-basis problem to (4.3)--(4.4).

## 7. Checks

`tools/check-curvilinear-crt-approximant.py` verifies the local complete-
intersection ideals, constructs \(H_T\) by exact confluent interpolation,
checks the global two-generator ideal modulo every local power, and verifies
that the direct Euler-jet matrix and the approximant map have the same kernel
in a finite balanced box.  These checks audit the formulas; the general
statements follow from the proofs above.
