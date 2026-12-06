# No quadratic cross-base content appears in the first 160 Legendre levels

Equation (2) of Note 2317 says that a nonrectangular Ferrers shape can only
save arithmetic height if the denominator sequences `Q_m(2)` and `Q_n(3)`
share substantial aggregate content.  Pairwise gcds are not the correct
test: many small overlaps could accumulate.  The exact aggregate test is
\[
 L_B(N)=\operatorname {lcm}_{1\le m\le N}Q_m(B),
 \qquad C(N)=\gcd(L_2(N),L_3(N)).                     \tag{1}
\]

The Legendre recurrence was used to compute these integers exactly through
`N=160`.  The normalized logarithms are
\[
\begin{array}{c|ccc}
N&\log L_2(N)/N^2&\log L_3(N)/N^2&\log C(N)/N^2\\\hline
40&0.7201&0.8807&0.0352\\
80&0.7832&0.9191&0.0151\\
120&0.8032&0.9416&0.0099\\
160&0.8165&0.9538&0.0081.
\end{array}                                           \tag{2}
\]
Thus each individual lcm exhibits a clear quadratic logarithmic scale,
whereas the observed cross-base overlap is rapidly losing quadratic density.
At `N=160`, `C(N)` has only 90 decimal digits, compared with thousands of
digits in the two lcms.

This is not an asymptotic theorem: a proof would require a uniform gcd or
resultant estimate for the two Legendre specializations.  It is nevertheless
a strong design constraint.  Arbitrary nonrectangular Ferrers boundaries
expose many distinct `Q_m` denominators and pay quadratic lcm height, while
the available cross-base content is empirically subquadratic.  Rectangles
avoid that lcm penalty by telescoping to one Padé denominator on each axis,
but they are exactly the product construction already excluded numerically
in Note 2312.

Scanner: `tools/scan-note2318-cross-legendre-content.py`.

