# The global gap is now one old-box/new-shell gcd

Define

\[
 R_{M-1}=\prod_{1\le i,j<M}(2^i3^j-1)
\]

and let \(\Sigma_M\) be the outer-shell product (2388.1).  The two-generated
kernel argument of Note 2388 proves

\[
 \frac{B_M}{B_{M-1}}\mid\gcd(R_{M-1},\Sigma_M).
\tag{2389.1}
\]

This removes both the moving-target quantifier problem and the unweighted
sum over all resonance triangles.  Only one integer gcd remains at each
stage.

## Sufficient shell theorem

It is enough to prove that some fixed \(\delta>0\) satisfies

\[
 \log\gcd(R_{M-1},\Sigma_M)
 \le(\log6-\delta+o(1))M^2.
\tag{2389.2}
\]

Indeed, summing (2389.1) gives

\[
 \log B_M
 \le\sum_{m\le M}\log\gcd(R_{m-1},\Sigma_m)
 \le
 \left(\frac{\log6-\delta}{3}+o(1)\right)M^3,
\]

which is strictly below the required \((\log6/3)M^3\).

This target has the right degree: the shell contains \(2M-1\) factors,
each of logarithmic size \(O(M)\), so its total height is quadratic.
The desired saving is only a fixed proportion of that one-step height.

## Exact evidence

Direct big-integer gcd computation through \(M=40\) gives

\[
 \max_{3\le M\le40}
 \frac{\log\gcd(R_{M-1},\Sigma_M)}{M^2}
 =1.319233448\ldots
\]

(attained at \(M=12\)), while

\[
 \log6=1.791759469\ldots.
\]

Typical even values lie near \(0.9\)--\(1.2\), and odd values are usually
smaller.  Thus the checked margin is about \(0.47M^2\), much wider than
the earlier \(0.11215M^3\) non-collinear budget suggested.

## Why this is the correct interpolation-determinant target

The old box \(R_{M-1}\) is the determinant of the previous companion
presentation.  The shell \(\Sigma_M\) is the determinant of the
two-generator kernel packet added at the next step.  Their gcd measures
exactly the part of the new packet which can migrate below the two longest
Smith bars.

Accordingly, a useful Catalan/Hermite interpolation identity need not
control six enormous subresultant coefficients directly.  It is enough to
construct a Bézout combination

\[
 X_M R_{M-1}+Y_M\Sigma_M=C_M
\]

with

\[
 \log|C_M|\le(\log6-\delta+o(1))M^2.
\]

This is now a quadratic-height determinant problem.  It retains the exact
\(e+\pi\) mixed-kernel philosophy, but removes one full power of \(M\)
before the Archimedean estimate.

## Verification

Run

    python tools/check-note2389-old-box-new-shell-gcd.py

The checker evaluates the exact gcd, not a floating approximation to the
factors, for every \(3\le M\le40\).
