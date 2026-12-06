# Angular Laurent blocks do not decouple, and even confluence is not ECT

## 1. The tempting angular decomposition

On the defect hyperbola write

\[
 X_1=ks,\qquad X_2={k\alpha\over s}.
\]

A source monomial with additive exponents `(i,j)` has initial angular
power `s^e`, `e=i-j`.  It is tempting to group columns by `e` and regard
the global radial matrix as a direct sum of ordinary scalar Hermite
matrices.  This is false.

Indeed, for

\[
 M=X_1^iX_2^jY_1^uY_2^v,
\]

the radial vector field gives

\[
 RM=(i+j+uX_1+vX_2)M.                            \tag{1.1}
\]

After restriction to `[k]W_alpha`, its angular part is

\[
 s^e\longmapsto
 (i+j)s^e+ku\,s^{e+1}+kv\alpha\,s^{e-1}.         \tag{1.2}
\]

Thus one radial step couples the three angular levels `e-1,e,e+1`, and
`R^q` has bandwidth `q`.  The Laurent coefficient rows in Note 1318 are
not a direct sum over `e`; their nearest-neighbour coupling is exactly the
depth/angular chain resolved locally by the FACE-1/FACE-2 analysis.

The analytic identity `Y_1=2^t,Y_2=3^t` cannot be used with a free formal
hyperbola parameter `s`: differentiating it inserts the fixed logarithms,
whereas the algebraic relative jet inserts the variable coordinates
`s,alpha/s`.  These agree only at the actual point and not identically on
the defect curve.

## 2. The specialized even-confluence system is not ECT either

Even after specializing to the actual scalar curve, the `e=0` source
contains functions of the form

\[
                         t^{2j}e^{\mu t}.          \tag{2.1}
\]

Missing the odd polynomial powers is not harmless.  For two frequencies
`0` and `a>0`, take

\[
 1,\quad t^2,\quad e^{at},\quad t^2e^{at}.
\]

Their Wronskian is exactly

\[
 \boxed{4a^2(a^2t^2-3)e^{2at}.}                  \tag{2.2}
\]

It vanishes at `t=sqrt(3)/a`.  Hence this four-function family is not an
extended complete Chebyshev system on the positive half-line.  Ordinary
strict total positivity of `e^(mu t)` does not survive deletion of the odd
confluence columns in the form required here.

Larger equally spaced examples show the same phenomenon.  For frequencies
`0,1,...,m`, each with polynomial powers `0,2`, the Wronskians, after
removing the positive exponential factor, begin with

\[
\begin{array}{c|c}
m&\text{remaining factor}\\ \hline
1&t^2-3\\
2&t(4t^2-27)\\
3&48t^4-520t^2+315.
\end{array}                                        \tag{2.3}
\]

So neither a formal angular direct sum nor a blanket ECT citation proves
the global pointed theorem.

## 3. Consequence for GPRA

The stable first-free monomial found by row reduction is not fixed: it
moves from `(1,1,2,2)` at `(L,N,T)=(2,2,7)` to several different additive
and torus faces as the parameters change.  The same pivot locations occur
at the unrelated primes `1000003` and `1000033`, so this is not a single
bad-prime artifact.  The anchor residual is typically supported on the
entire computed kernel.

Therefore GPRA must preserve the coupled angular-depth filtration.  The
remaining plausible determinant organization is:

1. factor the universal positive center/frequency confluent Casoratian;
2. retain the coupled normal Schur complement rather than deleting odd
   confluence levels;
3. use the FACE sign theorems on the actual Ferrers prefixes to prevent
   cancellation in the resulting Cauchy--Binet sum.

This is narrower than arbitrary total positivity: only the admissible
lower-set allocations produced by the radial filtration need a common
sign.

