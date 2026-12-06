# Note 2153. Prime-power cutoffs force the main Cayley denominator to survive

## 1. Cleared numerator

Let \(x=a/c\) be reduced, \(c>1\), and
\[
R_N(x)=2\sum_{k=0}^{N-1}{x^{2k+1}\over2k+1},\qquad
L_N=\operatorname{lcm}(1,3,\ldots,2N-1).
\]
Then
\[
A_N:=c^{2N-1}L_NR_N(a/c)
=2\sum_{k=0}^{N-1}a^{2k+1}c^{2N-2k-2}{L_N\over2k+1}
\in\mathbf Z.                                         \tag{1.1}
\]

## 2. Odd-prime obstruction

Let \(p\) be an odd prime dividing \(c\), and choose
\[
2N-1=p^m.                                             \tag{2.1}
\]
Then \(v_p(L_N)=m\).  The last summand of (1.1) is
\[
2a^{2N-1}{L_N\over2N-1},                              \tag{2.2}
\]
which is a \(p\)-adic unit.  Every earlier summand contains
\(c^{2N-2k-2}\) with exponent at least two, while
\(L_N/(2k+1)\) is integral.  Hence
\[
\boxed{v_p(A_N)=0.}                                   \tag{2.3}
\]
Along this infinite cutoff subsequence, none of the main
\(p^{(2N-1)v_p(c)}\) Cayley denominator is recovered by scalar content.

## 3. The prime two

If \(2\mid c\), then \(L_N\) and every \(2k+1\) are odd.  The last term
of (1.1) has valuation exactly one because of the leading factor \(2\),
whereas every earlier term has valuation at least three.  Therefore
\[
\boxed{v_2(A_N)=1\quad\text{for every }N.}             \tag{3.1}
\]
Again the linear-in-\(N\) denominator survives, up to one fixed factor.

## 4. Consequence for the determinant route

Note 2152 recovers the spurious Jordan-thickness overhead of entrywise
clearing, but (2.3)--(3.1) show that a one-coordinate joint Smith theorem
cannot universally recover the main Cayley denominator.  For example,
\(b=2\) has \(x=1/3\), so the prime \(3\) obstruction occurs at
\(2N-1=3^m\); \(b=3\) has \(x=1/2\), so the prime-two obstruction occurs
at every cutoff.

A surviving construction must therefore obtain content from a genuinely
cross-coordinate/Ferrers determinant in which the polynomial relation
couples the Cayley numerators before clearing.  Independent coordinate
blocks cannot close RDC.

This is a rigorous subsequence obstruction, not a proof that every possible
multivariate Cayley determinant fails.

Run `python tools/check-note2153-cayley-prime-obstruction.py`.

