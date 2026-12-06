# Note 1507. The normal-symbol filtration carries exactly the missing large-prime factorial

## 1. Precise outcome

Let \(D\geq2\), let \(T\leq\tau_D-1\), where

\[
 \tau_D=\left\lfloor{(D+2)^2\over4}\right\rfloor,
 \qquad R_{D,T}=\left\lfloor{T-1\over D+1}\right\rfloor.
\]

The corrected one-prime-per-normal-line statement of Note 1506 is exactly
large enough to recover the part of \((T-1)!\) supported on primes \(p>D\):

\[
 \boxed{\quad
 v_p((T-1)!)
 =\left\lfloor{T-1\over p}\right\rfloor
 =\#\{1\leq r\leq R_{D,T}:pr<T\}
 \quad(p>D).\quad}                                      \tag{1.1}
\]

This is an exact identity, not an asymptotic estimate.  It closes the
*capacity ledger* for the large primes which survived Notes 1478 and 1483.
It does not yet close the proof: the contents in (1.1) live on separate
associated-graded normal lines and must still be transported, without
principalising them, to the first nonzero leaf-jet quotient.

## 2. Proof of the exact large-prime identity

If \(p>D\), then

\[
 p^2>(D+1)^2>T-1.
\]

Legendre's formula therefore has only its first term:

\[
 v_p((T-1)!)=\left\lfloor{T-1\over p}\right\rfloor.       \tag{2.1}
\]

Moreover \(p\geq D+1\), so this integer is at most \(R_{D,T}\).  Consequently

\[
 \#\{1\leq r\leq R_{D,T}:pr<T\}
 =\min\!\left(R_{D,T},\left\lfloor{T-1\over p}\right\rfloor\right)
 =\left\lfloor{T-1\over p}\right\rfloor.                 \tag{2.2}
\]

By Note 1506, the order-\(r\) normal line has one forced factor \(p\) when
\(pr<T\).  Multiplying the distinct lines gives (1.1).  No false
\(p^r\)-divisibility is used.

## 3. There is enough Ferrers source capacity

Write \(T=\tau_D-s\).  If the Ferrers row lengths are \(\lambda_v\), the
source-kernel dimension is

\[
 N_D(s)=\sum_v\max(0,\lambda_v+v-T).                       \tag{3.1}
\]

For \(D=2d\), the rows are

\[
 \lambda_0=(d+1)^2,
 \qquad \lambda_{2j-1}=\lambda_{2j}=(d+1)^2-j^2.
\]

Hence the two rows indexed by \(2j-1,2j\) contribute respectively

\[
 \max(0,s-(j-1)^2),\qquad
 \max(0,s+1-(j-1)^2).                                    \tag{3.2}
\]

The odd formula is analogous.  Summing up to \(j\asymp\sqrt{s}\) gives

\[
 N_D(s)\asymp s^{3/2}.                                    \tag{3.3}
\]

Since \(R_{D,T}\asymp D\), a depth \(s=O(D^{2/3})\) supplies at least \(R_{D,T}\)
source dimensions while retaining quadratic contact
\(T=\tau_D-O(D^{2/3})\).  The checker verifies the exact row formula and
the coarse bound \(s\leq3D^{2/3}+1\) through \(D=500\).  This is only a
dimension theorem: it does not prove that the desired pure normal symbols
are the independent coordinates.

## 4. The computational-algebra rank certificate

Let \(A_{D,T}\) be the split contact matrix, and let \(S_R\) read the
coefficients of \(a,a^2,\ldots,a^R\), where \(a\) is the excess-normal
coordinate.  Then

\[
 \operatorname{rank}(S_R|_{\ker A_{D,T}})
 =\operatorname{rank}\!\binom{A_{D,T}}{S_R}
  -\operatorname{rank}(A_{D,T}).                           \tag{4.1}
\]

Thus no rational nullspace basis and no potentially nonsaturated lattice
basis is needed.  A nonzero maximal minor modulo one prime certifies the
same rank over \(\mathbf Q\).  At the fixed good prime \(1000003\), exact
calculation gives:

\[
\begin{array}{c|c|c|c|c}
D&s&T&R&\operatorname{rank}(S_R|_{\ker A})\\ \hline
3&0&6&1&1\\
4&0&9&1&1\\
5&0&12&1&1\\
6&1&15&2&2\\
7&1&19&2&2\\
8&1&24&2&2\\
9&1&29&2&2\\
10&1&35&3&3\\
11&1&41&3&3\\
12&1&48&3&3
\end{array}                                                \tag{4.2}
\]

These are rigorous finite certificates.  They are not an all-\(D\)
theorem.  Indeed \(s=1\) cannot persist indefinitely because the kernel
dimension at this depth is exactly \(5\) for even \(D\geq4\) and \(6\)
for odd \(D\geq5\), while \(R_{D,T}\) grows.  The first dimension-forced
failures are \(D=22\) in the even family (\(R_{D,T}=6>5\)) and \(D=27\) in
the odd family (\(R_{D,T}=7>6\)).  Thus the small-degree observation
\(s\leq1\) is not a conjectural pattern.  The natural
uniform target is:

> **Normal-symbol rank theorem.**  For some absolute \(C\), if
> \(s=\lceil CD^{2/3}\rceil\), then the map in (4.1) has rank \(R_{D,T}\).

A Gröbner degeneration, a unitriangular Ferrers elimination, or an LGV
nonintersecting-path minor would convert the finite certificates into this
uniform statement.

## 5. Why an ordinary Fitting determinant still loses the gain

Suppose the rank theorem is proved.  On the associated graded, the
normal-symbol map has diagonal contents

\[
 M_{T,r}=\prod_{pr<T}p.
\]

Their product contains exactly the \(p>D\) part of \((T-1)!\), by (1.1).
But replacing the filtered map by the scalar determinant
\(\prod_r M_{T,r}\) records the same integer at every place.  The product
formula then makes this principal scalar arithmetically neutral.

The required object is therefore a non-split filtered quotient (equivalently
a Rees-module or extension-class comparison) in which the prime \(p\)
appears on its own normal layers before taking a determinant.  The missing
map must satisfy all three conditions:

1. its associated graded is the pure-normal map of (4.1);
2. its filtered target maps to the first nonzero leaf-jet/Fitting line;
3. it preserves ideal-valued local content instead of replacing it by one
   global principal integer.

This identifies the exact remaining bridge.  Computational algebra is
useful here because it can compute the Rees relations, Fitting strata,
Smith factors, and bad primes in every finite box; a proof still needs a
uniform Ferrers minor and a uniform filtered chain map.

## 6. Reproducible check

Run

```text
python tools/check-large-prime-normal-symbol-ledger.py
```

It verifies (1.1) through \(D=200\), the Ferrers capacity bound through
\(D=500\), and recomputes the exact modular stacked ranks for
\(3\leq D\leq10\).  The two additional rows in (4.2) were computed by the
same matrix formula; they are omitted from the default checker only to keep
its run time short.
