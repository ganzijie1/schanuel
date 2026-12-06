# Note 1896. The finite Cauchy lift has only lcm entry denominators

## 1. Exact entry denominators

Consider

\[
 \mathcal C_L(P,\psi_k)=
 \sum_{m=0}^{L-1}\Lambda(Px^m)
 \int_0^1y^m\psi_k(y)\,dy,
 \qquad
 \psi_k(y)=y^{b+k}(1-y)^q.                              \tag{1.1}
\]

For an integral polynomial (P), both endpoint forms
(A(Px^m)=Q_{Px^m}(1)) and (B(Px^m)=Q_{Px^m}(0)) are integers.  Hence

\[
 \Lambda(Px^m)=sA(Px^m)-B(Px^m)\in\mathbb Z[s].        \tag{1.2}
\]

All denominators in (1.1) therefore come from

\[
 h_{m,k}=\int_0^1y^{m+b+k}(1-y)^qdy
 ={(m+b+k)!q!\over(m+b+k+q+1)!}.                       \tag{1.3}
\]

Put (N=m+b+k+q+1).  Legendre's formula gives

\[
 v_p(\operatorname {den}h_{m,k})
 \le\sum_{a\ge1}\left(
 \left\lfloor{N\over p^a}\right\rfloor
 -\left\lfloor{m+b+k\over p^a}\right\rfloor
 -\left\lfloor{q\over p^a}\right\rfloor\right).
\]

Every summand is zero or one, so

\[
 \boxed{\operatorname {den}h_{m,k}\mid
 \operatorname {lcm}(1,2,\ldots,N).}                   \tag{1.4}
\]

Consequently every entry of an (n)-column lift with (m<L), (k<n)
is cleared by

\[
 \ell_D=\operatorname {lcm}(1,\ldots,D),\qquad
 D=L-1+b+n-1+q+1=L+b+n+q-1.                            \tag{1.5}
\]

This is an lcm cost, not a factorial cost.

## 2. The Pascal column filter

Apply the integral Pascal difference to the first (n) beta columns:

\[
 h'_{m,a}=\sum_{j=0}^a(-1)^j{a\choose j}h_{m,j}
 =B(m+b+1,q+a+1).                                      \tag{2.1}
\]

The column transformation is triangular with diagonal entries (pm1),
so it changes neither determinant nor integral content.  For distinct
Taylor indices (m_1<\cdots<m_n), elementary factorial alternation gives

\[
 \boxed{
 \det(h'_{m_i,a})_{i,,0\le a<n}
 =(-1)^{\binom n2}\Delta(m)
 {\prod_i(m_i+b)!\prod_{a=0}^{n-1}(q+a)!\over
  \prod_i(m_i+b+q+n)!}.}                               \tag{2.2}
\]

Thus the Catalan distinct-index factor survives exactly.  In particular,

\[
 v_p(\Delta(m))\ge\sum_{j=0}^{n-1}v_p(j!),             \tag{2.3}
\]

because the Vandermonde of any (n) distinct integers is divisible by
(prod_{j<n}j!).  At (p=2) the right side is
(n^2/2+O(n\log n)).

## 3. Why the Vandermonde alone does not give quadratic 2-content

After the uniform entry clearing (1.5), (2.2) has valuation

\[
\begin{aligned}
 v_p(\ell_D^n\det H'_M)
 ={}&n\lfloor\log_pD\rfloor+v_p(\Delta(m))\\
 &+\sum_i\bigl(v_p((m_i+b)!)-v_p((m_i+b+q+n)!)\bigr)\\
 &+\sum_{a=0}^{n-1}v_p((q+a)!).                        \tag{3.1}
\end{aligned}
\]

The positive quadratic term in (2.3) can be cancelled completely by the
factorial quotient.  This is not hypothetical: take

\[
 n=4,quad b=q=0,quad L=8,quad M=\{4,5,6,7\},quad
 D=11.
\]

Then

\[
 \boxed{v_2(\ell_{11}^4\det H'_M)=0.}                  \tag{3.2}
\]

Therefore the finite beta/Cauchy lift has no uniform positive, let alone
quadratic, (2)-adic content over all distinct Taylor-index allocations.
The Pascal filter preserves the Vandermonde but does not preserve the
Catalan conclusion by itself.  Any successful proof must obtain the missing
valuation from the row minors (det(\Lambda(P_r x^{m_i}))), or exclude the
low-valuation sets such as (3.2) by a genuine support theorem.

## 4. Determinant-level divided-power clearing is mandatory

Writing the lift matrix as (UH), Cauchy--Binet gives

\[
 \det(UH)=\sum_{|M|=n}\det U_{*,M}\det H_{M,*}.         \tag{4.1}
\]

Entrywise multiplication by (ell_D) is valid, but charges the coarse
factor (ell_D^n) to every summand and exposes no common quadratic
valuation, as (3.2) shows.  The factorials in (2.2) cancel only after the
distinct Taylor indices have been assembled into a determinant.  Hence an
arithmetic ledger must:

1. keep Taylor coefficients in divided-power coordinates;
2. form each Cauchy--Binet minor first;
3. reduce the exact determinant denominator in (2.2); and only then
4. compare its valuation with the matching row minor.

Clearing the beta entries and the endpoint rows independently loses exactly
the cross-cancellation on which a Catalan-style proof would depend.

## 5. Integer scaling of the actual Catalan rows

For the rows used here, no factor (2) is needed.  Although their Laurent
definition is (P_r=(R_r+R_r^*)/2), the two summands are not separately
integral polynomials to which a generic parity test should be applied.
The exact Chebyshev identity is instead

\[
 P_r=(1-t)^h t^{C-1}T_{|r-g|}(1/t)\in\mathbb Z[t],     \tag{5.1}
\]

and similarly

\[
 D_r=\operatorname {sgn}(r-g)(1-t)^h t^{C-1}
 U_{|r-g|-1}(1/t)\in\mathbb Z[t].                      \tag{5.2}
\]

The powers of (t) cancel all negative exponents, while the normalized
Chebyshev polynomials have integral coefficients.  Thus there is no hidden
linear (2^n) row-scaling cost.  The unresolved 2-adic issue is exactly the
valuation of the divided-power row minors needed to exclude the
zero-surplus beta allocation in (3.2).

The checker `tools/check-note1896-finite-cauchy-lift.py` verifies (1.4),
the Pascal identity, the alternant formula, the Vandermonde divisibility,
and the zero-valuation counterexample by exact rational arithmetic.
