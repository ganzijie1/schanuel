# Note 1893. The compact pi lift has an exact linear denominator ledger

## 1. The scalar lift

Put

\[
 \phi_q(y)=\left({1-y^2\over2}\right)^q,
 \qquad
 \tau_q=4\int_0^1{\phi_q(y)\over1+y^2}\,dy .             \tag{1.1}
\]

This note determines the rational translate in \(\tau_q=\pi+r_q\), its
reduced denominator, and the exact denominator clearing needed by the
compact Laguerre matrix.  It does not claim that the resulting determinant
is small enough to prove an irrationality or algebraic-independence result.

Let

\[
 I_q=\int_0^1{(1-y^2)^q\over1+y^2}\,dy,
 \qquad
 J_m=\int_0^1(1-y^2)^m\,dy
      ={4^m(m!)^2\over(2m+1)!}.
\]

The identity \((1-y^2)^q=2(1-y^2)^{q-1}-(1-y^2)^{q-1}(1+y^2)\)
gives

\[
 I_q=2I_{q-1}-J_{q-1},\qquad I_0={\pi\over4}.
\]

Since \(\tau_q=2^{2-q}I_q\), induction gives the explicit formula

\[
 \boxed{\tau_q=\pi-R_q,\qquad
 R_q=\sum_{m=0}^{q-1}{2^{m+1}(m!)^2\over(2m+1)!}
     =\sum_{m=0}^{q-1}{2^{m+1}\over(2m+1){2m\choose m}}.} \tag{1.2}
\]

Thus \(r_q=-R_q\).  A second, finite-quotient form is useful for an
independent audit.  If

\[
 { (1-t)^q-2^q\over1+t}=\sum_{k=0}^{q-1}c_{q,k}t^k,
 \qquad
 c_{q,k}=(-1)^{k+1}\sum_{j=k+1}^q{q\choose j},
\]

then polynomial division in (1.1) yields

\[
 \boxed{r_q=2^{2-q}\sum_{k=0}^{q-1}{c_{q,k}\over2k+1}.}  \tag{1.3}
\]

## 2. Exact exponential size

After \(y=z/\sqrt q\),

\[
 \sqrt q I_q=\int_0^{\sqrt q}
 {\left(1-z^2/q\right)^q\over1+z^2/q}\,dz.
\]

The integrand, extended by zero, converges pointwise to \(e^{-z^2}\) and
is bounded by \(e^{-z^2}\).  Dominated convergence therefore proves

\[
 \boxed{\tau_q\sim 2^{1-q}\sqrt{\pi\over q}},\qquad
 -\log\tau_q=q\log2+{1\over2}\log q-\log(2\sqrt\pi)+o(1). \tag{2.1}
\]

This is genuine exponential smallness, but only for the scalar remainder
\(\pi-R_q\).

## 3. The reduced denominator

Write \(R_q=A_q/D_q\) in lowest terms, with \(D_q>0\), and set

\[
 L_q=\mathop{\rm lcm}(1,3,5,\ldots,2q-1).
\]

For an odd prime \(p\), the negative valuation of the \(m\)-th summand in
(1.2) is at most

\[
 \sum_{a\ge1}\left(
 \left\lfloor{2m+1\over p^a}\right\rfloor
 -2\left\lfloor{m\over p^a}\right\rfloor\right).
\]

Each parenthesis is zero or one, and it vanishes once \(p^a>2m+1\).
For \(p=2\), Legendre's formula says that the uncancelled power in
\((2m+1)!/(m!)^2\) is \(s_2(m)\), while the numerator supplies \(m+1\)
powers of two; hence there is no factor 2 in the reduced denominator.
Consequently every summand denominator divides \(L_q\), and

\[
 \boxed{D_q\mid L_q,\qquad
 \log D_q\le\log L_q=2q+o(q).}                         \tag{3.1}
\]

Here the last equality is the prime number theorem, since
\(\log L_q=\psi(2q-1)-\lfloor\log_2(2q-1)\rfloor\log2\).
There can be substantial cancellation in the sum, so equality with the
odd lcm, or a matching elementary lower bound, must not be assumed.

There is nevertheless a rigorous lower bound from any proved irrationality
measure.  If \(\mu(\pi)\le\mu_0\), then for every \(\epsilon>0\), eventually

\[
 |\pi-A_q/D_q|=\tau_q\ge D_q^{-(\mu_0+\epsilon)}.
\]

The denominators tend to infinity (otherwise a bounded-denominator
subsequence of \(R_q\) could not converge to the irrational number \(\pi\)).
Combining this inequality with (2.1) gives

\[
 \boxed{\liminf_{q\to\infty}{\log D_q\over q}
       \ge {\log2\over\mu_0}.}                         \tag{3.2}
\]

In particular, granting the September 2026 OpenAI preprint's theorem
\(\mu(\pi)=2\),

\[
 {\log2\over2}\le
 \liminf {\log D_q\over q}
 \le\limsup {\log D_q\over q}\le2.                   \tag{3.3}
\]

The dependence of the lower constant on that preprint is explicit; (1.2),
(2.1), and the upper bound (3.1) do not depend on it.

## 4. Exact clearing in the Laguerre basis

Let \(L_i\) be the ordinary Laguerre polynomials and

\[
 E_{ij}=e\int_0^1e^{-u}L_i(u)L_j(u)\,du,
 \qquad M_{n,q}=E_n+\tau_q I_n.                        \tag{4.1}
\]

Pass to the integral basis \(\ell_i=i!L_i\).  Its coefficients are
integers, and

\[
 e\int_0^1e^{-u}u^m\,du
 =e\,m!-m!\sum_{a=0}^m{1\over a!},
\]

whose second term is an integer.  Full Laguerre orthogonality then gives

\[
 \boxed{\widetilde M_{n,q}
 =\operatorname {diag}(i!)M_{n,q}\operatorname {diag}(i!)
 =(e+\pi+r_q)W_n-K_n,}                                \tag{4.2}
\]

where

\[
 W_n=\operatorname {diag}_{0\le i<n}(i!)^2,
 \qquad K_n\in M_n(\mathbb Z).
\]

Thus the least single scalar clearing every rational coefficient of the
matrix is exactly \(D_q\): the \((0,0)\) entry already contains the reduced
rational number \(r_q\).  More economically, the least positive multiplier
for row \(i\) is

\[
 d_i={D_q\over\gcd(D_q,(i!)^2)}.
\]

Therefore the exact minimal diagonal row-clearing cost is

\[
 \boxed{C_{n,q}=\prod_{i=0}^{n-1}{D_q\over\gcd(D_q,(i!)^2)},\qquad
 v_p(C_{n,q})=\sum_{i=0}^{n-1}\max\{0,v_p(D_q)-2v_p(i!)\}.} \tag{4.3}
\]

This replaces the crude cost \(D_q^n\).  Formula (4.3) is minimal among
diagonal row clearings, not a claim that every coefficient of the expanded
determinant has denominator exactly \(C_{n,q}\); determinant expansion can
have additional content cancellation.

## 5. Consequence for the route

The compact lift has the desired analytic slope \(q\log2\), and its scalar
denominator has only linear logarithmic cost.  Formula (4.2) is important:
the two periods do **not** remain independent.  They occur only through
\(s=e+\pi\).  If \(s=a/b\), multiplying row \(i\) by
\(bD_q/\gcd(D_q,(i!)^2)\) therefore turns the matrix into an integral
matrix.  Positivity also proves that its determinant is nonzero.

The remaining obstruction is analytic, not an arithmetic/nonvanishing
bridge.  One must prove

\[
 b^n C_{n,q}F_n\det(E_n+\tau_qI_n)<1,
 \qquad F_n=\prod_{i<n}(i!)^2,                           \tag{5.1}
\]

along an infinite sequence (or obtain a sharper determinant-content
normalization).  Direct finite scans show that the left-hand logarithmic
ledger without the fixed \(b^n\) term is positive for the tested
\(n\le30\) and \(q/n\le6\).  Thus the scalar compact lift is an exact
coefficient-matched integer construction, but its currently available
upper bound does not tend to zero.  The present calculation settles the
denominator ledger exactly; it does not prove the required smallness.

The companion checker `tools/check-note1893-compact-pi-lift.py` verifies
(1.2), (1.3), odd-lcm divisibility, the integral Laguerre decomposition,
and the minimal row factors by exact rational arithmetic.
