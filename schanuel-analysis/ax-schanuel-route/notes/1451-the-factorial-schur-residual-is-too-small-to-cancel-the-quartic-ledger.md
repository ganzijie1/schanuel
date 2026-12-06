# The factorial-Schur residual is too small to cancel the quartic ledger

## 1. The size bound

Keep the notation of Notes 1430--1433.  Thus

\[
 N={D+2\choose2},\qquad |\lambda|={D+2\choose4},\qquad
 \lambda_1={D\choose2},
\]

and

\[
 \Psi_D=(-1)^{|\lambda|}s_\lambda(X_D\mid a)>0,
 \qquad a_r=r-1.
\]

The factorial-Schur tableau formula from Note 1432 writes every summand as

\[
 \prod_{(i,j)\in\lambda}
 \bigl(x_{T(i,j)}-(T(i,j)+j-i-1)\bigr).              \tag{1.1}
\]

Here `1 <= T(i,j) <= N`, `0 <= x_r <= D`, and
`j-i <= lambda_1-1`.  Consequently every factor in absolute value is at
most

\[
 D+N+\lambda_1=(D+1)^2.                              \tag{1.2}
\]

The number of semistandard tableaux is at most the number of all fillings,
namely `N^|lambda|`.  Since all nonzero summands have one sign, the triangle
inequality (or directly Note 1432's sign theorem) gives the completely
uniform estimate

\[
 \boxed{
  0<\Psi_D\leq\bigl(N(D+1)^2\bigr)^{|\lambda|}.}       \tag{1.3}
\]

As `N=Theta(D^2)` and `|lambda|=D^4/24+O(D^3)`, this implies

\[
 \boxed{
  \log\Psi_D\leq {1\over6}D^4\log D+O(D^4).}         \tag{1.4}
\]

No prime-by-prime information is used in this estimate.

## 2. The reduced denominator remains quartic

Recall

\[
 Q_D={K_D\over V_D},\qquad
 B_D={Q_D\over\gcd(Q_D,\Psi_D)},
\]

and Note 1430 proves

\[
 \log Q_D={5\over24}D^4\log D+O(D^4).                \tag{2.1}
\]

The elementary inequality `gcd(Q_D,Psi_D) <= Psi_D`, together with (1.4),
now gives

\[
 \begin{aligned}
 \log B_D
 &=\log Q_D-\log\gcd(Q_D,\Psi_D)\\
 &\geq \log Q_D-\log\Psi_D\\
 &\geq \boxed{{1\over24}D^4\log D-O(D^4)}.           \tag{2.2}
 \end{aligned}
\]

In particular

\[
 \boxed{\log B_D\ne O(D^3\log D).}                   \tag{2.3}
\]

This is an asymptotic theorem, not an extrapolation from the computations
through `D=8`.  It proves that the target (1.4) of Note 1433 is impossible:
even the unrealistically favorable assumption that every prime factor of
`Psi_D` cancels `Q_D` leaves a positive quartic-logarithmic denominator.

## 3. Consequences for the theta/Yoneda interface

Note 1447's integral remainder matrix `C_D`, with
`|det C_D|=Psi_D`, remains the correct object for studying the actual Smith
layers.  But no chain map whose only effect is divisibility of `det C_D`
can repair the mixed-radix endpoint ledger, because (2.2) is independent of
how those divisors are distributed among primes.

Likewise, a triangular Yoneda attachment preserves determinants, and a
bordered attachment which merely replaces `Psi_D` by a divisor of it cannot
cross (2.2).  A surviving construction must change the analytic/arithmetic
determinant line itself: for example by a genuinely norm-contracting
nonsplit extension, a different endpoint minor with a smaller factorial
charge, or a criterion consuming transverse principal parts without first
scalarizing through this mixed-radix determinant.

Thus the exact endpoint nonvanishing theorem of Notes 1430 and 1432 remains
valid, but the proposed route from its residual factorial-Schur integer to a
cubic-logarithmic denominator is now closed.

`tools/check-factorial-schur-size-barrier.py` verifies the exact shape
identities, the factor bound (1.2), and the leading-coefficient subtraction
`5/24-1/6=1/24`.
