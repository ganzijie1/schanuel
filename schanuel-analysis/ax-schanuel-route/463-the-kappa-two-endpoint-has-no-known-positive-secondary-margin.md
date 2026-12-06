# The kappa-two endpoint has no known positive secondary margin

## Status

`THEOREM` for the exact first-layer Kummer formula and its
`4n^2 log n + C_6 n^2 + o(n^2)` asymptotic.  `BARRIER` for extracting a
positive secondary margin from the present checkerboard and normalized
Fitting estimates.

## 1. Exact double-Kummer volume

For each visible odd prime put

\[
 t_p=\frac{p-1}{(6,p-1)}.
\]

Write

\[
 n=q_pt_p+r_p,
 \qquad 1\le r_p\le t_p,
\]

so `q_p=floor((n-1)/t_p)`.  Then the balanced pair count is exactly

\[
 E_{t_p}(n)
 =q_pn-\frac{t_pq_p(q_p+1)}2
 =\frac{n^2}{2t_p}-\frac n2
   +\frac{r_p(t_p-r_p)}{2t_p}.
\]

Consequently the first row--column Kummer layer is

\[
 \begin{split}
 V_n&=2\sum_{t_p<n}E_{t_p}(n)\log p\\
 &=n^2\sum_{t_p<n}\frac{\log p}{t_p}
   -n\sum_{t_p<n}\log p
   +\sum_{t_p<n}t_pu_p(1-u_p)\log p,
 \end{split}
\]

where `u_p=r_p/t_p`.  This identity has no asymptotic error.

For the actual mod-six periods, define the Mertens constants

\[
 C_a=\lim_{x\to\infty}
 \left(\sum_{\substack{p\le x\\p\equiv a\ (6)}}
 \frac{\log p}{p-1}-\frac12\log x\right),
 \qquad a=1,5.
\]

Partial summation in the two progressions and the exact sawtooth integral

\[
 \int_0^1 y\{1/y\}(1-\{1/y\})\,dy
 =\gamma-\frac12
\]

give

\[
 \boxed{V_n=4n^2\log n+C_6n^2+o(n^2)},
\]

with

\[
 C_6=6C_1+2C_5+3\log6+\log2
     +4\left(\gamma-\frac32\right)+\log3.
\]

A numerical truncation gives `C_6 approximately -4.556`, only as a
check on the formula.  In particular there is no structural
`n^2 log log n` term waiting below the leading equality.

## 2. What the complex estimate determines

At the minimal transfer depth `K=2n-1`, Note 436 gives

\[
 \log|H_{n,K}|
 \le-\frac K2\log(n!)
     -6\sum_{a=1}^n(n-a)\log a+O(n^2).
\]

Stirling and hyperfactorial expansion make the displayed skeleton

\[
 -4n^2\log n+\frac{11}{2}n^2
 -\left(\frac12+\frac72\log(2\pi)\right)n
 +\frac34\log n+O(1).
\]

However the original `O(n^2)` remains genuinely of the same order as the
displayed `11n^2/2`.  It contains the spectral rearrangement constant,
coefficient bounds, Vandermonde factors, ordered-tail majorization, and
the contractive Cauchy-kernel constant.  The current theorem does not
replace it by `o(n^2)` or identify its coefficient.

It is therefore invalid to subtract the raw constant `C_6` from the
displayed complex skeleton and claim a signed quadratic margin.

## 3. The three lattices cannot be mixed

1. The raw integral q-expansion lattice supports the iterated
   Kummer--Hasse formula above, but retains factorial Eisenstein source
   height.
2. Euler restoration replaces the spectrum by two scaled copies.  It
   preserves the leading coefficient but changes precisely the unresolved
   `O(n^2)` term.
3. Bernoulli normalization gives the checkerboard spectrum, but the
   pointwise bound `v_p >= 2E_p` is false by Note 438.  The required
   aggregate relative-Fitting deficit `O(n^2)` remains a target; general
   height estimates are still much larger.

Hence even quadratic precision has not yet been proved on one common
primitive determinant line.

## 4. Why a global quadratic constant is not the missing theta surplus

The ordered-word critical wall needs a graded positive correction of the
form `sigma log s` on each theta level, because

\[
 \sum_s(D-2s+1)^2\log s
 =\left(\frac16+o(1)\right)D^3\log D.
\]

An undifferentiated `delta n^2` term for one moment determinant does not
automatically factor into such per-level Smith gains.  A graded Fitting
factorization is required.

`ENDPOINT BARRIER.`  Fixed linear rectangular redundancy remains legal
by Note 459, but it creates no secondary sign.  To use the `kappa=2`
endpoint one must first prove, on the same metrized primitive Fitting
line,

1. a normalized Kummer deficit `o(n^2)` or a sharp signed quadratic
   constant;
2. a checkerboard Pluecker asymptotic
   `-4n^2 log n+C_arch n^2+o(n^2)`;
3. a graded decomposition of the net positive part into a genuine
   `sigma D^3 log D` cofactor.

None of these three statements is currently available.

The exact finite pair-count identities, including the divisible-case
remainder convention, are checked by `check-kappa-two-secondary.py`.
