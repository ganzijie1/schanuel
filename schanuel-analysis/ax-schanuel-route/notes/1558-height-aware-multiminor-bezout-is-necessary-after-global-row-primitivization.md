# Note 1558. Height-aware multi-minor Bezout is necessary after global row primitivization

The saturated-prefix problem is local at every prime, but the auxiliary
function eventually needs one global arithmetic lattice and an explicit
height bound.  This note fixes one global normalization and measures the
difference between Fitting primitivity and a height-controlled right inverse.

## 1. One global integer matrix

Start with the rational high-Ferrers matrix \(M_{D,T}\).  For each row,
multiply by the least common multiple of its entry denominators, and then
divide by the gcd of the resulting integer entries.  Denote the resulting
primitive integer matrix by \(M^{\mathrm{prim}}_{D,T}\).

This operation is performed once over \(\mathbf Z\).  It does not combine the
different prime-dependent \(p^2\)-Bockstein matrices.  Localizing the global
primitive row at a prime \(p\) differs from dividing the original row by its
\(p\)-content only by a \(p\)-adic unit, so it is the appropriate matrix for
comparing the local rank statements with global coefficient height.

Let

\[
 d_D=\gcd\{ |\det M^{\mathrm{prim}}_{D,T}[J]|:|J|=R\}.
\]

The desired localized Fitting statement says that every prime divisor of
\(d_D\) is at most \(D\).  This is weaker than the existence of one maximal
minor which is itself \(D\)-smooth.

## 2. Exact finite computation

All maximal minors were computed exactly for \(5\le D\le14\).  The output is

\[
\begin{array}{c|c|c|c|c|c}
D&R&N&d_D&\#\text{ Bezout terms}&\log H_{\rm Bezout}\\ \hline
5&1&23&1&3&23.316\\
6&1&28&1&4&60.136\\
7&1&29&1&4&67.000\\
8&2&28&2&4&209.514\\
9&2&36&1&3&170.710\\
10&2&35&1&4&284.199\\
11&2&36&7&5&451.552\\
12&3&42&35&4&594.158\\
13&3&44&13335840&3&462.482\\
14&3&42&15435&4&765.622
\end{array}
\]

Here \(H_{\rm Bezout}\) is the maximum absolute coefficient in a deterministic
sparse extended-gcd certificate among distinct nonzero maximal minors.  The
algorithm is not claimed to minimize this height.

The exact conclusions in this range are:

1. before primitive-row division, the denominator-cleared matrix retains
   unavoidable large-prime row content;
2. after primitive-row division, \(d_D\) is \(D\)-smooth;
3. no individual maximal minor is \(D\)-smooth;
4. three to five maximal minors suffice to generate \(d_D\), but the displayed
   Bezout coefficient heights are already substantial.

Thus a universal proof by selecting one coordinate minor is contradicted in
every tested degree.  A multi-minor Fitting/Bezout certificate is not an
optional refinement; it is already necessary at \(D=5\).

## 3. Consequence for the height interface

Suppose maximal minors \(\Delta_i\) satisfy

\[
                   \sum_i b_i\Delta_i=d_D.
\]

After inverting primes at most \(D\), this identity constructs a right inverse,
but its logarithmic height contains at least the costs of the coefficients
\(b_i\), the minors, and \(d_D^{-1}\).  Note 1557's adjugate estimate therefore
cannot be applied with a fictitious single unit minor.  The correct global
input is an **effective multi-minor Bezout bound**.

The values above neither prove nor disprove a usable asymptotic bound: the
greedy certificate need not be shortest, and the scan stops at \(D=14\).
They do prove that rank and Fitting primitivity alone contain no adequate
height information.  Any all-\(D\) theorem must simultaneously control

\[
 \log\max_i|b_i|,
 \qquad \log|\Delta_i|,
 \qquad \text{and the exponents of primes dividing }d_D.
\]

This strengthens the current computational-algebra target from “the maximal
Fitting ideal is a localized unit” to “it has a sparse localized Bezout
certificate whose total height is below the analytic small-value gain.”

`tools/check-height-aware-ferrers-minors.py` constructs the global matrix,
enumerates all maximal minors, verifies the determinantal gcds, and reconstructs
every displayed sparse Bezout identity exactly.
