# The true-log mixed-radix minor is a signed factorial-Schur value

## 1. Falling-factorial formula

Let

\[
 S_D=\{(i,j):i+j\leq D\},\qquad L=D+1,
 \qquad s(i,j)=iL+j,                                  \tag{1.1}
\]

and order both copies of `S_D` by increasing mixed-radix degree.  Put

\[
 A_{(i,j),(p,q)}=[t^{iL+j}](\log(1+t))^p(1+t)^q.      \tag{1.2}
\]

Since

\[
 (1+t)^x=\sum_{s\geq0}{(x)_{\underline s}\over s!}t^s,
\]

differentiation in `x` gives the exact entry formula

\[
 \boxed{A_{(i,j),(p,q)}={1\over s(i,j)!}
  \left({d\over dx}\right)^p(x)_{\underline{s(i,j)}}\bigg|_{x=q}.}  \tag{1.3}
\]

Equivalently, using the signed Stirling numbers of the first kind,

\[
 A_{(i,j),(p,q)}={p!\over s!}
  \sum_{r=p}^{s}{s\brack r} {r\choose p}q^{r-p}.      \tag{1.4}
\]

This turns the endpoint problem into a confluent alternant at the integer
nodes `q=0,...,D`, with multiplicities

\[
                              m_q=D-q+1.              \tag{1.5}
\]

## 2. Exact determinant factorization

Write the selected degrees increasingly as

\[
                         0\leq k_1<\cdots<k_N,qquad
 N={D+2\choose2}.                                    \tag{2.1}
\]

They define the partition

\[
 \lambda_r=k_{N+1-r}-(N-r).                          \tag{2.2}
\]

For the triangle it has the explicit shape

\[
 \lambda=\bigl({D\choose2}^{,1},{D-1\choose2}^{,2},
       \ldots,{2\choose2}^{,D-1}\bigr),qquad
 |\lambda|={D+2\choose4}.                            \tag{2.3}
\]

Let `X_D` be the multiset

\[
 X_D=(0^{D+1},1^D,2^{D-1},\ldots,D^1),               \tag{2.4}
\]

and use the factorial powers `(x|a)^k=(x)_{underline k}` with
`a_r=r-1`.  The generalized confluent-alternant identity gives

\[
 \det\left[\partial_x^p(x)_{\underline{k_r}}|_{x=q}\right]
 =(-1)^{\nu_D}V_D,s_\lambda(X_D|a),                 \tag{2.5}
\]

where the sign changing node-major derivative order into mixed-radix
column order is

\[
 \nu_D={D(D+1)^2(D+2)\over12},                       \tag{2.6}
\]

and

\[
 V_D=\left(\prod_{q=0}^D\prod_{p=0}^{m_q-1}p!\right)
       \left(\prod_{0\leq q<r\leq D}(r-q)^{m_qm_r}\right).          \tag{2.7}
\]

Define the signed specialization

\[
             s_\lambda(X_D|a)=(-1)^{|\lambda|}\Psi_D,
             \qquad \Psi_D\in\mathbb Z.               \tag{2.8}
\]

Note 1432 proves

\[
                              \Psi_D>0                 \tag{2.8a}
\]

for every `D`.  Its column-crossing argument uses the standard
factorial-Schur tableau formula.  Down each tableau column the integer
factor starts nonpositive and can rise by at most one; a nonzero summand
therefore has one negative factor per box.  The explicit tableau
`T_0(i,j)=i+j+D` has no zero factor, proving strict positivity rather than
only common sign.

Combining (1.3)--(2.8), with

\[
 K_D=\prod_{(i,j)\in S_D}(i(D+1)+j)!,                 \tag{2.9}
\]

gives the exact endpoint factorization

\[
 \boxed{\det A_D=(-1)^{\nu_D+{D+2\choose4}}
                    {V_D\Psi_D\over K_D}.}            \tag{2.10}
\]

In particular, the true-log endpoint minor is nonzero for every `D`, with
the displayed explicit sign.
The first residual factors are

\[
 \Psi_1=1,qquad \Psi_2=11,qquad
 \Psi_3=2030316=12\cdot169193.                        \tag{2.11}
\]

The primes `11`, `71` and `2383` already show that `Psi_D` is not a
missing elementary hook-factor product.  Formula (2.10), rather than a
pure factorial product, is the natural exact answer.

## 3. Exact p-adic denominator ledger

For every prime `ell`, (2.10) gives

\[
 v_\ell(\det A_D)=v_\ell(V_D)+v_\ell(\Psi_D)-v_\ell(K_D),            \tag{3.1}
\]

and hence the reduced denominator is exactly

\[
 \boxed{\log\operatorname{den}(det A_D)=
   \sum_\ell\bigl[v_\ell(K_D)-v_\ell(V_D)-v_\ell(\Psi_D)\bigr]_+
                 \log\ell.}                         \tag{3.2}
\]

This separates the explicit part from the genuinely new arithmetic
quantity `Psi_D`.  Legendre's formula applies directly to `K_D` and the
factorials in `V_D`; the cross-node contribution is

\[
 \sum_{0\leq q<r\leq D}m_qm_r v_\ell(r-q).           \tag{3.3}
\]

Thus no heuristic cancellation is hidden in the ledger.

## 4. Does the cost return to quartic-logarithmic size?

Stirling summation over the triangle gives

\[
                         \log K_D={1\over3}D^4\log D+O(D^4).          \tag{4.1}
\]

The cross-node part of (2.7) gives the leading term

\[
                         \log V_D={1\over8}D^4\log D+O(D^4);          \tag{4.2}
\]

the within-node derivative factorials are only `O(D^3 log D)`.  The
Legendre formula also gives `V_D|K_D` (group the contribution of each
difference `r-q` prime by prime).  Hence the explicitly certified clearing
cost after the confluent Vandermonde factor
is therefore

\[
 \log(K_D/V_D)={5\over24}D^4\log D+O(D^4),            \tag{4.3}
\]

with the equivalent prime-by-prime interpretation from (3.2).  In
particular the safe endpoint arithmetic estimate has returned to
`Theta(D^4 log D)`, despite endpoint nonvanishing.

The positive integer `Psi_D` can cancel further factors of `K_D/V_D`.
No uniform estimate strong enough to remove a full power of `D` follows
from factorial-Schur positivity alone.  Proving, for example, a
`O(D^3 log D)` reduced denominator would require a new lower bound for
`v_ell(Psi_D)` simultaneously for almost all relevant primes.  The exact
formula (3.2) identifies that as the remaining p-adic problem.

Thus Notes 1430 and 1432 give an all-`D` endpoint nonvanishing theorem.
The displayed safe ledger still does not retain the cubic-logarithmic
advantage of Note 1425.

## 5. Verification

`tools/check-true-log-mixed-radix-endpoint.py` verifies the derivative and
signed-Stirling formulas, the partition and permutation exponents, the
factorization through `D=6` over the integers, modular nonvanishing and the
proved sign through `D=12`, the exact p-adic ledger, and the leading
constants in (4.1)--(4.3).  The all-`D` sign proof is Note 1432, not the
finite checker.
