# The Vandermonde bound is not a formal companion-ring theorem

## Claim tested

Let

\[
 f(T)=\prod_{i=1}^M(T-x_i),\qquad
 g(T)=\prod_{j=1}^M(1-y_jT),\qquad A=g(C_f),
\]

and write the Smith factors of the nonsingular integer matrix (A) as
(d_1\mid\cdots\mid d_M).  The attractive numerical guess

\[
 d_1\cdots d_{M-2}
 \leq \min\{|V(x)|,|V(y)|\}
\tag{2377.1}
\]

is false, as is either one-sided version for arbitrary split integer nodes.

## Small counterexamples

For

\[
 x=(2,3,4,5),\qquad y=(101,201,301,401),
\]

one obtains (d_1d_2=21>12=|V(x)|).  Thus the (x)-side bound fails.

More decisively, take (M=3), (p=101),

\[
 y=(1,2,3),\qquad x=(102,51,34).
\]

Then (x_i y_i\equiv1\pmod {101}), and the split polynomials satisfy
(g(T)\equiv -6f(T)\pmod {101}).  Consequently every entry of
(g(C_f)) is divisible by (101).  Direct Smith reduction gives

\[
 \operatorname{SNF}(g(C_f))
  =\operatorname{diag}(101,505,21015976858800),
\]

whereas (|V(y)|=2).  Hence the (y)-side bound also fails.

The mechanism is general: for distinct nonzero (y_i\pmod p), choose
integer (x_i\equiv y_i^{-1}\pmod p).  Equal-degree splitting then makes
(g) a scalar multiple of (f) modulo (p), forcing a common (p)-factor
into all entries of (g(C_f)), independently of the Archimedean size of
(V(y)).

## What survives for the (2^m,3^n) module

The experiments for

\[
 x_i=2^i,\qquad y_j=3^j
\]

still satisfy the much stronger numerical inequality
(d_1\cdots d_{M-2}<|V(x)|) through the checked range.  But this can no
longer be promoted by formal companion-ring algebra alone.  Any proof must
use the incompatibility of the simultaneous congruences

\[
 2^i3^j\equiv1\pmod {p^k}
\]

across many rows and columns; equivalently, it must use the multiplicative
independence of (2) and (3).

In the integral Newton basis

\[
 N_r(T)=\prod_{i=1}^{r}(T-2^i),
\]

the identity (TN_r=N_{r+1}+2^{r+1}N_r) makes every linear factor
(1-3^jT) bidiagonal:

\[
 (1-3^jT)N_r
 =(1-2^{r+1}3^j)N_r-3^jN_{r+1}.
\tag{2377.2}
\]

Thus the remaining arithmetic problem is not an opaque Smith-form problem:
it is a product of explicit commuting bidiagonal resonance operators.  The
next admissible target is a quantitative theorem saying that triple-and-higher
overlap in this particular product has cubic logarithmic mass strictly below
((\log6)/3).  A generic Vandermonde lemma cannot supply that theorem.

## Status

This note is a no-go result and a reduction, not the missing arithmetic
estimate.  It prevents the route from silently replacing multiplicative
independence by a false universal determinant inequality.
