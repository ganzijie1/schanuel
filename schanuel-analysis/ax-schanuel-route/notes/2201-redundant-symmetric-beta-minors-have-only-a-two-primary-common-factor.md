# Note 2201. Redundant symmetric-beta minors have only a two-primary common factor

## 1. The actual cleared rectangular block

Let

\[
 I_n=A_nS+B_n,qquad S=\log2,qquad D_nB_n\in\mathbf Z,
\]

be the symmetric beta moments of Note 2168.  For \(K=m+r\), with one or
two redundant columns, form

\[
 Z^{(m,K)}_{ij}(S)
 =D_{n+m-1+j}I_{n+i+j},qquad
 0\le i<m,quad0\le j<K.                              \tag{1.1}
\]

Every entry lies in \(\mathbf Z[S]\).  The nested lcm in the column
factor is exactly the clearing used in Note 2168.

## 2. Exact finite data

At \(n=1\), compute every maximal minor and take both:

1. their gcd in \(\mathbf Q[S]\), with integral normalization;
2. the gcd of all integer coefficients of all minors.

For redundancy one the result is

\[
\begin{array}{c|rrrrrr}
m&1&2&3&4&5&6\\ \hline
\text{common factor}&1&2^2&2^3&2^4&2^6&2^7.
\end{array}                                           \tag{2.1}
\]

For redundancy two, the last value drops from \(2^7\) to \(2^6\).
In every tested case the polynomial gcd has degree zero.  Thus:

* no factor depending on the extra period \(S\) survives all redundant
  maximal minors;
* no odd prime divides all their coefficients;
* the only observed image-index obstruction is two-primary.

At \(m=6\), even the larger value has normalized logarithm

\[
 \frac{7\log2}{36}=0.13478\ldots,                    \tag{2.2}
\]

and redundancy two gives

\[
 \frac{6\log2}{36}=0.11552\ldots,                    \tag{2.3}
\]

both below Note 2168's cleared margin
\(2\log(1+\sqrt2)-3/2=0.262747\ldots\).

## 3. Interpretation

Notes 2198--2199 prove unit saturation for a primitive Cayley Macaulay
module.  They do not by themselves identify that module with the actual
beta moment block.  The present calculation addresses the real block
(1.1) directly and shows that the missing comparison is much narrower
than an arbitrary image-lattice quotient.

The all-order target is now:

> **RBS (redundant beta saturation).** For a fixed positive redundancy
> density, the maximal minors of (1.1) have no common polynomial factor,
> have odd-primary coefficient gcd one, and their two-primary common
> factor satisfies
> \[
> \limsup_{m\to\infty}\frac{v_2(g_m)\log2}{m^2}
> <2\log(1+\sqrt2)-\frac32.                            \tag{3.1}
> \]

RBS would supply the required image-index bound for the symmetric-beta
layer after its coefficient-period module is identified with the nested
theta kernel.  The last identification is a row-module statement; it must
not be replaced by the unrelated Cayley polynomial of Note 2198.

## 4. Likely proof mechanisms

The exact Legendre recurrence and Wronskian

\[
 (n+1)I_{n+1}=3(2n+1)I_n-nI_{n-1},qquad
 A_nI_{n-1}-A_{n-1}I_n=\frac2n                        \tag{4.1}
\]

separate the two tasks.

* At odd primes, \(2\) is a unit and adjacent Wronskians can pivot between
  the logarithmic and rational channels; redundant columns should prevent
  every denominator index divisible by the prime from being mandatory.
* At \(2\), the Wronskian itself carries one factor of \(2\), so a genuine
  valuation count is necessary.  The finite data show that this is the
  only surviving wall.

No all-order valuation theorem is claimed here.

## 5. Verification

Run

```text
python tools/scan-note2201-redundant-beta-minor-gcd.py
```

The script uses exact arithmetic in \(\mathbf Q[S]\), enumerates all
maximal minors through \(m=6\), and reports their polynomial and integer
coefficient gcds.
