# Radial cyclotomy leaves only a cross-ray overlap bound

For an outer-shell point \((M,j)\), put \(g=(M,j)\).  Its resonance
integer has the exact radial factorization

\[
 2^M3^j-1
 =
 \prod_{d\mid g}
 \Phi_d\left(2^{M/g}3^{j/g}\right).
\tag{2390.1}
\]

The last factor

\[
 P_{M,j}:=
 \Phi_g\left(2^{M/g}3^{j/g}\right)
\]

is the first cyclotomic factor on the primitive ray
\((M/g,j/g)\).  Define the radial-primitive shell product \(P_M\) by
multiplying these factors over the new row and new column.

## Exact totient mean

Let

\[
 w_M(j)=\frac{\varphi((M,j))}{(M,j)}.
\]

The divisor count

\[
 \#\{1\le j\le M:(M,j)=d\}=\varphi(M/d)
\]

gives

\[
 \frac1M\sum_{j=1}^{M}w_M(j)
 =
 \frac1M\sum_{d\mid M}\frac{\varphi(d)}d\varphi(M/d).
\]

The right side is multiplicative.  At every prime power it equals
\(1-p^{-2}\), hence

\[
 \boxed{
 \frac1M\sum_{j=1}^{M}w_M(j)
 =\prod_{p\mid M}(1-p^{-2})
 >\frac6{\pi^2}.}
\tag{2390.2}
\]

Moreover \(w_M(j)=w_M(M-j)\), so

\[
 \sum_{j=1}^{M}j\,w_M(j)
 =\frac M2
 \left(\sum_{j=1}^{M}w_M(j)+w_M(M)\right).
\tag{2390.3}
\]

The analogous formula with \(1\le j<M\) has a minus sign before the last
term.

## Unconditional radial-primitive height

Uniformly for \(x\ge6\),

\[
 \log|\Phi_n(x)|=\varphi(n)\log x+O(2^{\omega(n)}).
\]

Summing this error over the \(2M-1\) shell points is \(M^{1+o(1)}\).
Using (2390.2)--(2390.3) for the new row and column yields

\[
 \boxed{
 \log P_M
 \ge
 \left(\frac9{\pi^2}\log6+o(1)\right)M^2.}
\tag{2390.4}
\]

On the other hand,

\[
 \log\Sigma_M
 =
 \left(\frac32\log6+o(1)\right)M^2.
\]

Therefore the radially non-primitive shell part satisfies

\[
 \log(\Sigma_M/P_M)
 \le
 \left(
 \frac32-\frac9{\pi^2}
 \right)\log6\,M^2+o(M^2).
\tag{2390.5}
\]

Its constant is about \(1.054\), already below \(\log6=1.792\).

## The sole remaining cross-ray theorem

Let

\[
 R_{M-1}=\prod_{i,j<M}(2^i3^j-1).
\]

Since \(P_M\mid\Sigma_M\),

\[
 \gcd(R_{M-1},\Sigma_M)
 \mid
 (\Sigma_M/P_M)\gcd(R_{M-1},P_M)
\]

in the valuation inequality sense.  Combining (2390.5) with Note 2389
shows that it is enough to prove

\[
 \boxed{
 \log\gcd(R_{M-1},P_M)
 \le
 \left(c_{\rm cross}+o(1)\right)M^2,}
\tag{2390.6}
\]

for any fixed

\[
 c_{\rm cross}
 <
 \left(\frac9{\pi^2}-\frac12\right)\log6
 =0.7379\ldots.
\tag{2390.7}
\]

This is much weaker than the previously contemplated \(o(M^2)\) claim.
It asks only that different primitive rays fail to recycle more than a
fixed fraction of their cyclotomic height.

Exact computation through \(M=40\) gives a largest normalized cross term
\(0.616765\ldots\) at \(M=5\).  By \(M=40\) it is
\(0.230320\ldots\), well below (2390.7).

Thus the entire sixth-content/Smith gap is now concentrated in the single
cross-ray overlap estimate (2390.6).  Collinear recurrence along each ray
has been removed unconditionally by cyclotomy.

## Verification

Run

    python tools/check-note2390-radial-cyclotomic-shell.py

The checker verifies the exact cyclotomic divisibility, the totient mean
(2390.2), and the cross/non-primitive decomposition through \(M=40\).
