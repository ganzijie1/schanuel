# Redundant Chebyshev differences create an exact endpoint zero with a unit period border

Note 2299 reduces the signed two-sheet `e+pi` core to the difference kernel
`T_{r-k}(1/x)`.  This note installs the redundant-column step of the
Catalan machine and computes exactly what it buys.

## 1. Exact order of the filtered endpoint zero

For integers `a` and `q >= 1`, put
\[
 F_{a,q}(u)=\sum_{j=0}^q(-1)^j{q\choose j}T_{a-j}(u),
 \qquad T_{-d}=T_d.                                      \tag{1}
\]
Write `u=cosh t`.  Since
\[
 T_{a-j}(\cosh t)=\sum_{s\geq0}{(a-j)^{2s}t^{2s}\over(2s)!},
\]
the `q`-th finite difference kills every power of `j` below `q`.  Therefore
\[
 \boxed{(u-1)^{\lceil q/2\rceil}\mid F_{a,q}(u).}        \tag{2}
\]
The order is exact for every integer `a`.  If `ell=ceil(q/2)`, then
\[
 \left.{F_{a,q}(u)\over(u-1)^\ell}\right|_{u=1}
 =\begin{cases}
 2^\ell,&q=2\ell,\\
 2^{\ell-1}(2a-q),&q=2\ell-1.
 \end{cases}                                             \tag{3}
\]
In the odd case `2a-q` cannot vanish because it is odd.

Equivalently, in the Laurent parameter `u=(w+w^{-1})/2`,
\[
 F_{a,q}(u)=\frac12\left(
 w^a(1-w^{-1})^q+w^{-a}(1-w)^q\right).                  \tag{4}
\]
Thus this finite difference is the algebraic version of the requested
multilevel theta lift: it forces `q` zeros before the involution quotient,
or exactly `ceil(q/2)` zeros after passing to `u`.

Substitution `u=1/x` in Note 2299 turns (2) into an additional factor
\[
 (1-x)^{\lceil q/2\rceil}x^{-\lceil q/2\rceil}          \tag{5}
\]
in every filtered rational core entry.  The existing power of `x` in the
Catalan envelope absorbs the denominator.

## 2. The period border survives with unit coefficient

Use `n+q` raw columns and filter column `k` by the coefficients in (1).
If the raw rank-one period label is chosen as
\[
 \beta_k={k\choose q},
\]
then
\[
 \boxed{
 \sum_{j=0}^q(-1)^j{q\choose j}\beta_{k+j}=(-1)^q.}    \tag{6}
\]
Hence the filtered `e+pi` coefficient is still the rank-one outer product
`(-1)^q alpha 1^t`, with no scalar denominator and no loss of rank.
This is the key compatibility absent from a constant boundary label, which
the same difference would annihilate.

## 3. The free column operator is saturated

Let `C_{n,q}` be the `(n+q) by n` convolution matrix whose column `k` has
the coefficients `(-1)^j binom(q,j)` in rows `k,...,k+q`.  Its first `n`
rows form a unit triangular matrix.  Therefore
\[
 \gcd\{\text{maximal minors of }C_{n,q}\}=1.            \tag{7}
\]
The column lift itself creates no Smith denominator or common content.
As in Note 2253, this statement does **not** make the endpoint gain free:
the evaluated rational moment lattice can still repay it at finite places.

## 4. Exact remaining ledger

Combining Notes 2299 and 2300 now fixes all formal choices:

1. the two-sheet polarization gives the signed difference kernel;
2. `q` redundant columns give the exact endpoint order (2);
3. the binomial labels (6) preserve a unit rank-one period border;
4. the convolution lattice is saturated by (7).

What remains is no longer a kernel-identity problem.  It is the all-place
ledger for the *evaluated filtered moments*: determine their prime-block
Smith valuations, prove cofinal nonvanishing, and compare them with the
weighted endpoint energy from (5).  A negative result there would exclude
this precise packet; a positive net constant would give an actual
irrationality criterion for `e+pi`.

Checker: `tools/check-note2300-redundant-chebyshev-difference.py`.
