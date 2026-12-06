# Note 1668. The first q-Hermite residual is a Dirichlet average, not yet a selected-place measure

## 1. The exact confluent Genocchi--Hermite formula

Keep the notation of Note 1665. Thus \(b>1\), \(\alpha\in\mathbf R\setminus
\mathbf Z\), \(x_m=b^m\), and
\[
D_n=[x_1^T,\ldots,x_n^{T+1},\ldots,x_S^T]X^\alpha.
\]
Put \(N=ST\), and let
\[
m_m=T+\mathbf 1_{m=n},\qquad \sum_{m=1}^S m_m=N+1.
\]
The Genocchi--Hermite formula, followed by collapsing the repeated simplex
coordinates, gives the exact identity
\[
\begin{split}
D_n={}&(\alpha)_{\underline N}
 \int_{\substack{u_m\ge0\\\sum u_m=1}}
 \left(\sum_{m=1}^S u_mx_m\right)^{\alpha-N}
 \prod_{m=1}^S {u_m^{m_m-1}\over(m_m-1)!}\,du_1\cdots du_{S-1} \\[2mm]
={}&{(\alpha)_{\underline N}\over N!}
 \mathbf E\left(\sum_{m=1}^S U_m b^m\right)^{\alpha-N},                 \tag{1.1}
\end{split}
\]
where \(U=(U_1,\ldots,U_S)\) has the Dirichlet distribution with parameters
\((m_1,\ldots,m_S)\). The normalization is important: the unnormalized
simplex weight in the first line has mass \(1/N!\), not one.

For completeness, (1.1) follows first for distinct arguments from
\[
[y_0,\ldots,y_N]f
=\int_{\Delta_N}f^{(N)}\!\left(\sum_{r=0}^Nv_ry_r\right),dv,
\]
and then by continuity as arguments coalesce. The fibre of
\((v_r)\mapsto(u_m)\), where \(u_m\) sums the \(m_m\) coordinates attached
to \(x_m\), has volume
\(\prod_m u_m^{m_m-1}/(m_m-1)!\). This also supplies a direct proof of the
confluent formula without a mean-value choice depending on \(n\).

## 2. Sign and sharp elementary real-place bounds

Assume \(N>\alpha\). The random convex combination in (1.1) lies in
\([b,b^S]\), and its exponent \(\alpha-N\) is negative. Hence
\[
b^{S(\alpha-N)}\le
\mathbf E\left(\sum_mU_mb^m\right)^{\alpha-N}
\le b^{\alpha-N}.                                                       \tag{2.1}
\]
In particular
\[
\operatorname{sgn}D_n=\operatorname{sgn}(\alpha)_{\underline N},         \tag{2.2}
\]
independently of \(n\). Reflection and Stirling give, for fixed
nonintegral \(\alpha\),
\[
{\left|(\alpha)_{\underline N}\right|\over N!}
={\Gamma(N-\alpha)\over |\Gamma(-\alpha)|\Gamma(N+1)}
\asymp_\alpha N^{-\alpha-1}.                                           \tag{2.3}
\]
Combining (2.1)--(2.3), there are positive constants depending only on
\(\alpha\) such that
\[
c_\alpha N^{-\alpha-1}b^{-S(N-\alpha)}
\le |D_n|\le
C_\alpha N^{-\alpha-1}b^{-(N-\alpha)}.                                 \tag{2.4}
\]
Consequently
\[
-\log|D_n|\le S(N-\alpha)\log b+O_\alpha(\log(N+2))
=O_{b,\alpha}\!\left(S^2T+\log(ST+2)\right).                           \tag{2.5}
\]

This identifies the parameter dependence more precisely than the phrase
"linear versus quadratic in \(ST\)". If \(S\) is fixed, (2.5) is
\(O_{S,b,\alpha}(T)\), stronger than \(O(ST\log T)\). If \(S=T=r\), it is
\(O(r^3)=O(N^{3/2})\), intermediate between \(O(N\log N)\) and
\(O(N^2\log N)\). In the extreme \(T=1\), it can be \(O(S^2)=O(N^2)\).
Thus a bound stated only in terms of \(N=ST\) hides the orbit diameter,
which is the factor \(S\log b\).

The same conclusion applies to the first surviving Euler jet
\[
F_{S,T}^{(T)}(n\log b)
=T!\bigl(x_nA'_S(x_n)\bigr)^T D_n.                                     \tag{2.6}
\]
All factors other than \(D_n\) are explicit collision products. Their
logarithms have size \(O_b(TS^2+T\log T)\), so (2.6) has no hidden
\(O((ST)^2\log T)\) loss. This is a useful positive result for one
uncancelled interpolation error.

## 3. Why this is not a complex selected-place Liouville theorem

Formula (1.1) uses three ordered-real facts simultaneously: \(b^m>0\),
\(\alpha\in\mathbf R\), and the positive branch of \(X^\alpha\). It proves
a sign and a lower bound at this one real evaluation. It is not invariant
under a complex embedding or under replacing the value
\(\theta=b^\alpha\) by an arbitrary complex specialization.

Indeed \(D_n\), written by Hermite interpolation, is a polynomial
in \(\theta\) with algebraic coefficients (and degree at most \(S\)); it is
not an algebraic number to which the ordinary product formula can be
applied. At another complex specialization the summands have phases,
the positive Dirichlet integral disappears, and zeros of the residual
rational function permit arbitrarily strong cancellation near them.
Coefficient height controls the rational function, but by itself does not
control its value at the chosen transcendental complex point.

There are therefore two distinct statements which must not be conflated:

1. At the distinguished positive-real orbit, every individual first
   residual \(D_n\) has the same sign and obeys (2.4).
2. A general kernel vector produces linear combinations or determinants
   of several residuals. Same-sign individual entries do not imply that
   their signed cofactors have one sign, and no representation of the
   primitive mixed residual as one positive Dirichlet integral is known.

The second statement is exactly where Note 1664's total positivity and
Note 1663's selected-place problem meet. Total positivity controls a
complete ordered minor before arbitrary kernel cancellation; (1.1)
controls one Schur-complement entry. To obtain the needed estimate
\[
-\log|G(\theta)|\le C\bigl(B+q^2\log(q+2)\bigr)+O_S(s),                  \tag{3.1}
\]
one still has to prove that the actual primitive numerator \(G\) is a
single same-sign minor or admits a sign-coherent integral after universal
Vandermonde content is removed. Formula (1.1) does not establish that.

## 4. Consequence for the proof program

The first q-Hermite residual is better behaved than a generic algebraic
power value: for fixed \(S\), its real-place logarithmic cost is linear in
the multiplicity. Thus the \(T^2\log T\) obstruction does **not** occur at
the first uncancelled jet. It first reappears when one asks for the
positive-dimensional kernel needed to create analytic surplus and then
forms mixed cofactors.

This narrows the next target to a precise sign-coherence question: express
the first mixed cancellation determinant as an Andreief/Dirichlet integral
whose integrand has fixed sign after primitive content is divided out. A
proof would transfer the linear fixed-\(S\) estimate of (2.5) to the actual
auxiliary numerator. Without that extra identity, Note 1668 improves the
local ledger but does not prove the anchored Gel'fond statement or
Schanuel's conjecture.

`tools/check-q-hermite-dirichlet-residual.py` checks the simplex
normalization, two polynomial moments, the \(S=2,T=1\) residual, numerical
Genocchi--Hermite identities, the gamma quotient, and the scale ledger.
