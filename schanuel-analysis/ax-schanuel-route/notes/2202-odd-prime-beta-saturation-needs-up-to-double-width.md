# Note 2202. Odd-prime beta saturation needs up to double width

## 1. Rank criterion

For the cleared rectangular beta block \(Z^{(m,K)}(S)\) of Note 2201,
an odd prime \(p\) divides every coefficient of every maximal minor only
if

\[
 \operatorname{rank}_{\mathbf F_p(S)}Z^{(m,K)}<m.     \tag{1.1}
\]

It is enough to find one \(s\in\mathbf F_p\) for which the evaluated
matrix \(Z^{(m,K)}(s)\) has row rank \(m\).

## 2. Fixed redundancy fails

Exact finite-field elimination through \(m=40\) and every odd prime
\(p<80\) shows that one or two redundant columns do not suffice
uniformly.  The first failures are all at \(p=3\).  Representative minimal
redundancies are

\[
\begin{array}{c|rrrrrrrr}
m&7&11&19&29&30&35&40\\ \hline
K-m&2&6&8&24&23&18&13.
\end{array}                                           \tag{2.1}
\]

In particular, at \(m=29\) the ratio is \(24/29\).  Thus neither
\(O(1)\) nor a small fixed redundancy density is supported by the actual
beta block.

The rank recovers at common right endpoints:

\[
 K=9,17,27,53,\ldots,                                 \tag{2.2}
\]

reflecting the lcm/digit staircases around powers of \(3\).  This is a
finite-place phenomenon invisible in the real Hankel integral.

## 3. Double-width conjecture

Every tested matrix becomes full rank at every odd prime before or at

\[
 \boxed{K=2m.}                                        \tag{3.1}
\]

This motivates the corrected all-order statement:

> **ODBS (odd-prime double-width saturation).** The cleared symmetric-beta
> matrix \(Z^{(m,2m)}(S)\) has rank \(m\) over
> \(\mathbf F_p(S)\) for every odd prime \(p\).

ODBS is compatible with the interpolation column supply: the extra
columns are used only to make the image lattice primitive; the selected
real Hankel determinant still has order \(m\).  But the factor-two column
budget must be included in the weighted-simplex erosion of Note 2199.

## 4. Prospective proof

Write

\[
 B_n=-2\sum_{r=1}^n\frac{A_{r-1}A_{n-r}}r.           \tag{4.1}
\]

After multiplication by \(D_M\) and reduction modulo an odd prime
\(p\), only indices \(r\) with maximal \(p\)-adic order in the relevant
prefix survive.  The resulting threshold rows form the staircases seen
in (2.2).  A proof of ODBS should proceed by:

1. splitting columns according to \(e=v_p(D_M)\);
2. using the first surviving terms \(r=u p^e\), \(p\nmid u\), as pivots;
3. applying the Legendre congruences for \(A_n=P_n(3)\) to the quotient
   digit blocks;
4. showing that the interval of \(2m\) consecutive column endpoints
   always contains enough complete blocks to supply \(m\) pivots.

This proof has not yet been written.  The scan rules out the earlier
small-redundancy version of RBS and replaces it by the quantitatively
honest double-width target.

## 5. Verification

Run

```text
python tools/scan-note2202-beta-odd-prime-ranks.py
```

The checker performs finite-field elimination, searches the smallest
redundancy, and verifies (3.1) through \(m=40\) and \(p<80\).
