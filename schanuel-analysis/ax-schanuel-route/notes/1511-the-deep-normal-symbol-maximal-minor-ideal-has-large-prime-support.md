# Note 1511. The deep normal-symbol maximal-minor ideal has large-prime support

## 1. Question

For
\[
T=\tau_D-h,\qquad h=\lceil D^{2/3}\rceil,\qquad
R=\left\lfloor{T-1\over D+1}\right\rfloor,
\]
let
\[
M_{D,h}=(U_1,\ldots,U_R)B_D^{-1}|_{H_{D,T}}
\]
be the periodic-Hermite/Ferrers matrix of Note 1509.  The proposed
uniform integral strengthening asks whether its maximal minors generate
the unit ideal over \(\mathbf Z[1/D!]\).

The answer is no, already in the first nonvacuous degree.

## 2. Exact Fitting obstruction

Clear the denominators of \(M_{D,h}\) by their least common multiple
\(L\).  The Ferrers theorem implies that \(L\) has no prime factors
larger than \(D\).  Therefore the prime factors \(p>D\) of the
\(R\)-th determinantal divisor of \(LM_{D,h}\) are intrinsic: they are
exactly the large-prime support of the maximal-minor/Fitting ideal and
cannot be removed by changing a Schur pivot.

Exact Smith computations give:

| \(D\) | \(h\) | shape of \(M\) | Smith diagonal of \(LM\) | \(p>D\) part of maximal-minor gcd |
|---:|---:|---:|---:|---:|
| 4 | 3 | \(1\times15\) | \(5\) | \(5\) |
| 5 | 3 | \(1\times17\) | \(7\) | \(7\) |
| 6 | 4 | \(1\times21\) | \(77\) | \(7\cdot11\) |
| 7 | 4 | \(1\times23\) | \(1001\) | \(11\cdot13\) |
| 8 | 4 | \(2\times21\) | \(1,4752848100\) | \(11\cdot13\cdot17\cdot19\) |

For \(D=4\), \(D=3\) is vacuous because \(R=0\), while \(D=4\) has
\(R=1\) and every entry of the cleared row is divisible by \(5\).
Thus \(D=4,p=5\) is the earliest nonvacuous counterexample to the
uniform \(p>D\) unit-minor assertion.

The \(D=8\) example also rules out an artefact of one-row packets:
although the first Smith invariant is \(1\), the product of the first
two, hence every \(2\times2\) minor, is divisible by
\(11,13,17,19\).  Modulo each of these primes the rank is exactly one
instead of two.

## 3. Pivot-free modular test

There is no need to form \(B_D^{-1}\) modulo \(p\).  Let \(B_{\rm low}\)
consist of the Ferrers rows \(q+v<T\).  Since \(B_D\) is invertible for
\(p>D\),
\[
\operatorname {rank}_{\mathbf F_p}M_{D,h}
=\operatorname {rank}_{\mathbf F_p}
\begin{pmatrix}B_{\rm low}\\U\end{pmatrix}
-\#\{\hbox{low rows}\}.
\]
Hence a rank drop in this stacked matrix says that every maximal minor
vanishes modulo \(p\), independently of all choices of pivot and
complementary columns.

Scanning all primes through \(100\) yields:

| \(D\) | \(h\) | \(R\) | large bad primes detected |
|---:|---:|---:|---|
| 4 | 3 | 1 | 5 |
| 5 | 3 | 1 | 7 |
| 6 | 4 | 1 | 7, 11 |
| 7 | 4 | 1 | 11, 13 |
| 8 | 4 | 2 | 11, 13, 17, 19 |
| 9 | 5 | 2 | 11, 13, 17, 19, 23 |
| 10 | 5 | 2 | 11, 13, 17, 19, 23, 29 |

All listed primes exceed \(D\).  No unexpected singularity of the full
Ferrers matrix occurred, so these are normal-symbol quotient
obstructions rather than failures of the ambient basis.

## 4. Consequence

Rational full rank and an integral unit maximal minor are genuinely
different statements here.  Deepening the cutoff to the capacity scale
\(D^{2/3}\) may repair characteristic-zero rank, but it does not remove
the large-prime content.  In fact the Fitting gcd shows that this content
is shared by every possible maximal minor, so pivot replacement cannot
help.

Any viable integral theorem must therefore either:

1. divide each normal layer by its known arithmetic content before
   asking for a unit minor;
2. change the integral lattice by a saturated/derived normalization; or
3. retain the nonunit determinant deliberately and charge its large
   primes in the arithmetic slope ledger.

The scripts tools/exact-normal-symbol-fitting-gcd.py and
tools/scan-normal-symbol-large-prime-rank.py reproduce the exact and
modular certificates.
