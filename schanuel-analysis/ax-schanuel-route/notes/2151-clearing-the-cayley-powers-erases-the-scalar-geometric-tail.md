# Note 2151. Clearing the Cayley powers erases the scalar geometric tail

## 1. Exact rational denominator

Let \(x=a/c\in(-1,1)\) be reduced and put
\[
R_N(x)=2\sum_{k=0}^{N-1}{x^{2k+1}\over2k+1},qquad
L_N=\operatorname{lcm}(1,3,\ldots,2N-1).              \tag{1.1}
\]
Then
\[
\boxed{c^{2N-1}L_NR_N(a/c)\in\mathbf Z.}              \tag{1.2}
\]
The analytic remainder from Note 2150 satisfies
\[
|2\operatorname{artanh}(a/c)-R_N(a/c)|
\le {2|a|^{2N+1}\over(2N+1)c^{2N+1}(1-a^2/c^2)}.     \tag{1.3}
\]
After the natural clearing in (1.2),
\[
\boxed{
c^{2N-1}L_N|\text{remainder}|
\le {2L_N|a|^{2N+1}\over
(2N+1)c^2(1-a^2/c^2)}.}                               \tag{1.4}
\]

For the most favorable adjacent-ratio case \(|a|=1\), the geometric
factor \(c^{-2N}\) has disappeared, while \(L_N\) grows exponentially.
Thus a single Cayley truncation cannot yield a product-formula
contradiction merely by making the ratio close to one.

## 2. Examples

For \(b=2\), \(x=(b-1)/(b+1)=1/3\).  The analytic tail has rate
\(3^{-2N}\), but clearing \(3^{2N-1}\) leaves essentially \(L_N\).
For \(b=3\), \(x=1/2\), the same cancellation occurs with \(2^{2N-1}\).

Splitting \(\log b\) into a telescoping sum of logarithms of ratios close
to one does not change this scalar conclusion: the smaller Cayley radius
is paid by the larger denominator power.

## 3. What the resolvent bridge still accomplishes

Notes 2149--2150 remain useful because they realize the true Weyl
derivative without inserting logarithms into the arithmetic entries and
give an explicit tail.  What is missing is **collective denominator
recovery**.

The only live implementation is determinant-level:

1. use many Cayley-resolvent columns with shared odd-lcm and
   \((E_i+I)\)-denominators;
2. prove a common content/Smith divisor across the Ferrers packet, rather
   than clearing every column independently;
3. retain the signed analytic cancellation through an Andreief or
   Cauchy--Binet representation;
4. combine that extra local factor with the already proved labelled
   collision of arXiv:2611.39117.

This is precisely where the Catalan determinant machine is relevant.  The
resolvent identity supplies the correct mixed kernel; the remaining theorem
is a collective finite-place divisor, not another scalar approximation.

Run `python tools/check-note2151-cayley-denominator-ledger.py`.

