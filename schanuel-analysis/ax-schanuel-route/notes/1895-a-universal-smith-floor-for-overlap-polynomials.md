# Note 1895. A universal Smith floor for overlap polynomials

## 1. Coefficients before taking content

Let (I,J) be increasing sets of (n) nonnegative integers and put

\[
 A_{ij}=A(\ell_i\ell_j),\qquad
 B_{ij}=(i!)^2\delta_{ij},\qquad i\in I, j\in J.
\]

Write (O=I\cap J=\{o_1<\cdots<o_r\}), (d_a=(a!)^2), and

\[
 P_{I,J}(s)=s^{-(n-r)}\det(sA_{I,J}-B_{I,J})
            =\sum_{k=0}^r p_{r-k}s^{r-k}.              \tag{1.1}
\]

Laplace expansion in the (B)-entries gives the exact structural formula

\[
 p_{r-k}=\sum_{\substack{S\subset O\\|S|=k}}
 \epsilon(I,J,S)\left(\prod_{a\in S}d_a\right)
 \det A_{I\setminus S,J\setminus S},                  \tag{1.2}
\]

where every \(\epsilon(I,J,S)\) is a sign.  This formula applies to
consecutive, two-block, and arbitrary Ferrers index sets.  It is the right
starting point for content: the rational spectral matrix of Note 1892 has
already cancelled the integral factors visible in (1.2).

## 2. Determinantal divisors of the translated endpoint

Let (C) be the integral lower-unitriangular Laguerre translation matrix
and (D=\operatorname {diag}(d_0,d_1,\ldots)).  Note 1892 proves

\[
 A=CDC^t.                                               \tag{2.1}
\]

For every pair of (m)-element row and column sets, Cauchy--Binet writes
the corresponding (A)-minor as a sum of terms

\[
 \det C_{R,T}\det C_{S,T}\prod_{a\in T}d_a,qquad |T|=m.
\]

Because (d_0\mid d_1\mid\cdots), every product in this sum is divisible
by

\[
 F_m=\prod_{a=0}^{m-1}(a!)^2.                          \tag{2.2}
\]

Hence (F_m) divides every (m)-minor of (A).  Combining this with
(1.2), and again using the divisibility chain for the overlap weights,
proves

\[
 \boxed{
 H_k(I,J):=F_{n-k}\prod_{h=1}^k(o_h!)^2\mid p_{r-k}
 \quad(0\le k\le r).}                                  \tag{2.3}
\]

Therefore

\[
 \boxed{
 H(I,J):=\gcd_{0\le k\le r}H_k(I,J)
 \mid\operatorname {cont}P_{I,J}.}                    \tag{2.4}
\]

This is an all-order Smith lower bound, not a fitted formula.  Prime by
prime it reads

\[
 \boxed{
 v_p(H(I,J))=
 \min_{0\le k\le r}\left\{
 2\sum_{a=0}^{n-k-1}v_p(a!)+
 2\sum_{h=1}^k v_p(o_h!)\right\}.}                     \tag{2.5}
\]

The bound need not be equality.  Already at ((n,r)=(3,2)) for the
consecutive flags, (H=1) whereas the actual coefficient content is (2).
Those extra factors come from congruences among the translated minors, not
from the diagonal Smith chain alone.

## 3. Proportional consecutive overlap

Now take

\[
 I=\{0,\ldots,n-1\},\qquad
 J=\{q,\ldots,q+n-1\},\qquad q=n-r.
\]

Then (o_h=q+h-1), so (2.4) becomes

\[
 H_{n,r}=\gcd_{0\le k\le r}
 \left(F_{n-k}\prod_{a=q}^{q+k-1}(a!)^2\right).        \tag{3.1}
\]

Let (r/n\to\rho\in[0,1]) and (k/n\to t).  Uniform Stirling summation
gives

\[
 \log\left(F_{n-k}\prod_{a=q}^{q+k-1}(a!)^2\right)
 =\bigl(1-2\rho t+2t^2\bigr)n^2\log n+O(n^2).          \tag{3.2}
\]

The quadratic is minimized at (t=\rho/2).  Thus the universal Smith
part of the coefficient content is

\[
 \boxed{
 \log H_{n,r}=\left(1-{\rho^2\over2}\right)n^2\log n
 +O(n^2).}                                             \tag{3.3}
\]

This rigorously supplies the main factorial floor missing from Note 1894.
It does not prove the exact content asymptotic: one must still bound the
additional translated-minor congruences in (2.4) by (exp(O(n^2))).

## 4. What this does and does not say at (e+\pi)

The lower bound (2.4) is an upper bound on the size after division by the
actual content, not a lower bound.  Consequently it cannot by itself rule
out a very small value of

\[
 \widehat P_{n,r}(e+\pi)
 ={P_{n,r}(e+\pi)\over\operatorname {cont}P_{n,r}}.
\]

The exact computations in Note 1894 instead indicate

\[
 {1\over n^2}\log|\widehat P_{n,r}(e+\pi)|
 =\left(\rho-{\rho^2\over2}\right)\log n+O(1),         \tag{4.1}
\]

which is positive for every (0<\rho\le1).  Turning that numerical no-go
into a theorem requires both

\[
 \log\operatorname {cont}P_{n,r}
 =\left(1-{\rho^2\over2}\right)n^2\log n+O(n^2)        \tag{4.2}
\]

and a matching lower bound for the real spectral value.  Neither follows
from Smith divisibility alone.  Thus proportional overlap is strongly
disfavoured and has a rigorous factorial content floor, but the claimed
positive primitive slope remains a spectral/content theorem to prove.

## 5. The minimum nonconsecutive structure

Formula (2.4) also says exactly what changing the index set can affect.
The universal part depends only on the ordered overlap (O); every further
gain must come from common divisors of the deleted translated minors in
(1.2).  A single shifted interval gives a rectangular Ferrers partition
and only one contiguous translation-minor channel.  It is the family tested
in Notes 1892 and 1894.

The smallest genuine enlargement is a one-gap, two-block column set

\[
 J_{a,g}=\{0,\ldots,a-1\}\cup
          \{a+g,\ldots,n+g-1\},                        \tag{5.1}
\]

or its row/column transpose.  Its Ferrers partition has two levels,
((g^{,n-a},0^a)), hence one internal corner.  This is the minimum shape
for which (1.2) contains two non-equivalent families of translation minors;
no new mechanism is introduced by another shifted consecutive interval.

A useful two-block candidate must pass two tests simultaneously:

1. the coefficientwise divisors in (2.3), augmented by the two-step
   translation minors, must remove all (n^2\log n) archimedean growth;
2. the real alternant at (s=e+\pi) must have a signed cancellation not
   reducible to one rectangular Schur insertion or a fixed-rank spectral
   approximation.

Thus the next exact target is not another overlap ratio.  It is the content
of (1.2) for the one-corner Ferrers shape (5.1), prime by prime.  If that
still leaves positive primitive energy, at least two internal corners
(three interlaced blocks) are necessary.

The checker `tools/check-note1895-universal-overlap-smith-floor.py` verifies
the coefficient expansion and every divisibility statement for consecutive
and nonconsecutive small index sets by exact integer arithmetic.
